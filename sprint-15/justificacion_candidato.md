# Justificación del modelo candidato – AgroVisión IA

**Proyecto:** AgroVisión IA  
**Equipo:** Las Guerreras  
**Modelo candidato seleccionado:** Regresión Logística

## 1. Objetivo de la selección

El objetivo de esta fase es seleccionar el modelo de clasificación más adecuado para identificar las distintas clases de hojas de tomate a partir de las características extraídas previamente mediante MobileNetV2.

La selección se ha realizado comparando el rendimiento de varios algoritmos, su estabilidad entre particiones y el tiempo necesario para ejecutarlos. Para que la comparación sea justa, todos los modelos se han evaluado utilizando las mismas particiones y métricas.

## 2. Datos y procedimiento de evaluación

Para la validación cruzada se han unido los conjuntos TRAIN y VALIDACIÓN, manteniendo el conjunto TEST completamente separado.

- Imágenes utilizadas en la validación cruzada: **14.526**.
- Características por imagen: **1.280**.
- Grupos identificados mediante `leaf_id`: **7.673**.
- Número de particiones: **5 folds**.
- Estrategia: `StratifiedGroupKFold`, con mezcla (`shuffle=True`) y semilla fija (`random_state=42`).

La validación cruzada se ha realizado por grupos para evitar que imágenes pertenecientes a una misma hoja aparezcan simultáneamente en el entrenamiento y en la validación de un fold. Se ha comprobado que no existen identificadores `leaf_id` compartidos entre ambos subconjuntos en ninguno de los cinco folds.

El conjunto TEST no ha intervenido en esta comparación ni en la elección del modelo candidato.

## 3. Modelos comparados

Se han evaluado un modelo de referencia (*Baseline*) y cuatro algoritmos de clasificación:

- **Baseline:** `DummyClassifier` con estrategia `most_frequent`, que predice siempre la clase más frecuente.
- **Regresión Logística:** con `StandardScaler` y `LogisticRegression`, configurada con `C=1.0`, `max_iter=2000` y `solver="lbfgs"`.
- **Random Forest:** con 200 estimadores y `min_samples_leaf=5`.
- **SVM:** con kernel RBF, `C=1.0` y escalado previo de las características.
- **MLPClassifier:** red neuronal con dos capas ocultas de 256 y 128 neuronas, activación ReLU y parada temprana.

Gradient Boosting no se incluyó en la validación cruzada de cinco folds, ya que el cuaderno lo mantiene como experimento opcional debido al elevado tiempo de ejecución que puede requerir.

## 4. Métrica principal

La métrica principal utilizada para seleccionar el modelo ha sido el **F1 macro**. Esta métrica calcula el F1 de cada clase y después obtiene la media sin ponderar por el número de ejemplos de cada clase.

Por tanto, permite valorar el rendimiento del clasificador en todas las clases, sin que las clases con más imágenes tengan un peso dominante en el resultado global.

También se han registrado Accuracy, precisión macro, recall macro, desviación estándar del F1 macro y tiempo total de ejecución.

## 5. Resultados de la validación cruzada

Los resultados medios obtenidos en las cinco particiones son los siguientes:

| Modelo | F1 macro medio | Desviación estándar | Tiempo total |
|---|---:|---:|---:|
| Baseline (clase mayoritaria) | 0,0453 | 0,0002 | 0,16 s |
| **Regresión Logística** | **0,9257** | 0,0061 | **30,73 s** |
| MLPClassifier | 0,9243 | 0,0055 | 106,18 s |
| SVM | 0,9064 | 0,0066 | 385,03 s |
| Random Forest | 0,7441 | 0,0068 | 316,42 s |

El Baseline obtiene un F1 macro de 0,0453 y sirve como referencia mínima. Los modelos entrenados consiguen resultados muy superiores, lo que indica que aprenden patrones útiles para distinguir las clases.

