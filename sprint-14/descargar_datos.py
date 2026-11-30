import csv
import hashlib
import shutil
import zipfile
from pathlib import Path

from huggingface_hub import hf_hub_download


# --------------------------------------------------
# 1. CONFIGURACIÓN
# --------------------------------------------------

REPOSITORIO = "mohanty/PlantVillage"
ARCHIVO = "data.zip"
REVISION = "9e97599868962bd0079b8db4b7f1efa9185fa1e7"

MD5_ESPERADO = "c870563e10d0fe13f94870c49137f5a9"
TOTAL_ESPERADO = 18160

CARPETA_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_DATOS = CARPETA_PROYECTO / "data"

NOMBRE_CSV = "plantvillage_tomate_metadata_auditado.csv"


# --------------------------------------------------
# 2. LOCALIZAR EL CSV AUDITADO
# --------------------------------------------------

archivos_csv = list(CARPETA_PROYECTO.rglob(NOMBRE_CSV))

archivos_csv = [
    ruta for ruta in archivos_csv
    if "data" not in ruta.parts
    and ".git" not in ruta.parts
]

if len(archivos_csv) != 1:
    raise FileNotFoundError(
        f"Se esperaba encontrar un único CSV llamado {NOMBRE_CSV}. "
        f"Encontrados: {len(archivos_csv)}"
    )

ruta_csv = archivos_csv[0]

print("CSV encontrado:", ruta_csv)


# --------------------------------------------------
# 3. DESCARGAR EL ZIP CON SU REVISIÓN EXACTA
# --------------------------------------------------

print("\nDescargando dataset desde Hugging Face...")

ruta_zip = hf_hub_download(
    repo_id=REPOSITORIO,
    filename=ARCHIVO,
    repo_type="dataset",
    revision=REVISION
)

print("Descarga completada.")


# --------------------------------------------------
# 4. COMPROBAR EL MD5
# --------------------------------------------------

print("\nComprobando integridad del ZIP...")

md5 = hashlib.md5()

with open(ruta_zip, "rb") as archivo:
    for bloque in iter(lambda: archivo.read(1024 * 1024), b""):
        md5.update(bloque)

md5_calculado = md5.hexdigest()

print("MD5 calculado:", md5_calculado)

if md5_calculado != MD5_ESPERADO:
    raise ValueError(
        "El MD5 no coincide. No se extraerán los datos."
    )

print("MD5 correcto.")


# --------------------------------------------------
# 5. LEER LAS RUTAS DEL CSV
# --------------------------------------------------

print("\nLeyendo imágenes del CSV...")

rutas_imagenes = []

with open(ruta_csv, "r", encoding="utf-8-sig", newline="") as archivo:
    lector = csv.DictReader(archivo)

    for fila in lector:
        ruta = fila["image_path"].replace("\\", "/")
        rutas_imagenes.append(ruta)

if len(rutas_imagenes) != TOTAL_ESPERADO:
    raise ValueError(
        f"Se esperaban {TOTAL_ESPERADO} registros, "
        f"pero se encontraron {len(rutas_imagenes)}."
    )

if len(set(rutas_imagenes)) != TOTAL_ESPERADO:
    raise ValueError("Hay rutas duplicadas en el CSV.")

print("Registros encontrados:", len(rutas_imagenes))


# --------------------------------------------------
# 6. EXTRAER ÚNICAMENTE LAS IMÁGENES DEL CSV
# --------------------------------------------------

print("\nExtrayendo imágenes auditadas...")

CARPETA_DATOS.mkdir(parents=True, exist_ok=True)

extraidas = 0

with zipfile.ZipFile(ruta_zip, "r") as zip_ref:

    nombres_zip = set(zip_ref.namelist())

    # Comprobar que todas las imágenes están en el ZIP
    faltantes = [
        ruta for ruta in rutas_imagenes
        if ruta not in nombres_zip
    ]

    if faltantes:
        raise FileNotFoundError(
            f"Hay {len(faltantes)} imágenes del CSV "
            "que no aparecen en el ZIP."
        )

    for ruta in rutas_imagenes:

        ruta_relativa = Path(ruta)

        if ruta_relativa.is_absolute() or ".." in ruta_relativa.parts:
            raise ValueError(f"Ruta no válida: {ruta}")

        destino = CARPETA_DATOS / ruta_relativa

        destino.parent.mkdir(parents=True, exist_ok=True)

        with zip_ref.open(ruta) as origen:
            with open(destino, "wb") as salida:
                shutil.copyfileobj(origen, salida)

        extraidas += 1

        if extraidas % 1000 == 0:
            print(f"Imágenes extraídas: {extraidas}")


# --------------------------------------------------
# 7. RESULTADO FINAL
# --------------------------------------------------

print("\nDescarga y extracción finalizadas.")
print("Imágenes extraídas:", extraidas)
print("Carpeta de destino:", CARPETA_DATOS)

if extraidas != TOTAL_ESPERADO:
    raise RuntimeError("El número de imágenes extraídas no coincide.")

print("Comprobación final correcta.")
