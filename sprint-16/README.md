# SPRINT 16 – AGROVISIÓN IA

## 1. El reto

El objetivo del proyecto AgroVisión IA es desarrollar un sistema de inteligencia artificial capaz de clasificar imágenes de hojas de tomate en diez clases, identificando las distintas enfermedades y el estado de salud de las plantas.

Para ello, se ha utilizado MobileNetV2 como extractor de características y se han comparado diferentes modelos de clasificación hasta seleccionar la Regresión Logística como modelo candidato final.

En este Sprint 16 se completa la evaluación del modelo, se analizan sus resultados, se documentan sus limitaciones y riesgos éticos y se prepara un demostrador que permite probar el funcionamiento de AgroVisión IA.

## 2. Qué se entrega

### Sprint 15 – Desarrollo y selección del modelo

El archivo `03_modelos.ipynb`, correspondiente al Sprint 15, contiene el desarrollo y la comparación de los modelos de clasificación.

Se estudiaron los siguientes algoritmos:

- Regresión Logística.
- Random Forest.
- Support Vector Machine (SVM).
- MLPClassifier.
- Gradient Boosting como experimento adicional.

Tras comparar los resultados, se seleccionó la Regresión Logística como modelo candidato final, teniendo en cuenta su rendimiento y su menor coste computacional.

### MobileNetV2 – Sprint 15

MobileNetV2 se utiliza como extractor de características de las imágenes de hojas de tomate. Su función es transformar cada imagen en un vector numérico de 1.280 características que posteriormente utilizan los modelos de clasificación.

| Característica | Descripción |
|---|---|
| Función | Extracción de características de imágenes de hojas de tomate para clasificarlas en 10 clases |
| Arquitectura | MobileNetV2 |
| Pesos | `MobileNet_V2_Weights.DEFAULT` |
| Características por imagen | 1.280 |
| Imágenes de entrenamiento | 11.612 |
| Imágenes de validación | 2.914 |
| Imágenes de prueba | 3.634 |
| Número de clases | 10 |
| Total de imágenes | 18.160 |

Los pesos preentrenados se cargan mediante Torchvision utilizando `MobileNet_V2_Weights.DEFAULT`. Si no están disponibles en la caché del entorno de ejecución, Torchvision los descarga automáticamente, por lo que es necesaria una conexión a Internet la primera vez.

El archivo `caracteristicas_agrovision.npz`, situado en `sprint-15/datos/`, contiene las características extraídas y sus correspondientes conjuntos de entrenamiento, validación y prueba.

### Sprint 16 – Evaluación final

El archivo `04_evaluacion.ipynb` corresponde al Sprint 16 y recoge la evaluación del modelo candidato final.

Se realizan las comprobaciones de los datos, se generan las predicciones individuales, se analizan los errores y se calculan las métricas de evaluación.

Los resultados obtenidos sobre el conjunto de prueba (TEST) son:

| Métrica | Resultado |
|---|---:|
| Accuracy | 94,28 % |
| Precisión macro | 92,52 % |
| Recall macro | 93,03 % |
| F1 macro | 92,70 % |
| ROC-AUC macro OvR | 99,69 % |

También se realiza un análisis de los errores de clasificación, identificándose 208 imágenes clasificadas incorrectamente.

Se presta especial atención a la clase Early blight, cuyo recall inicial en TEST fue del 74,42 %. Durante la experimentación se estudió un ajuste del umbral de decisión utilizando exclusivamente las predicciones OOF del conjunto de entrenamiento. El umbral seleccionado fue 0,46.

En la evaluación experimental, este ajuste permitió alcanzar un recall de Early blight del 74,88 % y un F1 macro del 92,81 %. Sin embargo, este ajuste no está integrado en el demostrador entregado: la aplicación utiliza directamente las predicciones del modelo de Regresión Logística, sin aplicar el umbral 0,46. Por tanto, las métricas del ajuste se presentan como resultado experimental y no como resultado del funcionamiento actual de la aplicación.
El cuaderno incluye también el análisis mediante bootstrap estratificado, con 300 remuestreos y semilla 42, para estudiar la variabilidad de las métricas.

### Documentación del proyecto

Dentro de `sprint-16/docs/` se encuentran los siguientes documentos:

- `Memoria_tecnica.pdf`: memoria técnica del proyecto.
- `model_card.md`: ficha técnica del modelo, con información sobre su funcionamiento, resultados, limitaciones y uso previsto.
- `riesgos_eticos.md`: análisis de los riesgos éticos asociados al sistema.

El README del Sprint 16 recoge también la organización y la información necesaria para comprender la memoria técnica.

Los archivos principales son:

