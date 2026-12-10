from pathlib import Path
import numpy as np
import pytest
from PIL import Image

from logica import (
    CLASES_ORIGINALES,
    NOMBRES_ES,
    NUM_CARACTERISTICAS,
    abrir_imagen,
    nivel_confianza,
    predecir_caracteristicas,
    validar_umbral,
)

BASE = Path(__file__).resolve().parents[1]
MODELO = BASE / "modelo" / "agrovision_modelo_final.joblib"


def test_hay_diez_clases_y_correspondencia_univoca():
    assert len(CLASES_ORIGINALES) == 10
    assert len(NOMBRES_ES) == 10
    assert len(set(CLASES_ORIGINALES)) == 10


@pytest.mark.parametrize(
    ("probabilidad", "esperado"),
    [
        (0.90, "Alta"),
        (0.80, "Alta"),
        (0.79, "Media"),
        (0.55, "Media"),
        (0.54, "Baja"),
        (0.10, "Baja"),
    ],
)
def test_nivel_confianza(probabilidad, esperado):
    assert nivel_confianza(probabilidad) == esperado


@pytest.mark.parametrize("valor", [-0.01, 1.01, float("nan"), "texto"])
def test_umbral_invalido(valor):
    with pytest.raises(ValueError):
        validar_umbral(valor)


def test_umbral_valido():
    assert validar_umbral(0.60) == pytest.approx(0.60)


def test_rechaza_vector_con_dimension_incorrecta():
    with pytest.raises(ValueError, match="1280"):
        predecir_caracteristicas(np.zeros(1279, dtype=np.float32), MODELO)


def test_rechaza_caracteristicas_no_finitas():
    x = np.zeros(NUM_CARACTERISTICAS, dtype=np.float32)
    x[10] = np.nan
    with pytest.raises(ValueError, match="NaN"):
        predecir_caracteristicas(x, MODELO)


def test_abre_imagen_pil_y_convierte_a_rgb():
    imagen = Image.new("L", (32, 32), color=120)
    salida = abrir_imagen(imagen)
    assert salida.mode == "RGB"
    assert salida.size == (32, 32)


def test_rechaza_archivo_con_extension_no_admitida(tmp_path):
    ruta = tmp_path / "archivo.txt"
    ruta.write_text("no es una imagen", encoding="utf-8")
    with pytest.raises(ValueError, match="Formato no admitido"):
        abrir_imagen(ruta)


def test_rechaza_archivo_danado_con_extension_de_imagen(tmp_path):
    ruta = tmp_path / "archivo.jpg"
    ruta.write_text("esto no es una imagen", encoding="utf-8")
    with pytest.raises(ValueError, match="imagen válida"):
        abrir_imagen(ruta)


def test_pipeline_real_predice_con_1280_caracteristicas():
    if not MODELO.is_file():
        pytest.skip("No está disponible el modelo empaquetado.")
    resultado = predecir_caracteristicas(
        np.zeros(NUM_CARACTERISTICAS, dtype=np.float32),
        ruta_modelo=MODELO,
    )
    assert resultado["codigo"] in range(10)
    assert resultado["nombre"] in NOMBRES_ES
    assert len(resultado["probabilidades"]) == 10
    assert sum(x["probabilidad"] for x in resultado["probabilidades"]) == pytest.approx(1.0, abs=1e-5)
    assert resultado["nivel_confianza"] in {"Alta", "Media", "Baja"}
