# 🏢 AgroVisión IA · Las Guerreras
Proyecto final del curso IFCD107 – Especialista en Inteligencia Artificial.
Equipo: Las Guerreras · Cliente de referencia del reto: TurisData Canarias.

1. Descripción del proyecto
AgroVisión IA es un proyecto de inteligencia artificial cuyo objetivo es clasificar imágenes de hojas de tomate en diez categorías: una clase de hoja sana y nueve categorías relacionadas con enfermedades.

El sistema utiliza características visuales extraídas previamente mediante MobileNetV2 y un modelo de clasificación basado en Regresión Logística.

El proyecto incluye el proceso de preparación de datos, comparación y selección de modelos, evaluación, análisis de errores, documentación técnica y un demostrador interactivo desarrollado con Streamlit.

Su finalidad es ofrecer una orientación inicial sobre la posible categoría de una hoja. No constituye un diagnóstico fitosanitario definitivo ni sustituye la valoración de personal técnico especializado.

2. Equipo de trabajo
Integrante	Participación
Montse	Desarrollo y entrenamiento de modelos.
Cande	Desarrollo y entrenamiento de modelos.
Marisol	Desarrollo y entrenamiento de modelos.
Elena	Desarrollo y entrenamiento de modelos.
El trabajo se ha desarrollado de forma colaborativa, compartiendo las tareas de preparación de datos, experimentación, comparación de resultados, evaluación y documentación.

Scrum Master: Mary Elena Llanos Ramírez.

3. Datos utilizados
El proyecto trabaja con un conjunto de 18.160 imágenes de hojas de tomate, distribuidas en diez clases.

Partición	Número de imágenes
Entrenamiento	11.612
Validación	2.914
Test	3.634
Total	18.160
Las imágenes se representan mediante vectores de 1.280 características extraídas con MobileNetV2.

La fuente de datos utilizada es PlantVillage. La documentación del proyecto recoge una licencia declarada CC BY-SA 3.0, cuya atribución y condiciones deben respetarse al reutilizar o redistribuir los datos.

4. Modelo seleccionado y resultados
Tras comparar distintos algoritmos de clasificación, se seleccionó una canalización de procesamiento formada por:

StandardScaler: normalización de las características.
LogisticRegression: clasificación multiclase.
La implementación utiliza scikit-learn 1.6.1.

Resultados de evaluación en TEST
Métrica	Resultado
Accuracy	0,9428
Precisión macro	0,9252
Recall macro	0,9303
F1 macro	0,9270
ROC-AUC macro OvR	0,9969
El conjunto de test contiene 3.634 imágenes. En la evaluación documentada se obtuvieron 3.426 aciertos y 208 errores.

La clase Early blight presentó las mayores dificultades de clasificación, por lo que requiere especial atención al interpretar los resultados.

Estos resultados corresponden al conjunto de datos evaluado y no garantizan el mismo rendimiento con fotografías tomadas en explotaciones agrícolas o en condiciones reales de campo.

5. Estructura del repositorio
El repositorio se organiza por sprints y contiene los recursos comunes del proyecto.

IFCD107-LAS-GUERRERAS/
│
├── data/
├── docs/
├── notebooks/
├── src/
│
├── sprint-01/
├── sprint-02/
├── ...
├── sprint-14/
├── sprint-15/
├── sprint-16/
└── sprint-17/
Entregables principales de Sprint 16
sprint-16/
│
├── README.md
│
├── demostrador/
│   ├── app.py
│   ├── logica.py
│   ├── comprobar_entorno.py
│   ├── probar_a_mano.py
│   ├── requirements.txt
│   ├── modelo/
│   ├── tests/
│   └── pruebas_manual/
│
└── docs/
    ├── Memoria_tecnica.pdf
    ├── model_card.md
    └── riesgos_eticos.md
Los cuadernos de entrenamiento y evaluación, los datos, los modelos y los documentos adicionales se encuentran en las carpetas correspondientes del repositorio.

6. Cómo reproducir el proyecto
6.1. Cuadernos de entrenamiento y evaluación
Para reproducir el trabajo de modelado:

Descargar o clonar el repositorio.
Abrir Google Colab.
Cargar los cuadernos correspondientes de Sprint 15 y Sprint 16.
Comprobar que están disponibles los archivos de características y los artefactos del modelo indicados en cada cuaderno.
Instalar las dependencias necesarias.
Ejecutar las celdas de arriba abajo, respetando el orden de ejecución.
El cuaderno de entrenamiento permite comparar y seleccionar modelos. El cuaderno de evaluación analiza el modelo seleccionado y sus resultados.

