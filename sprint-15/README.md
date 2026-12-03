LÉAME · Sprint 15

Seguimiento de experimentos y reproducibilidad

Equipo: Las Guerreras
Proyecto: AgroVisión IA
Sprint: 15
Sesión: Seguimiento de experimentos en clase

1. Objetivo de la sesión

Preparar un sistema de seguimiento de experimentos que permita registrar, comparar y reproducir los resultados de los distintos modelos de Machine Learning utilizados en AgroVisión IA.

El objetivo del proyecto es clasificar enfermedades en imágenes de hojas de tomate mediante características visuales extraídas previamente con MobileNetV2.

2. Actividades realizadas

A1. Fijación de semillas

Se utiliza la semilla 42 como referencia para facilitar la reproducibilidad de los experimentos.

En el cuaderno se fijan las semillas de:

random

numpy

También se utiliza np.random.seed(42) para controlar la generación de números aleatorios de NumPy.

La semilla común permite reducir las diferencias entre ejecuciones, aunque no garantiza por sí sola que todos los procesos sean idénticos en cualquier entorno.

A2. Ficha del entorno

Se registran las versiones de las principales herramientas utilizadas:

Herramienta

Versión del cuaderno

Python

3.13.18

NumPy

2.4.6

Pandas

2.2.3

Scikit-learn

1.6.1

Esta información permite identificar el entorno de ejecución y facilitar la reproducción de los experimentos.

A3. Registro de experimentos

Se prepara un registro en formato CSV para guardar cada experimento realizado por el equipo.

Archivo generado: registro.csv

El registro contiene 12 campos:

id

fecha

responsable

modelo

hiperparametros

datos_hash

semilla

metrica

valor_cv

desv_cv

tiempo_s

notas

Se registran los modelos probados, sus hiperparámetros, la semilla utilizada, la huella de los datos, las métricas obtenidas y el tiempo de ejecución.

La huella de los datos permite identificar el conjunto de características utilizado en los experimentos.

A4. Preparación y comparación de modelos

El proyecto AgroVisión IA utiliza imágenes de hojas de tomate del conjunto de datos PlantVillage.

El conjunto de datos contiene:

18.160 imágenes.

10 clases.

1.280 características visuales por imagen, extraídas mediante MobileNetV2.

Se comparan los siguientes modelos:

Línea base: DummyClassifier.

Regresión Logística.

Random Forest.

SVM.

MLPClassifier.

La evaluación utiliza:

Validación cruzada estratificada por grupos de 5 particiones (StratifiedGroupKFold).

Métrica principal: F1 macro.

Media y desviación estándar de los resultados.

Tiempo de ejecución.

Separación de las imágenes por leaf_id para evitar que imágenes de una misma hoja aparezcan a la vez en entrenamiento y validación.

El conjunto de test se mantiene separado y no se utiliza para seleccionar el modelo candidato.

3. Resultados de los experimentos de AgroVisión IA

Los resultados obtenidos en la validación cruzada agrupada de cinco particiones son:

Modelo

F1 macro medio

Desviación estándar

Tiempo total

Regresión Logística

0,9257

0,0061

31,87 s

Random Forest

0,7441

0,0068

271,48 s

SVM

0,9064

0,0066

496,90 s

MLPClassifier

0,9243

0,0055

104,48 s

Candidato provisional del proyecto: Regresión Logística.

Se selecciona como candidato porque obtiene el mayor F1 macro medio en la validación cruzada agrupada y presenta un tiempo de ejecución inferior al de los demás modelos comparados.

MLPClassifier obtiene un resultado muy próximo, por lo que la diferencia entre ambos debe interpretarse con prudencia.

En la evaluación individual sobre validación, la Regresión Logística obtuvo un F1 macro de 0,9334.

Después de seleccionar el candidato, se realizó una evaluación del conjunto de test, obteniendo:

Accuracy: 0,9428.

Precision macro: 0,9252.

Recall macro: 0,9303.

F1 macro: 0,9270.

Esta evaluación se realizó una vez y el conjunto de test se mantuvo fuera de la selección de modelos.

Nota sobre la línea base: el DummyClassifier obtuvo un F1 macro de 0,0442 en una partición anterior. Esta partición no coincide exactamente con la utilizada por los modelos basados en MobileNetV2, por lo que se considera una referencia y no una comparación perfectamente equivalente.

4. Aplicación al proyecto AgroVisión IA

Los conocimientos de esta sesión se han aplicado al proyecto mediante:

Fijación de una semilla común para los experimentos: 42.

Registro de cada modelo probado.

Identificación de los hiperparámetros utilizados.

Conservación de la huella de los datos.

Comparación de modelos mediante la misma métrica principal: F1 macro.

Uso de validación cruzada agrupada para comprobar la estabilidad de los resultados.

Separación del conjunto de test para la evaluación final.

Selección justificada de un modelo candidato.

La Regresión Logística queda seleccionada como modelo candidato del proyecto, teniendo en cuenta su rendimiento, estabilidad y coste computacional.
### 5. Organización de archivos

Estructura propuesta para el repositorio:

```text
AgroVision-IA/
│
├── sprint-15/
│   ├── README.md
│   ├── 03_modelos.ipynb
│   ├── metadatos.json
│   └── experimentos/
│       └── registro.csv
│
├── datos/
│
└── documentacion/

El registro CSV y el archivo de metadatos deberán conservarse junto con los experimentos para poder consultar el historial de pruebas y conocer las condiciones de ejecución.

6. Parte de responsabilidades

El trabajo se realiza de forma colaborativa entre las integrantes de Las Guerreras: Montse, Cande, Marisol y Elena.

Cada integrante documenta los experimentos realizados indicando:

Modelo utilizado.

Hiperparámetros.

Semilla.

Métricas obtenidas.

Tiempo de ejecución.

Huella de los datos.

Observaciones y conclusiones.

De esta forma, todas las pruebas quedan registradas y pueden consultarse para comparar los resultados del equipo.

7. Checklist de la sesión

Comprender la importancia de fijar semillas.

Practicar la creación de la función fijar_semillas().

Identificar las versiones del entorno.

Practicar la creación de un registro CSV.

Comprender el funcionamiento de la validación cruzada.

Comparar modelos mediante F1 macro.

Registrar los hiperparámetros y tiempos de ejecución.

Aplicar validación cruzada agrupada mediante StratifiedGroupKFold.

Mantener separado el conjunto de test.

Seleccionar y justificar un modelo candidato.

8. Conclusión

En este Sprint hemos aprendido que no basta con entrenar varios modelos y elegir el que obtenga una métrica más alta. Es necesario registrar cada experimento, controlar las condiciones de ejecución y comprobar que los resultados pueden reproducirse.

En AgroVisión IA hemos aplicado estos conocimientos a la clasificación de enfermedades en hojas de tomate, comparando diferentes modelos mediante validación cruzada agrupada.

Los resultados muestran que la Regresión Logística es el candidato más adecuado entre los modelos evaluados, al conseguir el mayor F1 macro medio y requerir menos tiempo de ejecución que las alternativas comparadas.

El seguimiento de experimentos y la conservación de los metadatos permiten mantener la trazabilidad del trabajo realizado por Las Guerreras y facilitan futuras comprobaciones y mejoras del proyecto.
