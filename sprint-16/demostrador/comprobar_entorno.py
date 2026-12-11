"""Diagnóstico no destructivo del intérprete activo en Visual Studio Code."""
import importlib.util
import sys

print("Python activo:", sys.version.split()[0])
print("Ejecutable:", sys.executable)
paquetes = {
    "numpy": "numpy",
    "scikit-learn": "sklearn",
    "joblib": "joblib",
    "Pillow": "PIL",
    "PyTorch": "torch",
    "Torchvision": "torchvision",
    "Streamlit": "streamlit",
    "pytest": "pytest",
}
faltan = []
for nombre, modulo in paquetes.items():
    disponible = importlib.util.find_spec(modulo) is not None
    print(f"{nombre}: {'disponible' if disponible else 'NO DISPONIBLE'}")
    if not disponible:
        faltan.append(nombre)
if faltan:
    print("\\nEste intérprete no tiene todas las dependencias:", ", ".join(faltan))
    print("No se ha instalado ni modificado nada.")
    raise SystemExit(2)
print("\\nEntorno: las dependencias principales están disponibles.")
