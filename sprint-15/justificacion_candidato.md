# Justificación del modelo candidato – AgroVisión IA

**Equipo:** Las Guerreras  
**Proyecto:** Clasificación de enfermedades en hojas de tomate  
**Sprint:** 15 – El mejor modelo, demostrado  
**Modelo candidato:** Regresión Logística  
**Fecha de evaluación final:** 03/12/2026

## 1. Objetivo

Seleccionar un modelo capaz de clasificar imágenes de hojas de tomate en diez clases, comparando su rendimiento, coste de ejecución y complejidad. La evaluación final se realiza con el conjunto TEST reservado.

## 2. Comparación mediante validación cruzada

Se unieron TRAIN y VALIDACIÓN para realizar una validación cruzada estratificada por grupos de cinco particiones. El conjunto TEST permaneció fuera de esta comparación.

| Modelo | Accuracy media | Precision macro | Recall macro | F1 macro | Desviación F1 | Tiempo total |
|---|---:|---:|---:|---:|---:|---:|
| Regresión Logística | 0,9418 | 0,9284 | 0,9240 | **0,9257** | 0,0061 | **31,87 s** |
| MLPClassifier | 0,9416 | 0,9278 | 0,9218 | 0,9243 | 0,0055 | 104,48 s |
| SVM | 0,9267 | 0,9202 | 0,8992 | 0,9064 | 0,0066 | 496,90 s |
| Random Forest | 0,8391 | 0,8594 | 0,7280 | 0,7441 | 0,0068 | 271,48 s |

La Regresión Logística obtuvo el F1 macro medio más alto (0,9257) y el menor tiempo de ejecución (31,87 segundos). MLPClassifier quedó muy cerca (0,9243), con una diferencia de 0,0014 en F1 macro, pero necesitó 104,48 segundos. SVM fue más lento y obtuvo menor F1 macro; Random Forest presentó el resultado más bajo.

## 3. Comprobación de grupos

Se generaron cinco folds con `StratifiedGroupKFold`. En la comprobación realizada, los cinco folds mostraron cero grupos compartidos entre sus subconjuntos de entrenamiento y validación.

**Limitación pendiente:** debe verificarse que los valores de `leaf_id` representan hojas físicas reales de forma consistente. La ausencia de solapamiento entre los identificadores disponibles no demuestra por sí sola que no haya imágenes de una misma hoja repartidas entre particiones si existen identificadores sustitutos o incompletos. También deben revisarse los casos señalados previamente como posibles fugas.

## 4. Evaluación final en TEST

Tras seleccionar el candidato, se entrenó con TRAIN + VALIDACIÓN (14.526 imágenes y 1.280 características por imagen) y se evaluó una sola vez con TEST (3.634 imágenes).

| Métrica | Resultado TEST |
|---|---:|
| Accuracy | **0,9428 (94,28 %)** |
| Precision macro | **0,9252 (92,52 %)** |
| Recall macro | **0,9303 (93,03 %)** |
| F1 macro | **0,9270 (92,70 %)** |
| Tiempo de entrenamiento | 10,72 segundos |

El F1 macro de TEST (0,9270) quedó 0,0013 por encima del F1 macro medio de validación cruzada (0,9257). La proximidad entre ambos resultados es favorable, aunque no sustituye la revisión de la calidad de los grupos y de posibles fugas.

## 5. Análisis por clase

La clase 1 presentó el resultado más bajo: F1-score de 0,80 y recall de 0,74 (215 imágenes). Es una clase que requiere atención porque una parte de sus ejemplos reales no fue identificada correctamente.

La clase 7 obtuvo F1-score de 0,99 (1.100 imágenes). La clase 8 obtuvo F1-score de 0,94, pero su soporte fue de solo 66 imágenes, por lo que conviene interpretar ese resultado con cautela.

## 6. Justificación de la elección

Se elige la **Regresión Logística** como modelo candidato porque combina el mayor F1 macro medio de la validación cruzada (0,9257), el menor tiempo de ejecución (31,87 segundos) y una arquitectura más sencilla que MLPClassifier. La diferencia de F1 macro frente a MLPClassifier es pequeña (0,14 puntos porcentuales), por lo que el menor coste de ejecución y la simplicidad inclinan la elección hacia Regresión Logística.

La evaluación independiente en TEST confirmó un F1 macro de 0,9270 y una accuracy de 0,9428. La elección queda documentada como resultado experimental, sujeta a completar la auditoría de `leaf_id` y los casos potenciales de fuga.

## 7. Análisis complementario mediante importancia por permutación

