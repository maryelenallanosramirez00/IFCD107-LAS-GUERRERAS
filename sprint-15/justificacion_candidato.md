# Justificación del candidato · AgroVisión IA · Las Guerreras

**Responsables:** Las Guerreras (Montse, Cande, Marisol y Elena) · **Fecha:** 03/12/2026 · **Partición:** entrenamiento 11.612 imágenes, validación 2.914 imágenes y test independiente 3.634 imágenes; separación por `leaf_id` · **Métrica:** F1 macro (mayor es mejor) · **Datos:** PlantVillage, 18.160 imágenes de hojas de tomate, 10 clases · **Representación:** 1.280 características extraídas con MobileNetV2 · **Semilla:** 42

## 1. Tabla comparativa (validación y validación cruzada agrupada, sin usar el test)

Los modelos se entrenaron y compararon sobre la misma partición de entrenamiento y validación de MobileNetV2. Después se unieron entrenamiento y validación (14.526 imágenes) para realizar una validación cruzada estratificada por grupos (`StratifiedGroupKFold`) de 5 folds. El conjunto de test permaneció separado durante la selección.

| **Modelo** | **F1 macro medio ± desv. (5 folds)** | **F1 macro en validación** | **Tiempo** | **Explicabilidad** | **Comentario** |
|---|---:|---:|---:|---|---|
| Baseline: DummyClassifier (clase mayoritaria) | — | 0,0442 | — | Alta: regla fija | Referencia mínima; no aprende patrones visuales |
| Regresión Logística | **0,9257 ± 0,0061** | **0,9334** | 10,35 s en validación; 31,87 s en CV | Alta para el clasificador; limitada para las características profundas | **Candidato**: mayor F1 medio y menor tiempo total de CV |
| Random Forest | 0,7441 ± 0,0068 | 0,7537 | 55,07 s en validación; 271,48 s en CV | Media | Resultado claramente inferior |
| SVM (RBF) | 0,9064 ± 0,0066 | 0,9150 | 67,35 s en validación; 496,90 s en CV | Baja-media | Buen resultado, pero menor F1 y mayor tiempo |
| MLPClassifier | 0,9243 ± 0,0055 | 0,9287 | 24,12 s en validación; 104,48 s en CV | Baja | Muy próximo al candidato, pero más lento |

**Importante sobre el baseline:** el `DummyClassifier` procede del cuaderno `02_baseline`, con una partición de 11.513 imágenes de entrenamiento y 3.013 de validación. Los modelos MobileNetV2 utilizan 11.612 y 2.914, respectivamente. Por eso se incluye como referencia, pero no como comparación perfectamente equivalente. No se realizó validación cruzada agrupada del baseline en el cuaderno definitivo.

**Sobre la desviación:** el cuaderno definitivo registra para Regresión Logística un F1 macro medio de 0,9257 y desviación estándar de 0,0061. Los valores de desviación se han tomado de la tabla de resultados guardada en la salida del cuaderno: Random Forest 0,0068; SVM 0,0066; MLPClassifier 0,0055.

## 2. Por qué este modelo, y si la diferencia puede ser ruido

- **Elegimos Regresión Logística:** consigue el mayor F1 macro medio en la validación cruzada agrupada (0,9257), por delante de MLPClassifier (0,9243), y también obtiene el mejor F1 macro en la validación individual (0,9334).
- **La diferencia con MLPClassifier es pequeña:** 0,0014 puntos de F1 macro en el promedio de los cinco folds. Es una diferencia menor que la variabilidad observada entre folds de Regresión Logística (desviación 0,0061). Por tanto, no afirmamos que la superioridad sea estadísticamente significativa. La decisión también considera el coste: Regresión Logística tarda 31,87 s en los cinco folds frente a 104,48 s de MLPClassifier.
- **Frente a SVM y Random Forest la distancia es mayor:** Regresión Logística obtiene 0,9257, frente a 0,9064 y 0,7441, respectivamente. Además, SVM tarda 496,90 s y Random Forest 271,48 s en la validación cruzada.
- **Frente al baseline:** el F1 macro de 0,0442 muestra que predecir siempre la clase mayoritaria no resuelve la clasificación de las diez clases. Esta diferencia es orientativa porque las particiones del baseline y de MobileNetV2 no son idénticas.

