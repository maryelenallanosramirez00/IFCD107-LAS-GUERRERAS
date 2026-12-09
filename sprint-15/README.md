# LÉAME · Sprint 15
## Seguimiento de experimentos y reproducibilidad

**Equipo:** Las Guerreras  
**Proyecto:** AgroVisión IA  
**Sprint:** 15

---

## 1. Objetivo

Preparar un sistema de seguimiento de experimentos que permita registrar, comparar y reproducir los resultados de los modelos de Machine Learning utilizados en AgroVisión IA.

El proyecto clasifica enfermedades en imágenes de hojas de tomate mediante características visuales extraídas previamente con MobileNetV2.

## 2. Entorno de ejecución documentado

Para esta documentación se toma como referencia la ejecución del cuaderno cuya salida del informe final registra:

| Herramienta | Versión registrada |
|---|---|
| Python | 3.13.16 |
| NumPy | 2.4.6 |
| Pandas | 2.2.3 |
| Scikit-learn | 1.6.1 |
| PyTorch | 2.14.1+cu130 |
| Torchvision | 0.29.1+cu130 |
| Dispositivo | CUDA |

La versión correcta para documentar **esta ejecución** es Python 3.13.16. En el material de trabajo también existe otra ejecución con Python 3.13.18 y PyTorch/Torchvision para CPU. No deben mezclarse las versiones ni los tiempos de ambas ejecuciones.

Las versiones pueden cambiar en otra sesión de Colab. Si se vuelve a ejecutar el proyecto en otro entorno, deben actualizarse a partir de la salida del informe final de esa misma ejecución.

## 3. Configuración y datos

- **Semilla:** 42.
- **Dataset:** PlantVillage.
- **Total:** 18.160 imágenes y 10 clases.
- **Representación:** 1.280 características por imagen, extraídas mediante MobileNetV2.
- **TRAIN:** 11.612 imágenes.
- **VALIDACIÓN:** 2.914 imágenes.
- **TEST:** 3.634 imágenes.

La comparación mediante validación cruzada se realiza uniendo TRAIN y VALIDACIÓN (14.526 imágenes) con `StratifiedGroupKFold` de cinco particiones. El conjunto TEST queda fuera de esta comparación y se reserva para una única evaluación final.

## 4. Resultados de validación cruzada agrupada

Los siguientes resultados corresponden a la ejecución de Python 3.13.16 con PyTorch 2.14.1+cu130 y Torchvision 0.29.1+cu130. Los tiempos son el tiempo total de los cinco folds, no el de un único ajuste.

| Modelo | F1 macro medio | Desviación estándar | Tiempo total (5 folds) |
|---|---:|---:|---:|
| Regresión Logística | 0,9257 | 0,0061 | 27,55 s |
| MLPClassifier | 0,9244 | 0,0056 | 68,86 s |
| SVM | 0,9064 | 0,0066 | 353,84 s |
| Random Forest | 0,7441 | 0,0068 | 223,52 s |

La Regresión Logística obtuvo el mayor F1 macro medio y el menor tiempo total. MLPClassifier quedó muy cerca en F1 macro, con una diferencia aproximada de 0,0013. La elección de Regresión Logística considera también su menor coste computacional y su estructura más sencilla; la diferencia de rendimiento no debe presentarse como una superioridad concluyente.

La salida del cuaderno confirma **cero grupos compartidos** entre entrenamiento y validación en cada uno de los cinco folds. Se registran 7.673 grupos para las 14.526 imágenes utilizadas en la validación cruzada.

Se mantiene una limitación: una parte de las imágenes no dispone de correspondencia directa en `leaf-map` y utiliza identificadores alternativos con el prefijo `fallback_`. Por ello, la comprobación demuestra que no se repiten identificadores de grupo entre entrenamiento y validación, pero no garantiza por sí sola la separación perfecta de cada hoja física cuando se han utilizado identificadores alternativos.

## 5. Evaluación final en TEST

Después de seleccionar el candidato, se ajustó Regresión Logística con TRAIN + VALIDACIÓN y se evaluó una sola vez con TEST:

| Métrica | Resultado |
|---|---:|
| Accuracy | 0,9428 (94,28 %) |
| Precisión macro | 0,9252 (92,52 %) |
| Recall macro | 0,9303 (93,03 %) |
| F1 macro | 0,9270 (92,70 %) |
| Tiempo de ajuste final | 6,57 s |

El tiempo de 6,57 segundos corresponde al ajuste final con TRAIN + VALIDACIÓN, según la salida del cuaderno de esta ejecución. No es el tiempo de la validación cruzada ni el tiempo de predicción.

La evaluación de TEST se realiza después de seleccionar el modelo y no debe utilizarse para volver a comparar o ajustar los candidatos.

## 6. Archivos y entregables

En `sprint-15/` deben conservarse los siguientes archivos. Los nombres indicados a continuación corresponden a los nombres de salida que aparecen en el cuaderno; si el equipo decide utilizar nombres normalizados distintos, deben renombrarse los archivos y actualizarse también las referencias del código y de la documentación.

- `03_modelos.ipynb` — cuaderno de experimentos ejecutado.
- `registro.csv` — historial de experimentos.
- `justificacion_candidato.md` — comparación y justificación del modelo candidato.
- `agrovision_modelo_final.joblib` — modelo serializado final, según el nombre utilizado al guardarlo en el cuaderno.
- `metadatos.json` — configuración, versiones y métricas.
- `importancia_caracteristicas.csv` — tabla complementaria de importancia por permutación.
- `explicacion_modelo.png` — gráfico de las 20 características con mayor importancia por permutación.
- `explicacion_occlusion.png` — figura de sensibilidad por oclusión sobre seis imágenes.

Los archivos generados por el cuaderno se guardan en la carpeta `resultados/`. Si se trasladan directamente a `sprint-15/`, debe mantenerse una estructura coherente y actualizarse cualquier ruta que dependa de su ubicación.

## 7. Explicabilidad

El cuaderno incorpora dos análisis complementarios que no deben confundirse:

### 7.1. Importancia por permutación

`importancia_caracteristicas.csv` contiene la importancia por permutación de las 1.280 dimensiones extraídas por MobileNetV2. El análisis se calcula sobre una muestra de 500 ejemplos del conjunto de validación del primer fold, con cinco repeticiones.

`explicacion_modelo.png` representa las 20 características con mayor importancia por permutación. Este análisis permite observar qué dimensiones del vector de características afectan más al F1 macro cuando se permutan, pero **no es una explicación espacial sobre la fotografía** ni identifica directamente regiones o lesiones de la hoja.

### 7.2. Sensibilidad por oclusión

`explicacion_occlusion.png` corresponde al análisis de sensibilidad por oclusión sobre seis imágenes de VALIDACIÓN: tres aciertos y tres errores. La figura muestra cómo cambia la confianza de la clase predicha al ocultar regiones de la imagen.

No es una segmentación de lesiones ni demuestra causalidad. Es una visualización complementaria de sensibilidad del modelo ante la ocultación de zonas de la imagen.