La Regresión Logística alcanza el mejor F1 macro medio, con **0,9257 (92,57 %)**. MLPClassifier queda muy cerca, con 0,9243 (92,43 %), pero necesita más de tres veces el tiempo total de ejecución.

SVM obtiene un F1 macro de 0,9064 y presenta el mayor tiempo de ejecución de los modelos comparados. Random Forest alcanza 0,7441, por debajo de las otras tres alternativas entrenadas.

Las desviaciones estándar son reducidas en los cuatro modelos, por lo que los resultados muestran poca variación entre los cinco folds. MLPClassifier presenta una desviación ligeramente menor (0,0055) que Regresión Logística (0,0061), aunque la diferencia es pequeña.

## 6. Justificación de la elección

Se selecciona **Regresión Logística como modelo candidato** por los siguientes motivos:

1. **Mejor rendimiento medio:** obtiene el F1 macro más alto de la comparación, con 0,9257.
2. **Resultado competitivo y estable:** su desviación estándar es de 0,0061, lo que refleja una variación reducida entre las cinco particiones.
3. **Eficiencia computacional:** completa la validación cruzada en 30,73 segundos, frente a los 106,18 segundos de MLPClassifier, los 385,03 segundos de SVM y los 316,42 segundos de Random Forest.
4. **Ventaja frente al Baseline:** mejora ampliamente el resultado del modelo de referencia, cuyo F1 macro es 0,0453.

Aunque MLPClassifier consigue un resultado muy próximo y una desviación estándar ligeramente inferior, la Regresión Logística ofrece el mejor equilibrio entre rendimiento y coste computacional. Además, obtiene el mejor F1 macro medio de los modelos evaluados.

Por estos motivos, la Regresión Logística se considera la opción más adecuada para continuar con el proyecto y se establece como **modelo candidato antes de realizar la evaluación final sobre TEST**.

## 7. Entrenamiento definitivo y evaluación independiente

Una vez seleccionado el modelo candidato, se ha entrenado de nuevo utilizando conjuntamente TRAIN y VALIDACIÓN, con un total de **14.526 imágenes y 1.280 características por imagen**.

A continuación, se ha realizado una única evaluación sobre el conjunto TEST, formado por **3.634 imágenes**, que había permanecido separado durante el proceso de selección.

Los resultados finales obtenidos son:

| Métrica | Resultado en TEST |
|---|---:|
| Accuracy | 0,9428 (94,28 %) |
| Precisión macro | 0,9252 (92,52 %) |
| Recall macro | 0,9303 (93,03 %) |
| F1 macro | 0,9270 (92,70 %) |
| Tiempo de entrenamiento final | 6,94 s |

El F1 macro obtenido en TEST (0,9270) es próximo al resultado medio de la validación cruzada (0,9257). Esta proximidad respalda que el rendimiento observado durante la selección se mantiene en un conjunto independiente.

La evaluación de TEST se utiliza como comprobación final del modelo ya seleccionado, no como criterio para elegir entre los algoritmos.

## 8. Conclusión

La **Regresión Logística** ha sido seleccionada como modelo candidato de AgroVisión IA porque ha conseguido el mejor F1 macro medio en la validación cruzada estratificada por grupos, con un resultado de 0,9257, y ha requerido el menor tiempo de ejecución entre los modelos entrenados.

La separación de los grupos mediante `leaf_id` reduce el riesgo de fuga de información entre entrenamiento y validación. Asimismo, mantener TEST fuera de la selección permite realizar una evaluación final independiente.

Tras entrenar el modelo con TRAIN y VALIDACIÓN, la evaluación sobre TEST ha alcanzado un F1 macro de **0,9270 (92,70 %)** y una Accuracy de **94,28 %**. En conjunto, los resultados respaldan la elección de Regresión Logística como modelo final del proyecto.

---

**Nota:** Los resultados y configuraciones recogidos en este documento proceden del cuaderno de trabajo de AgroVisión IA. No se han añadido resultados de Gradient Boosting a la comparativa de validación cruzada, ya que esa ejecución aparece desactivada en el cuaderno.