## 3. Coste y beneficio

- **Beneficio técnico:** Regresión Logística alcanza 0,9334 de F1 macro en validación y 0,9257 ± 0,0061 en validación cruzada agrupada. La métrica macro da el mismo peso a cada clase, por lo que resulta adecuada para observar el comportamiento global sin dejar que la clase más numerosa domine la evaluación.
- **Coste computacional:** el entrenamiento individual registrado tarda 10,35 segundos. La validación cruzada completa de cinco folds tarda 31,87 segundos. Ambos tiempos son inferiores a los de Random Forest, SVM y MLPClassifier en las ejecuciones registradas.
- **Coste de interpretación:** el clasificador es más sencillo que una red neuronal o un bosque, pero recibe 1.280 características abstractas de MobileNetV2. Por eso sus coeficientes no se traducen directamente en conceptos visuales como manchas, color o bordes. La importancia por permutación del apartado 5 ayuda a explicar qué características numéricas afectan a la predicción.
- **Límite del beneficio:** estas métricas se han obtenido con imágenes del conjunto PlantVillage. No demuestran por sí solas el mismo rendimiento con fotografías tomadas en explotaciones agrícolas, con otras cámaras o en condiciones reales.

## 4. Resultado en test, mirado una sola vez después de elegir

El cuaderno definitivo selecciona Regresión Logística, la vuelve a entrenar con entrenamiento + validación (14.526 imágenes) y la evalúa una sola vez sobre el conjunto test independiente (3.634 imágenes).

| **Modelo** | **Accuracy** | **Precision macro** | **Recall macro** | **F1 macro** |
|---|---:|---:|---:|---:|
| Regresión Logística (test) | **0,9428** | **0,9252** | **0,9303** | **0,9270** |

El resultado de test (F1 macro 0,9270) queda próximo al obtenido durante la validación cruzada (0,9257). Es una comprobación favorable de que el rendimiento no cae de forma apreciable en el conjunto reservado. No se debe volver a utilizar test para ajustar parámetros ni elegir entre modelos.

## 5. Primera explicación (`explicacion_modelo.png`)

La explicación se ha realizado mediante **importancia por permutación** sobre el conjunto de validación. El procedimiento consiste en medir el F1 macro del modelo y, después, desordenar una característica cada vez. Si al desordenarla baja el F1 macro, esa característica aporta información útil a las predicciones. La gráfica muestra las diez características con mayor caída media del F1 macro, con tres repeticiones.

En AgroVisión IA las entradas no son variables con nombres interpretables, como temperatura o humedad. Son **1.280 valores numéricos extraídos por MobileNetV2** de cada imagen. Por eso la gráfica identifica índices de características visuales, no una enfermedad concreta, una mancha determinada ni una zona específica de la hoja.

La explicación indica qué componentes de la representación utiliza el clasificador, pero no demuestra causalidad. Además, varias características pueden contener información parecida y repartirse la importancia. La permutación se ha calculado en validación, no en test.

## 6. Hipótesis de por qué gana, contrastada (extra)

**Hipótesis:** MobileNetV2 transforma las imágenes en una representación de 1.280 características que recoge patrones visuales útiles. La Regresión Logística puede separar las clases a partir de esa representación sin necesitar un clasificador más complejo. Los resultados son compatibles con esta hipótesis: obtiene el mejor F1 macro medio de los cuatro modelos incluidos en la validación cruzada agrupada y lo hace con el menor tiempo total.

**Contraste disponible:** en la validación individual, Regresión Logística obtiene un F1 macro de 0,9334, MLPClassifier 0,9287, SVM 0,9150 y Random Forest 0,7537. En el informe por clases, Regresión Logística obtiene un F1 de 0,83 para `Tomato___Early_blight`, mientras que Random Forest obtiene 0,24 para esa misma clase; el bosque muestra dificultades importantes en esa categoría. No obstante, no se ha realizado un experimento de ablación de características ni un análisis por grupos visuales que permita demostrar qué patrones concretos explican la ventaja.