La reproducción depende de disponer de los archivos de datos y características generados en las etapas anteriores.

6.2. Demostrador interactivo
El demostrador se encuentra en:

sprint-16/demostrador/

Requisitos del entorno:

Python 3.11.15.
Dependencias especificadas en requirements.txt.
Modelo final y metadatos incluidos en la carpeta modelo/.
Instalación en Windows con uv:

Abrir PowerShell dentro de la carpeta sprint-16/demostrador y ejecutar:

uv venv .venv --python 3.11.15
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
Comprobación del entorno:

.\.venv\Scripts\python.exe comprobar_entorno.py
Ejecución de las pruebas:

.\.venv\Scripts\python.exe -m pytest -q
Lanzamiento de la aplicación:

.\.venv\Scripts\python.exe -m streamlit run app.py
Streamlit abrirá el demostrador en el navegador.

**Aviso sobre MobileNetV2:** La primera vez que se ejecute el demostrador y se procesen imágenes, puede ser necesario descargar los pesos preentrenados oficiales de MobileNetV2 (DEFAULT). Para realizar esta descarga se necesita conexión a Internet. Una vez descargados y almacenados en la caché local, no será necesario volver a descargarlos en las siguientes ejecuciones, salvo que se elimine dicha caché.

7. Demostrador AgroVisión IA
La aplicación permite:

Cargar una imagen de una hoja de tomate.
Validar el archivo seleccionado.
Procesar la imagen y obtener una predicción.
Consultar las probabilidades de las diez clases.
Visualizar gráficamente los resultados.
Consultar avisos sobre incertidumbre y limitaciones.
La aplicación incorpora validaciones para entradas incorrectas y archivos vacíos.

8. IA responsable, riesgos y limitaciones
AgroVisión IA es un sistema experimental de clasificación de imágenes vegetales.

Se deben tener presentes las siguientes limitaciones:

El modelo solo contempla las diez clases utilizadas durante el entrenamiento.
No se ha demostrado su generalización a fotografías reales de campo.
Las condiciones de iluminación, fondo, cámara y calidad de imagen pueden afectar a las predicciones.
Early blight presenta un rendimiento inferior al de otras clases.
No se ha validado una calibración probabilística ni un umbral de abstención.
No debe utilizarse para establecer diagnósticos definitivos ni prescribir tratamientos.
La predicción debe interpretarse como una orientación inicial y debe ser revisada por una persona con conocimientos agronómicos antes de tomar decisiones.

La documentación de riesgos éticos y la Model Card recogen el uso previsto, las limitaciones, los riesgos y las medidas de supervisión humana.

9. Tecnologías utilizadas
Python.
Google Colab.
NumPy.
Pandas.
PyTorch.
Torchvision.
MobileNetV2.
Scikit-learn.
Joblib.
Streamlit.
Pytest.
Git y GitHub.
10. Licencias y fuentes
Los datos de referencia proceden de PlantVillage. La documentación del proyecto recoge la licencia CC BY-SA 3.0 declarada para el conjunto consultado. Deben conservarse la atribución y las condiciones de reutilización correspondientes.

No consta una licencia independiente explícita para el código y el modelo del repositorio.

11. Documentación del proyecto
Los documentos principales de la entrega incluyen:

Memoria técnica.
Model Card del modelo seleccionado.
Registro de riesgos éticos.
Cuadernos de entrenamiento y evaluación.
Demostrador interactivo.
Pruebas automatizadas y manuales.
12. Repositorio
Las Guerreras – IFCD107

https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS


## Revisión con la rúbrica

Prueba en limpio del demostrador (revisión docente, 13/12/2026, clon nuevo de GitHub, commit `4f96002`, Linux, Python 3.13.18 con las versiones de `sprint-16/demostrador/requirements.txt`):

- `comprobar_entorno.py`: todas las dependencias disponibles.
- `pytest -q` desde `sprint-16/demostrador/`: 21 pruebas superadas, 0 saltadas.
- `streamlit run app.py`: arranca sin errores.
- No verificado en esa prueba: la predicción desde una foto (descarga de pesos de MobileNetV2 bloqueada en ese entorno).

Pendiente del equipo: que una persona que no escribió este README repita la instalación con Python 3.11.15 y anote aquí quién la hizo y si algo falló.
