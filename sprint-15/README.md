LÉAME · Sprint 15
Seguimiento de experimentos y reproducibilidad
Equipo: Las Guerreras
Proyecto: AgroVisión IA
Sprint: 15
1. Objetivo
Preparar un sistema de seguimiento de experimentos que permita registrar, comparar y reproducir los resultados de los modelos de Machine Learning utilizados en AgroVisión IA.

El proyecto clasifica enfermedades en imágenes de hojas de tomate mediante características visuales extraídas previamente con MobileNetV2.
2. Entorno de ejecución registrado
Las versiones siguientes se han tomado de la salida guardada en la primera celda de configuración del cuaderno 03_modelos_sin_comprobaciones_repetidas.ipynb:
Herramienta	Versión registrada
Python	3.13.16
NumPy	2.4.6
Pandas	2.2.3
Scikit-learn	1.6.1
PyTorch	2.14.1+cu130
Torchvision	0.29.1+cu130
Dispositivo	CUDA


La versión correcta para documentar esta ejecución es Python 3.13.16. La mención anterior a Python 3.13.18 no coincide con la salida real guardada en el cuaderno y se ha corregido aquí. Las versiones pueden cambiar en otra sesión de Colab; si se vuelve a ejecutar el proyecto en otro entorno, deben actualizarse a partir de la salida de la celda de configuración.
3. Configuración y datos
- Semilla utilizada: 42.
- Dataset: PlantVillage.
- Total: 18.160 imágenes y 10 clases.
- Representación: 1.280 características por imagen, extraídas mediante MobileNetV2.
- TRAIN: 11.612 imágenes.
- VALIDACIÓN: 2.914 imágenes.
- TEST: 3.634 imágenes.
La comparación mediante validación cruzada se realiza uniendo TRAIN y VALIDACIÓN (14.526 imágenes) con StratifiedGroupKFold de cinco particiones. TEST queda fuera de esta comparación y se reserva para una única evaluación final.
4. Resultados de validación cruzada agrupada
Los siguientes tiempos son los que aparecen en las salidas guardadas de la celda de validación cruzada del cuaderno. Son tiempos totales para los cinco folds, no tiempos de un único ajuste:
Modelo	F1 macro medio	Desviación estándar	Tiempo total (5 folds)
Regresión Logística	0,9257	0,0061	32,87 s
MLPClassifier	0,9244	0,0056	73,71 s
SVM	0,9064	0,0066	369,45 s
Random Forest	0,7441	0,0068	232,19 s


La Regresión Logística obtuvo el mayor F1 macro medio y el menor tiempo total. MLPClassifier quedó muy cerca en F1 macro, con una diferencia de 0,0013. La elección de Regresión Logística considera también su menor coste computacional y su estructura más sencilla; la diferencia de rendimiento no se presenta como una superioridad concluyente.

La salida del cuaderno confirma cero grupos compartidos entre entrenamiento y validación en cada uno de los cinco folds. Se mantiene la limitación de que una parte de las imágenes carece de correspondencia directa en leaf-map y utiliza identificadores alternativos fallback_; esta circunstancia debe tenerse en cuenta al interpretar la garantía de separación por hoja física.
5. Evaluación final en TEST
Después de seleccionar el candidato, se ajustó Regresión Logística con TRAIN + VALIDACIÓN y se evaluó una sola vez con TEST:
Métrica	Resultado
Accuracy	0,9428
Precision macro	0,9252
Recall macro	0,9303
F1 macro	0,9270
Tiempo de ajuste final	5,61 s


El tiempo de 5,61 segundos corresponde al ajuste final con TRAIN + VALIDACIÓN. No es el tiempo de la validación cruzada ni el tiempo de predicción.
6. Archivos y entregables
En sprint-15/ deben conservarse, con estos nombres:
- 03_modelos.ipynb — cuaderno de experimentos ejecutado.
- registro.csv — historial de experimentos.
- justificacion_candidato.md — comparación y justificación del modelo.
- modelo_candidato.joblib — modelo serializado final.
- metadatos.json — configuración, versiones y métricas.
- explicacion_modelo.png — explicación visual mediante sensibilidad por oclusión.
- importancia_caracteristicas.csv — tabla complementaria de importancia por permutación.
7. Explicabilidad
La importancia por permutación se conserva como análisis complementario de las 1.280 dimensiones extraídas por MobileNetV2. No debe confundirse con una explicación espacial sobre la fotografía.

explicacion_modelo.png corresponde al análisis de sensibilidad por oclusión sobre seis imágenes de VALIDACIÓN: tres aciertos y tres errores. La figura muestra cómo cambia la confianza de la clase predicha al ocultar regiones de la imagen. No es una segmentación de lesiones ni demuestra causalidad.
8. Conclusión
En este Sprint se compararon los modelos mediante validación cruzada agrupada, manteniendo TEST reservado para la evaluación final. La Regresión Logística obtuvo el mayor F1 macro medio (0,9257) y el menor tiempo total de validación cruzada (32,87 segundos). Tras seleccionarla, alcanzó un F1 macro de 0,9270 en TEST, evaluado una sola vez.

La documentación de las versiones y los tiempos se ha alineado con las salidas guardadas del cuaderno de referencia. Para reproducir los resultados, debe utilizarse el mismo conjunto de datos, la misma semilla y las mismas particiones; cualquier nueva ejecución debe registrar las versiones y tiempos que realmente produzca.