**Conclusión:** la hipótesis queda respaldada por la comparación de métricas, pero no se puede atribuir la mejora a un rasgo biológico específico sin una explicación visual adicional, como mapas de activación sobre las imágenes originales.

## 7. Lo que no sabemos

- Cómo se comportará el modelo con fotografías reales tomadas en campos, invernaderos o dispositivos diferentes a los del conjunto PlantVillage.
- Si mantendrá el rendimiento con nuevas variedades, condiciones de iluminación, fondos o etapas de desarrollo de las hojas.
- Si la diferencia pequeña entre Regresión Logística y MLPClassifier se mantendría al repetir el experimento con otras semillas o nuevas muestras.
- Qué regiones concretas de la hoja son decisivas para cada predicción. La importancia por permutación analiza características numéricas, no localiza zonas de la imagen.
- El impacto de errores por clase en un uso agrícola real; habría que validar el sistema con especialistas y fotografías externas antes de utilizarlo como apoyo de diagnóstico.

## 8. Uso de la IA

- **Qué hace la IA del proyecto:** MobileNetV2 extrae las características visuales de las imágenes y Regresión Logística clasifica esas representaciones en diez categorías.
- **Qué se comprobó en el cuaderno:** se fijó la semilla 42; se verificó la alineación de las etiquetas con las particiones; se comprobó que no hay `leaf_id` compartidos entre entrenamiento, validación y test; y los cinco folds de la validación cruzada agrupada terminaron con cero hojas compartidas.
- **Prueba de fuga artificial:** se añadió deliberadamente una característica que contenía información de la clase correcta en aproximadamente el 90 % de los casos. El F1 macro pasó de 0,9334 a 0,9403 y el Accuracy de 0,9461 a 0,9526. El propio cuaderno marca este resultado como inválido para seleccionar el modelo. La prueba muestra que una variable que contiene información de la respuesta puede inflar las métricas; esa característica artificial no forma parte del modelo candidato.
- **Límite de la explicación:** la importancia por permutación mide cuánto depende la predicción de una característica, no si esa característica causa la enfermedad ni qué zona concreta de la hoja la representa.
- **Uso de asistentes generativos:** el equipo debe completar esta parte con los usos que realmente haya realizado (por ejemplo, apoyo para redactar, programar o revisar código). No se atribuye al equipo ningún uso que no haya confirmado.

---

## Revisión con la rúbrica

**Elaborado por:** Cande · **Revisado por:** Marisol · **Fecha de revisión:** 03/12/2026

| **Criterio** | **Nivel (1–4)** | **Prueba: una frase de lo que has comprobado** |
|---|---:|---|
| Corrección técnica | 4 | Marisol comprobó en el cuaderno la separación de entrenamiento, validación y test por `leaf_id`, la ausencia de hojas compartidas en los cinco folds, la comparación de modelos y que el test se reserva para la evaluación final. |
| Reproducibilidad | 3 | El cuaderno fija la semilla 42 y conserva las particiones y resultados; queda pendiente repetir la ejecución completa desde un entorno limpio para confirmar que se reproducen todas las métricas y tiempos. |
| Análisis y comunicación al cliente | 3 | La justificación compara los modelos, explica por qué se elige Regresión Logística y reconoce que la diferencia con MLPClassifier es pequeña; falta validar el resultado con fotografías reales de campo y traducir su utilidad a un impacto práctico para el agricultor. |
| IA responsable | 3 | Se documenta la prueba de fuga artificial, se descarta ese resultado y se explican los límites de la importancia por permutación; falta concretar en el documento qué tareas de programación o redacción se realizaron con asistentes generativos y cómo se revisaron. |

**Lo primero que mejoraríamos:** completar la declaración del uso de asistentes generativos y repetir la ejecución del cuaderno desde un entorno limpio; después, validar el modelo con fotografías reales de hojas tomadas en condiciones agrícolas distintas a PlantVillage.