- `app.py`: aplicación del demostrador.
- `logica.py`: funciones y lógica de clasificación.
- `modelo/`: modelo entrenado, clases y metadatos.
- `tests/`: pruebas automatizadas del demostrador.
- `pruebas_manual/`: documentación de las pruebas manuales.
- `requirements.txt`: dependencias necesarias.

Para ejecutar el demostrador:

1. Acceder a la carpeta `sprint-16/demostrador/`.
2. Instalar las dependencias con `pip install -r requirements.txt`.
3. Ejecutar la aplicación con:

   `streamlit run app.py`

## 3. Reparto de tareas

El equipo está formado por Montse, Cande, Marisol y Elena.

Durante el desarrollo del proyecto se repartieron los experimentos de clasificación para comparar diferentes algoritmos:

- **Montse:** Regresión Logística.
- **Cande:** Random Forest.
- **Elena:** Support Vector Machine (SVM).
- **Marisol:** MLPClassifier y experimento adicional con Gradient Boosting.

Posteriormente, se pusieron en común los resultados para comparar los modelos y seleccionar el candidato final.

## 4. Trabajo conjunto

El trabajo se ha desarrollado de forma colaborativa, compartiendo los resultados de los experimentos y revisando conjuntamente las decisiones tomadas durante el proyecto.

Se han realizado tareas de:

- Preparación y análisis de los datos.
- Extracción de características mediante MobileNetV2.
- Entrenamiento y comparación de modelos de clasificación.
- Selección del modelo candidato final.
- Evaluación de los resultados sobre el conjunto de prueba.
- Análisis de errores y limitaciones.
- Elaboración de la memoria técnica y la Model Card.
- Identificación de riesgos éticos.
- Desarrollo y comprobación del demostrador.

La Regresión Logística fue seleccionada como modelo candidato final por ofrecer un buen rendimiento y un coste computacional reducido frente a otras alternativas estudiadas.

## 5. Reproducibilidad

Para facilitar la reproducción del proyecto se documentan los archivos utilizados, las dependencias, las versiones de las herramientas y las semillas aleatorias.

El desarrollo y la ejecución de los cuadernos se han realizado en Google Colab.

Las principales tecnologías y bibliotecas utilizadas son:

- Python 3.11.15.
- NumPy 2.4.6.
- Pandas 2.2.3.
- Scikit-learn 1.6.1.
- PyTorch.
- Torchvision.

Se utiliza la semilla aleatoria 42 en los procesos en los que corresponde para facilitar la reproducibilidad de los resultados.

Los archivos de datos, características extraídas, modelos y resultados registrados permiten conservar los elementos necesarios para repetir y comprobar las distintas fases del proyecto.

El archivo `caracteristicas_agrovision.npz` contiene las características extraídas mediante MobileNetV2. El modelo candidato y los archivos de resultados se utilizan en la fase de evaluación del Sprint 16.

La documentación de las versiones, los parámetros, los resultados y los procedimientos de evaluación permite dejar constancia del proceso seguido y facilita futuras revisiones del proyecto.

### Vídeo de demostración

Puedes ver el funcionamiento del demostrador AgroVisión IA en el siguiente enlace:

[Ver vídeo de demostración](https://drive.google.com/file/d/1xqIx0ZZXjnj0vfSwjlglQhks_Py41dlY/view)

## 6. Revisión con la rúbrica

La revisión del proyecto se ha realizado teniendo en cuenta los criterios de corrección técnica, reproducibilidad, análisis y comunicación al cliente e IA responsable.

| Criterio | Evidencias y comprobaciones |
|---|---|
| **Corrección técnica** | Se ha desarrollado un clasificador basado en características extraídas mediante MobileNetV2 y Regresión Logística. La evaluación final sobre TEST obtuvo un accuracy del 94,28 % y un F1 macro del 92,70 %. |
| **Reproducibilidad** | Se han documentado las versiones de las herramientas, las dependencias, la estructura del demostrador y las instrucciones de ejecución. Las pruebas automatizadas se ejecutaron con `pytest -q`, obteniendo 21 pruebas superadas. |
| **Análisis y comunicación al cliente** | Se han presentado las métricas de evaluación, el análisis de errores y las limitaciones del modelo, prestando especial atención a la clasificación de la clase Early blight. |
| **IA responsable** | Se han documentado los riesgos, las limitaciones y el uso previsto del sistema. Se indica que las predicciones son orientativas y que no sustituyen la revisión de una persona experta. |

### Comprobación del demostrador

Se comprobó el funcionamiento del demostrador en el equipo utilizado durante las sesiones de clase. La aplicación se ejecutó correctamente, permitió introducir imágenes y mostró las predicciones del modelo.

Las pruebas automatizadas finalizaron con 21 pruebas superadas.

La comprobación se realizó en el entorno disponible durante las sesiones de trabajo; no se presenta como una prueba independiente en otro ordenador.
