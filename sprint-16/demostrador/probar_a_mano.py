"""
Cinco pruebas manuales para AgroVisión IA.
Añade tres fotografías REALES de hojas de tomate:
  pruebas_manual/hoja_1.jpg
  pruebas_manual/hoja_2.jpg
  pruebas_manual/hoja_3.jpg
Ejecuta desde demostrador: python probar_a_mano.py
"""
from pathlib import Path
import tempfile

from logica import analizar_imagen, abrir_imagen

BASE = Path(__file__).resolve().parent
CARPETA = BASE / "pruebas_manual"
FOTOS = [CARPETA / f"hoja_{i}.jpg" for i in range(1, 4)]

def probar_foto(ruta):
    resultado = analizar_imagen(ruta)
    return (
        f"{resultado['nombre']} · "
        f"{resultado['porcentaje']:.1f}% · "
        f"confianza {resultado['nivel_confianza']}"
    )

def debe_rechazar(nombre, ruta):
    try:
        abrir_imagen(ruta)
    except (ValueError, FileNotFoundError) as exc:
        print(f"{nombre}: CORRECTO · archivo rechazado: {exc}")
        return True
    except Exception as exc:
        print(f"{nombre}: FALLO · excepción inesperada: {type(exc).__name__}: {exc}")
        return False
    print(f"{nombre}: FALLO · se aceptó un archivo que debía rechazarse")
    return False

faltan = [p.name for p in FOTOS if not p.is_file()]
if faltan:
    raise SystemExit(
        "No se puede completar la prueba manual: faltan estas tres fotos reales "
        f"en {CARPETA}: {', '.join(faltan)}. No se sustituyen por imágenes inventadas."
    )

resultados = []
for i, foto in enumerate(FOTOS, start=1):
    try:
        detalle = probar_foto(foto)
        print(f"Normal {i}: CORRECTO · {detalle}")
        resultados.append(True)
    except Exception as exc:
        print(f"Normal {i}: FALLO · {type(exc).__name__}: {exc}")
        resultados.append(False)

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    archivo_no_imagen = tmp / "entrada.txt"
    archivo_no_imagen.write_text("esto no es una imagen", encoding="utf-8")
    resultados.append(debe_rechazar("Imposible (archivo no imagen)", archivo_no_imagen))

    archivo_vacio = tmp / "vacia.jpg"
    archivo_vacio.write_bytes(b"")
    resultados.append(debe_rechazar("Vacía (archivo JPG de 0 bytes)", archivo_vacio))

superadas = sum(resultados)
print(f"\\nResultado: {superadas}/5 casos superados.")
if superadas != 5:
    raise SystemExit(1)
