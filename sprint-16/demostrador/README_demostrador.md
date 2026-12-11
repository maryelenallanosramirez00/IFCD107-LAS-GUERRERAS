# Demostrador AgroVisión IA · Sprint 16

Aplicación local para clasificar fotografías de hojas de tomate con el modelo real del equipo Las Guerreras.

## Entorno objetivo

- Visual Studio Code en Windows.
- Python 3.11.x (incluido Python 3.11.15, detectado en el ordenador del aula).
- `scikit-learn==1.6.1`, necesario porque el Pipeline `.joblib` se guardó con esa versión.
- Dependencias exactas en `requirements.txt`.

**No requiere Python 3.13.** El paquete anterior pedía Python 3.13.18, que no coincide con el intérprete detectado en el aula. Esta versión del demostrador se adapta a Python 3.11.

**Importante sobre los permisos del aula:** el intérprete que se detectó en el terminal (`...hermes-agent\\venv\\Scripts\\python.exe`) no tenía `pip` ni `scikit-learn`. Este paquete no puede añadir bibliotecas a un intérprete bloqueado. Primero hay que seleccionar en VS Code el entorno de Python que se utilizó cuando la aplicación funcionó. No se debe instalar nada en el equipo ni cambiar políticas del centro sin autorización.

## Archivos

- `app.py`: interfaz Streamlit.
- `logica.py`: validación, extracción MobileNetV2 y predicción.
- `modelo/agrovision_modelo_final.joblib`: Pipeline original StandardScaler + LogisticRegression.
- `modelo/metadatos.json`: versiones, datos, `auc_test` y limitaciones.
- `modelo/clases.json`: correspondencia de las diez clases.
- `tests/`: pruebas automáticas.
- `probar_a_mano.py`: cinco pruebas manuales.
- `comprobar_entorno.py`: diagnóstico que no instala ni modifica nada.

## 1. Comprobar el intérprete en Visual Studio Code

Abre esta carpeta `demostrador` en VS Code. Pulsa `Ctrl+Shift+P` → `Python: Select Interpreter` y selecciona el entorno en el que se ejecutó la aplicación anteriormente.

En Terminal → Nuevo terminal, ejecuta:

```powershell
python comprobar_entorno.py
```

Si faltan paquetes, no continúes con ese intérprete. Selecciona el entorno autorizado que ya tenga las dependencias. En ordenadores administrados, la instalación puede estar restringida.

## 2. Dependencias para una instalación autorizada

Solo si el centro permite crear un entorno e instalar paquetes, desde esta carpeta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No se necesita permiso de administrador para un entorno virtual normal, pero las políticas del centro pueden impedirlo. Si falla la creación o instalación, detente y consulta al responsable TIC. No cambies la política de ejecución del equipo.

## 3. Ejecutar pruebas automáticas

Desde `demostrador` y con el entorno correcto:

```powershell
python -m pytest -q
```

Las tres pruebas propias del Paso 4 verifican una imagen válida, un archivo vacío y un archivo que no es imagen. Las demás pruebas comprueban las diez clases, validaciones y compatibilidad del Pipeline.

## 4. Cinco pruebas manuales

Copia tres fotografías reales de hojas de tomate a `pruebas_manual` y nómbralas exactamente:

- `hoja_1.jpg`
- `hoja_2.jpg`
- `hoja_3.jpg`

Ejecuta:

```powershell
python probar_a_mano.py
```

Se analizan las tres fotos reales. Después se rechaza un archivo de texto y un JPG vacío. El rechazo controlado de los dos últimos cuenta como prueba superada. El resultado esperado es `5/5 casos superados`.

No se incluyen fotografías ficticias para simular una prueba real. Las tres fotos deben aportarlas las integrantes del equipo.

## 5. Abrir la aplicación

```powershell
python -m streamlit run app.py
```

La primera ejecución puede necesitar descargar los pesos oficiales MobileNetV2 DEFAULT. Se requiere conexión a Internet para esa descarga si los pesos no están ya en caché.

## 6. Aviso de incertidumbre y límites

La interfaz muestra la clase, las probabilidades y un nivel orientativo. Los cortes de confianza son reglas de presentación, no una calibración clínica. `auc_test: 0.9969` es el ROC-AUC macro OvR global obtenido en TEST; no es la confianza de una fotografía individual.

El modelo clasifica únicamente entre diez clases conocidas. Tras la mitigación del Sprint 16, el recall más bajo fue Tizón temprano (0,7488). No hay metadatos para medir resultados por iluminación, fondo, dispositivo o procedencia. No usar para diagnóstico definitivo ni para prescribir tratamientos.

## 7. Prueba en limpio

Para cumplir la prueba en limpio del docente, otra persona debe copiar la carpeta a una ubicación nueva y seguir este README sin reutilizar el entorno virtual anterior. Registrar intérprete, versiones, resultado de `pytest`, ejecución de Streamlit y cualquier incidencia. **No se afirma que esta prueba se haya realizado por el mero hecho de incluir estas instrucciones.**

## 8. Seguridad y entrega

Carga únicamente el `.joblib` incluido y de confianza. No subas `.venv/`, `__pycache__/` ni fotografías privadas. Entrega la carpeta del demostrador y sus archivos de código/modelo según las instrucciones del Sprint 16.