En el análisis exploratorio previo se calculó la importancia por permutación utilizando una muestra estratificada de 500 imágenes del subconjunto de validación del primer fold de la validación cruzada agrupada y cinco repeticiones. El modelo explicativo se entrenó con el subconjunto de entrenamiento de ese mismo fold. Este análisis no utiliza TEST ni modifica la evaluación final.

Las cinco dimensiones con mayor importancia media fueron:

| Dimensión MobileNetV2 | Disminución media del F1 macro |
|---:|---:|
| 141 | 0,006482 |
| 846 | 0,005938 |
| 44 | 0,005672 |
| 1265 | 0,005374 |
| 217 | 0,005077 |

Estas dimensiones son componentes numéricos de la representación extraída por MobileNetV2. La importancia por permutación estima cuánto afecta alterar cada dimensión al rendimiento del clasificador; no identifica directamente enfermedades ni rasgos visuales concretos de las hojas y no demuestra causalidad. Algunas dimensiones presentan una variabilidad apreciable entre repeticiones, por lo que los valores deben interpretarse como una explicación exploratoria.

**Archivo de datos complementario:** `importancia_caracteristicas.csv`. La figura `explicacion_modelo.png` se reserva ahora para el análisis de sensibilidad por oclusión descrito en la sección siguiente.

## 8. Explicación del modelo mediante sensibilidad por oclusión

Para complementar el análisis por permutación, se aplicó sensibilidad por oclusión a seis imágenes del conjunto de VALIDACIÓN: tres clasificadas correctamente y tres clasificadas incorrectamente. No se utilizaron imágenes del conjunto TEST.

Se comprobó previamente que MobileNetV2 reproduce las características almacenadas en el conjunto de datos: la diferencia máxima observada fue `2,2649765 × 10⁻⁶` y la similitud coseno fue `1,0`. Esta comprobación permitió utilizar el extractor de características con la misma transformación y representación de 1.280 características.

En cada fotografía se ocultaron regiones cuadradas de 64 × 64 píxeles, desplazadas con un paso de 32 píxeles y sustituidas por un valor RGB de `(127, 127, 127)`. Después de cada oclusión, la imagen se procesó con MobileNetV2 y el clasificador de Regresión Logística. Se midió el cambio en la confianza de la clase que el modelo había predicho para la imagen original.

### Casos analizados

| Caso | Clase real | Clase predicha | Resultado |
|---:|---|---|---|
| 1 | Virus del rizado amarillo | Virus del rizado amarillo | Acierto |
| 2 | Mancha foliar por Septoria | Mancha foliar por Septoria | Acierto |
| 3 | Mancha bacteriana | Mancha bacteriana | Acierto |
| 4 | Tizón temprano | Mancha objetivo | Error |
| 5 | Araña roja | Hoja sana | Error |
| 6 | Tizón temprano | Mancha bacteriana | Error |

### Observaciones e interpretación

En los tres casos correctamente clasificados, la predicción original coincidió con la clase real. En los tres casos incorrectos, el clasificador asignó una clase distinta de la real. Las confianzas de las predicciones originales fueron muy elevadas (entre 0,9999 y 1,0000 en los seis ejemplos), lo que muestra que una confianza alta no garantiza que la clasificación sea correcta.

Los mapas de oclusión muestran que ocultar distintas regiones puede reducir o aumentar la confianza en la clase predicha originalmente. Las zonas con cambios positivos indican una disminución de confianza al ocultarlas; los cambios negativos indican un aumento. La intensidad del cambio varía entre imágenes y regiones.

### Limitaciones

Este análisis es exploratorio y se limita a seis imágenes de VALIDACIÓN; no representa por sí solo el comportamiento de todo el conjunto de datos. La oclusión permite estudiar la sensibilidad de la predicción ante la ocultación de regiones, pero no demuestra causalidad ni identifica directamente lesiones, síntomas o rasgos biológicos concretos. Tampoco debe interpretarse como una prueba de que el modelo utiliza exclusivamente las zonas resaltadas.

La confianza de la predicción es la probabilidad asignada por el clasificador a su clase predicha, no una garantía de que esa predicción sea correcta. Por ello, los tres errores con confianza elevada son especialmente relevantes para comunicar las limitaciones del sistema.

**Archivo generado:** `explicacion_modelo.png`, con seis paneles: tres aciertos y tres errores, acompañados de sus mapas de sensibilidad por oclusión.

## 9. Revisión con la rúbrica

**Revisado por:** ____________________ · **Fecha:** ____/____/________

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---:|---|
| Corrección técnica | | |
| Reproducibilidad | | |
| Análisis y comunicación al cliente | | |
| IA responsable | | |

**Lo primero que mejoraríamos:** ______________________________________
