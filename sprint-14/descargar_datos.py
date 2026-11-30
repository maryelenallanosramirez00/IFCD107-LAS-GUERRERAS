import csv
import hashlib
import shutil
import zipfile
from pathlib import Path, PurePosixPath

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
RUTA_CSV = CARPETA_PROYECTO / "sprint-14" / "plantvillage_tomate_metadata_auditado.csv"
CARPETA_DATOS = CARPETA_PROYECTO / "data"


# --------------------------------------------------
# 2. COMPROBAR EL CSV
# --------------------------------------------------

if not RUTA_CSV.is_file():
    raise FileNotFoundError(f"No se encuentra el CSV: {RUTA_CSV}")

with open(RUTA_CSV, "r", encoding="utf-8-sig", newline="") as archivo:
    lector = csv.DictReader(archivo)
    rutas_imagenes = [fila["image_path"] for fila in lector]

if len(rutas_imagenes) != TOTAL_ESPERADO:
    raise ValueError(
        f"Se esperaban {TOTAL_ESPERADO} registros, "
        f"pero se encontraron {len(rutas_imagenes)}."
    )

if len(set(rutas_imagenes)) != TOTAL_ESPERADO:
    raise ValueError("El CSV contiene rutas duplicadas.")

print("CSV correcto:", len(rutas_imagenes), "registros")


# --------------------------------------------------
# 3. DESCARGAR DATASET
# --------------------------------------------------

print("\nDescargando PlantVillage...")

ruta_zip = hf_hub_download(
    repo_id=REPOSITORIO,
    filename=ARCHIVO,
    repo_type="dataset",
    revision=REVISION
)

print("ZIP descargado:", ruta_zip)


# --------------------------------------------------
# 4. VERIFICAR MD5
# --------------------------------------------------

print("\nComprobando integridad del ZIP...")

md5 = hashlib.md5()

with open(ruta_zip, "rb") as archivo:
    for bloque in iter(lambda: archivo.read(1024 * 1024), b""):
        md5.update(bloque)

md5_calculado = md5.hexdigest()

print("MD5 calculado:", md5_calculado)

if md5_calculado != MD5_ESPERADO:
    raise ValueError("El MD5 no coincide. Se cancela la extracción.")

print("MD5 verificado correctamente.")


# --------------------------------------------------
# 5. COMPROBAR RUTAS DENTRO DEL ZIP
# --------------------------------------------------

print("\nComprobando imágenes dentro del ZIP...")

CARPETA_DATOS.mkdir(parents=True, exist_ok=True)

extraidas = 0

with zipfile.ZipFile(ruta_zip, "r") as zip_ref:

    nombres_zip = set(zip_ref.namelist())

    faltantes = [
        ruta for ruta in rutas_imagenes
        if ruta not in nombres_zip
    ]

    if faltantes:
        raise FileNotFoundError(
            f"Hay {len(faltantes)} imágenes que no aparecen en el ZIP."
        )

    print("Las 18.160 rutas están presentes en el ZIP.")


    # --------------------------------------------------
    # 6. EXTRAER SOLO LAS IMÁGENES AUDITADAS
    # --------------------------------------------------

    print("\nExtrayendo imágenes...")

    for ruta in rutas_imagenes:

        ruta_relativa = PurePosixPath(ruta)

        if ruta_relativa.is_absolute() or ".." in ruta_relativa.parts:
            raise ValueError(f"Ruta no válida: {ruta}")

        destino = CARPETA_DATOS.joinpath(*ruta_relativa.parts)
        destino.parent.mkdir(parents=True, exist_ok=True)

        with zip_ref.open(ruta) as origen:
            with open(destino, "wb") as salida:
                shutil.copyfileobj(origen, salida)

        extraidas += 1

        if extraidas % 1000 == 0:
            print("Imágenes extraídas:", extraidas)


# --------------------------------------------------
# 7. VERIFICACIÓN FINAL
# --------------------------------------------------

encontradas = sum(
    (CARPETA_DATOS.joinpath(*PurePosixPath(ruta).parts)).is_file()
    for ruta in rutas_imagenes
)

print("\nRESULTADO FINAL")
print("Imágenes extraídas:", extraidas)
print("Imágenes verificadas:", encontradas)
print("Imágenes faltantes:", TOTAL_ESPERADO - encontradas)
print("Carpeta de destino:", CARPETA_DATOS)

if extraidas != TOTAL_ESPERADO or encontradas != TOTAL_ESPERADO:
    raise RuntimeError("La extracción no se ha completado correctamente.")

print("\nDESCARGA Y EXTRACCIÓN CORRECTAS")
