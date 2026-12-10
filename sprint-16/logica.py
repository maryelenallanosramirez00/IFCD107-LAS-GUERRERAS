"""
Lógica de AgroVisión IA para el demostrador del Sprint 16.

Flujo de inferencia fiel al cuaderno 03_modelos.ipynb:
MobileNetV2 DEFAULT -> features -> adaptive_avg_pool2d((1, 1))
-> flatten -> 1.280 características -> Pipeline StandardScaler + LogisticRegression.

No entrena ni modifica el modelo.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any
import json
import warnings

import joblib
import numpy as np
from PIL import Image, ImageFile, UnidentifiedImageError


CLASES_ORIGINALES = [
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

NOMBRES_ES = [
    "Mancha bacteriana",
    "Tizón temprano",
    "Tizón tardío",
    "Moho de la hoja",
    "Mancha foliar por Septoria",
    "Araña roja de dos puntos",
    "Mancha diana",
    "Virus del rizado amarillo de la hoja del tomate",
    "Virus del mosaico del tomate",
    "Hoja sana",
]

NUM_CARACTERISTICAS = 1280
EXTENSIONES_VALIDAS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
MAX_BYTES_IMAGEN = 10 * 1024 * 1024
MAX_PIXELES_IMAGEN = 25_000_000

DIRECTORIO = Path(__file__).resolve().parent
RUTA_MODELO_PREDETERMINADA = DIRECTORIO / "modelo" / "agrovision_modelo_final.joblib"


class AgroVisionError(Exception):
    """Error controlado para mostrar mensajes comprensibles en la aplicación."""


def validar_umbral(umbral: float) -> float:
    """Valida un umbral entre 0 y 1."""
    try:
        valor = float(umbral)
    except (TypeError, ValueError) as exc:
        raise ValueError("El umbral debe ser un número entre 0 y 1.") from exc
    if not np.isfinite(valor) or not 0.0 <= valor <= 1.0:
        raise ValueError("El umbral debe estar entre 0 y 1.")
    return valor


def nivel_confianza(probabilidad: float) -> str:
    """
    Nivel orientativo basado en la probabilidad máxima del clasificador.
    Los cortes son reglas de presentación, no umbrales clínicos calibrados.
    """
    p = float(probabilidad)
    if not np.isfinite(p) or not 0.0 <= p <= 1.0:
        raise ValueError("La probabilidad debe estar entre 0 y 1.")
    if p >= 0.80:
        return "Alta"
    if p >= 0.55:
        return "Media"
    return "Baja"


def validar_imagen_pil(imagen: Image.Image) -> Image.Image:
    """Comprueba que la entrada sea una imagen PIL válida y de tamaño admisible."""
    if not isinstance(imagen, Image.Image):
        raise TypeError("La entrada debe ser una imagen válida.")
    if imagen.width <= 0 or imagen.height <= 0:
        raise ValueError("La imagen está vacía o tiene dimensiones incorrectas.")
    if imagen.width * imagen.height > MAX_PIXELES_IMAGEN:
        raise ValueError(
            f"La imagen supera el límite de {MAX_PIXELES_IMAGEN:,} píxeles."
        )
    return imagen.convert("RGB")


def abrir_imagen(origen: str | Path | Image.Image) -> Image.Image:
    """Abre y valida una imagen desde una ruta o recibe una imagen PIL."""
    if isinstance(origen, Image.Image):
        return validar_imagen_pil(origen)

    ruta = Path(origen).expanduser()
    if ruta.suffix.lower() not in EXTENSIONES_VALIDAS:
        raise ValueError("Formato no admitido. Utiliza JPG, JPEG, PNG, WEBP o BMP.")
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encuentra la imagen: {ruta}")
    if ruta.stat().st_size > MAX_BYTES_IMAGEN:
        raise ValueError("La imagen supera el límite permitido de 10 MB.")

    try:
        with Image.open(ruta) as imagen:
            if imagen.width * imagen.height > MAX_PIXELES_IMAGEN:
                raise ValueError(
                    f"La imagen supera el límite de {MAX_PIXELES_IMAGEN:,} píxeles."
                )
            imagen.load()
            return validar_imagen_pil(imagen)
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as exc:
        raise ValueError("El archivo no contiene una imagen válida o está dañado.") from exc


@lru_cache(maxsize=2)
def cargar_modelo(ruta_modelo: str) -> Any:
    """Carga el Pipeline entrenado. Solo deben cargarse archivos de confianza."""
    ruta = Path(ruta_modelo)
    if not ruta.is_file():
        raise FileNotFoundError(
            f"No se encuentra el modelo: {ruta}. "
            "Comprueba que modelo/agrovision_modelo_final.joblib existe."
        )

    # La versión se fija en requirements.txt para reproducir el entorno de guardado.
    modelo = joblib.load(ruta)

    if not hasattr(modelo, "predict") or not hasattr(modelo, "predict_proba"):
        raise AgroVisionError("El archivo no contiene un clasificador compatible.")
    if getattr(modelo, "n_features_in_", None) != NUM_CARACTERISTICAS:
        raise AgroVisionError(
            "El modelo cargado no espera las 1.280 características del proyecto."
        )
    clases = np.asarray(getattr(modelo, "classes_", []))
    if not np.array_equal(clases, np.arange(len(CLASES_ORIGINALES))):
        raise AgroVisionError("Las clases del modelo no coinciden con los códigos 0–9.")

    return modelo


@lru_cache(maxsize=1)
def cargar_extractor():
    """Carga MobileNetV2 DEFAULT y su transformación oficial una sola vez."""
    try:
        import torch
        import torch.nn as nn
        import torch.nn.functional as F
        from torchvision.models import mobilenet_v2, MobileNet_V2_Weights
    except Exception as exc:
        raise AgroVisionError(
            "No se pudieron importar PyTorch y Torchvision. "
            "Instala las dependencias de requirements.txt."
        ) from exc

    dispositivo = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    pesos = MobileNet_V2_Weights.DEFAULT

    try:
        extractor = mobilenet_v2(weights=pesos)
    except Exception as exc:
        raise AgroVisionError(
            "No se pudieron descargar/cargar los pesos MobileNetV2 DEFAULT. "
            "Comprueba la conexión a Internet en la primera ejecución."
        ) from exc

    extractor.classifier = nn.Identity()
    extractor = extractor.to(dispositivo)
    extractor.eval()
    return torch, F, extractor, pesos.transforms(), dispositivo


def extraer_caracteristicas(imagen: Image.Image) -> np.ndarray:
    """Reproduce la extracción MobileNetV2 del cuaderno y devuelve (1, 1280)."""
    imagen = validar_imagen_pil(imagen)
    torch, functional, extractor, transformacion, dispositivo = cargar_extractor()
    tensor = transformacion(imagen).unsqueeze(0).to(dispositivo)

    with torch.inference_mode():
        salida = extractor.features(tensor)
        salida = functional.adaptive_avg_pool2d(salida, (1, 1))
        salida = torch.flatten(salida, 1)

    caracteristicas = salida.cpu().numpy().astype(np.float32, copy=False)
    if caracteristicas.shape != (1, NUM_CARACTERISTICAS):
        raise AgroVisionError(
            f"MobileNetV2 devolvió {caracteristicas.shape}; se esperaba (1, 1280)."
        )
    if not np.isfinite(caracteristicas).all():
        raise AgroVisionError("La extracción produjo valores no válidos.")
    return caracteristicas


def predecir_caracteristicas(
    caracteristicas: np.ndarray,
    ruta_modelo: str | Path | None = None,
) -> dict[str, Any]:
    """Predice a partir de un vector de 1.280 características."""
    matriz = np.asarray(caracteristicas, dtype=np.float32)
    if matriz.ndim == 1:
        matriz = matriz.reshape(1, -1)
    if matriz.ndim != 2 or matriz.shape != (1, NUM_CARACTERISTICAS):
        raise ValueError(
            f"Se esperaba una matriz con forma (1, {NUM_CARACTERISTICAS})."
        )
    if not np.isfinite(matriz).all():
        raise ValueError("Las características contienen valores NaN o infinitos.")

    ruta = Path(ruta_modelo) if ruta_modelo else RUTA_MODELO_PREDETERMINADA
    modelo = cargar_modelo(str(ruta.resolve()))
    probabilidades = np.asarray(modelo.predict_proba(matriz)[0], dtype=float)
    codigo = int(modelo.predict(matriz)[0])

    if probabilidades.shape != (len(CLASES_ORIGINALES),):
        raise AgroVisionError("El modelo no ha devuelto diez probabilidades.")
    if not np.isfinite(probabilidades).all() or np.any(probabilidades < 0):
        raise AgroVisionError("El modelo ha devuelto probabilidades no válidas.")
    if not np.isclose(probabilidades.sum(), 1.0, atol=1e-5):
        raise AgroVisionError("Las probabilidades devueltas no suman 1.")
    if codigo < 0 or codigo >= len(CLASES_ORIGINALES):
        raise AgroVisionError(f"Código de clase inesperado: {codigo}.")

    orden = np.argsort(probabilidades)[::-1]
    prob_max = float(probabilidades[codigo])
    segunda = float(probabilidades[orden[1]])
    margen = prob_max - segunda
    nivel = nivel_confianza(prob_max)

    detalle = [
        {
            "codigo": int(i),
            "clase_original": CLASES_ORIGINALES[int(i)],
            "nombre": NOMBRES_ES[int(i)],
            "probabilidad": float(probabilidades[int(i)]),
            "porcentaje": float(probabilidades[int(i)] * 100),
        }
        for i in orden
    ]

    aviso = None
    if nivel == "Baja":
        aviso = (
            "Predicción incierta: la probabilidad máxima es baja. "
            "No utilices este resultado como diagnóstico."
        )
    elif nivel == "Media":
        aviso = (
            "Confianza media: conviene revisar la hoja y contrastar el resultado."
        )
    elif margen < 0.10:
        aviso = (
            "Las dos clases principales tienen resultados próximos. "
            "La clasificación puede ser ambigua."
        )

    return {
        "codigo": codigo,
        "clase_original": CLASES_ORIGINALES[codigo],
        "nombre": NOMBRES_ES[codigo],
        "probabilidad": prob_max,
        "porcentaje": prob_max * 100,
        "nivel_confianza": nivel,
        "margen_primera_segunda": float(margen),
        "aviso_incertidumbre": aviso,
        "probabilidades": detalle,
        "caracteristicas_generadas": NUM_CARACTERISTICAS,
        "modelo": "Regresión Logística",
        "extractor": "MobileNetV2 DEFAULT",
    }


def analizar_imagen(
    origen: str | Path | Image.Image,
    ruta_modelo: str | Path | None = None,
) -> dict[str, Any]:
    """Flujo completo: validar imagen, extraer características y predecir."""
    imagen = abrir_imagen(origen)
    caracteristicas = extraer_caracteristicas(imagen)
    return predecir_caracteristicas(caracteristicas, ruta_modelo=ruta_modelo)


def cargar_metadatos() -> dict[str, Any]:
    """Lee los metadatos incluidos con el modelo."""
    ruta = DIRECTORIO / "modelo" / "metadatos.json"
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encuentra el archivo de metadatos: {ruta}")
    return json.loads(ruta.read_text(encoding="utf-8"))
