# Memoria técnica · AgroVisión IA

> **Extensión: 10-15 páginas** (portada, índice, referencias y anexos no cuentan). Formato PDF, tipografía legible (11 pt), figuras con pie y numeradas.
> Escribe **para el cliente y para un compañero técnico**: debe ser autocontenida. El presupuesto de páginas es orientativo (criterio H de la rúbrica: clara, con figuras y referencias; «Excelente» = autocontenida, concisa y con conclusiones accionables).

**Equipo:** Las Guerreras (Montse, Cande, Marisol y Elena) · **Brief:** clasificación de enfermedades del tomate mediante imágenes; **Fecha:** 10/12/2026 · **Enlace al repositorio:** https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS

---

## 0. Resumen ejecutivo (½–1 página) · *R1, R10*

Problema, enfoque, resultado principal con cifras, recomendación al cliente y un límite clave. **Se escribe al final.**

- Problema y decisión del cliente: AgroVisión IA aborda la clasificación de enfermedades del tomate a partir de fotografías de hojas. El sistema pretende apoyar la identificación de la clase probable a partir de una imagen. 
- Qué hicimos (2 líneas): Se utilizó MobileNetV2 como extractor de características de imagen (1.280 características por imagen) y una Regresión Logística como clasificador final. Se compararon distintos clasificadores y se evaluó el candidato con VALIDACIÓN y una única evaluación final sobre TEST.
- Resultado (métrica de negocio y técnica frente al baseline): En TEST, el modelo candidato obtuvo accuracy del 94,28 %, precisión macro del 92,52 %, recall macro del 93,03 % y F1 macro del 92,70 %, sobre 3.634 imágenes. No se dispone de una métrica de negocio cuantificada ni de un baseline de negocio validado; por tanto, no se afirma una reducción de costes, tiempo o pérdidas.
- Recomendación y límites: Se recomienda presentar el modelo como herramienta de apoyo y no como diagnóstico autónomo. Su rendimiento procede de un conjunto de imágenes de referencia; no está acreditada todavía su generalización a fotografías reales tomadas en explotaciones, con diferentes dispositivos, iluminación, fondos o condiciones de cultivo. Ante una predicción dudosa debe intervenir una persona experta.

## 1. Problema y valor de negocio (1 página) · *R1 · criterio A*

- Contexto del cliente y pregunta de negocio. El proyecto trabaja con imágenes de hojas de tomate para reconocer diez clases asociadas a enfermedades o estados de la planta. La pregunta técnica es: ¿puede un clasificador asignar correctamente una imagen de hoja a una de las diez clases del conjunto de datos? No se ha recuperado un brief formal con el nombre del cliente, explotación o proceso productivo concreto.
- **Decisión** que apoya el resultado y quién la toma. El resultado podría ayudar a priorizar la revisión de una hoja sospechosa y orientar una comprobación posterior. La decisión agronómica final —diagnóstico, tratamiento o intervención— debe corresponder a una persona cualificada. 
- **Métrica de negocio** y **métrica técnica**, umbral de éxito y justificación. La métrica técnica principal es F1 macro, complementada con accuracy, precisión macro y recall macro. El umbral técnico de referencia trabajado fue F1 macro ≥ 0,80. El objetivo de negocio planteado por el equipo fue reducir un 30 % el tiempo de detección frente a la inspección visual manual; no se ha medido en un piloto con usuarios y no se presenta como resultado alcanzado.
- Valor esperado cuantificado (con supuestos explícitos). No hay datos de uso real, tiempos de diagnóstico antes/después, costes de tratamiento ni tasa de pérdidas que permitan calcular un retorno económico. El valor demostrado en esta fase es técnico: clasificación correcta en el conjunto TEST en el 94,28 % de las imágenes evaluadas. Cualquier estimación económica requiere un piloto y datos operativos reales.

## 2. Datos y análisis exploratorio (2 páginas) · *R2 · criterio B*

- Fuentes, **licencias**, tamaño, periodo y linaje (tabla resumida; el plan de datos completo, en anexo).

  | Elemento | Información documentada |
  |---|---|
  | Fuente | PlantVillage, subconjunto de imágenes de hojas de tomate utilizado en AgroVisión IA. |
  | Licencia indicada en el proyecto | CC BY-SA 3.0. Debe conservarse la atribución y respetarse las condiciones de compartir bajo la misma licencia cuando correspondan. |
  | Tamaño | 18.160 imágenes de tomate; 10 clases. |
  | Inventario | CSV auditado con 18.160 registros y 11 columnas. |
  | Partición de referencia auditada | 14.526 imágenes para desarrollo/entrenamiento y 3.634 para TEST. |
  | Preparación para el clasificador | Representación de 1.280 características por imagen mediante MobileNetV2. |
  | Periodo de captura | No consta un periodo temporal de captura fiable en la información recuperada. |
  | Linaje | Descarga, comprobación MD5 y extracción registradas como verificadas en el trabajo del proyecto. |

  En la fase de modelado también se registraron matrices de características con 11.612 observaciones de TRAIN, 2.914 de VALIDACIÓN y 3.634 de TEST. Estas cifras corresponden a la organización usada en esa fase y no deben confundirse con el reparto de referencia 14.526/3.634 del inventario.

**Distribución por clase confirmada en el cuaderno de evaluación (TRAIN/VALIDACIÓN):**

| Clase | TRAIN | VALIDACIÓN | Total inventario en estos conjuntos |
|---|---:|---:|---:|
| Bacterial spot | 1.347 | 344 | 1.691 |
| Early blight | 621 | 164 | 785 |
| Late blight | 1.236 | 301 | 1.537 |
| Leaf Mold | 620 | 160 | 780 |
| Septoria leaf spot | 1.145 | 289 | 1.434 |
| Spider mites | 1.084 | 272 | 1.356 |
| Target Spot | 892 | 224 | 1.116 |
| Yellow Leaf Curl Virus | 3.409 | 848 | 4.257 |
| Tomato mosaic virus | 246 | 61 | 307 |
| Healthy | 1.012 | 251 | 1.263 | 

- Calidad del dato: defectos detectados, causas y tratamiento. Se documentó la auditoría del CSV (18.160 registros y 11 columnas), así como la verificación de descarga mediante MD5 y extracción. No se dispone aquí de un inventario completo y verificable de imágenes corruptas, duplicados, etiquetas erróneas, valores ausentes o correcciones manuales; por ello no se afirma que esos defectos se hayan detectado o corregido. La separación de TEST se mantuvo para evitar utilizarlo durante el entrenamiento o la selección del modelo.
- **Sesgos de muestreo** y limitaciones. El conjunto procede de PlantVillage y no consta que represente todas las condiciones de una explotación real. No se ha acreditado la distribución de imágenes por región, variedad, temporada, dispositivo, iluminación, edad de la planta o sistema de cultivo. Las diez clases son categorías de diagnóstico/etiqueta, no subgrupos demográficos. No deben presentarse comparaciones entre clases como si fueran un análisis de equidad entre grupos de personas.

La auditoría de metadatos realizada en el cuaderno de evaluación confirma 18.160 registros y 11 columnas: `image_path`, `tipo_imagen`, `clase`, `crop`, `disease`, `particion`, `image_identifier`, `existe_en_leaf_map`, `leaf_id`, `posible_fuga` y `particion_auditada`. Todas las imágenes auditadas son de tipo `color` y del cultivo `Tomato`, con diez clases. No hay variables de procedencia geográfica, dispositivo o condiciones de iluminación/captura, por lo que no se puede evaluar el rendimiento por esos subgrupos.

En la auditoría aparecen 11.411 registros con correspondencia en `leaf-map` y 6.749 sin correspondencia directa. Para estos últimos se generaron 6.735 identificadores `fallback_`; 6.721 aparecen una vez y 14 identificadores agrupan dos imágenes. La marca `posible_fuga` señala 10 registros, todos en TRAIN, y ninguno en TEST. Además, no se encontraron `image_identifier` compartidos entre registros con y sin correspondencia en `leaf-map`. Estos resultados mejoran la trazabilidad disponible, pero los identificadores alternativos `fallback_` limitan la certeza de que todos los grupos representen hojas físicas únicas. Por tanto, no se debe afirmar que la ausencia de fuga a nivel de hoja esté demostrada de forma absoluta.
- Figuras EDA que cambian el enfoque (con título-conclusión). El cuaderno de evaluación genera una gráfica de distribución de las diez clases en TRAIN y VALIDACIÓN. Su conclusión respaldada es el desequilibrio entre clases: Tomato Yellow Leaf Curl Virus es la más representada y Tomato mosaic virus la menos representada. La gráfica debe conservar sus ejes y valores originales.

## 3. Metodología (1 página) · *R3*

- Partición de los datos (justificación **anti-fuga**; temporal si hay series). Se trabajó con una partición separada de TEST de 3.634 imágenes. Para la fase de modelado se registraron 11.612 observaciones de TRAIN y 2.914 de VALIDACIÓN, además de las 3.634 de TEST. La selección y comparación de modelos se debe realizar con TRAIN/VALIDACIÓN; TEST se reserva para una sola evaluación final. En la revisión del proyecto se indicó que no había identificadores compartidos entre los conjuntos. No es un problema de series temporales, por lo que no procede una partición temporal. Debe comprobarse que las transformaciones y el ajuste del clasificador se aprendieron exclusivamente con TRAIN.
- Baseline, métricas, validación cruzada y semillas. Se compararon clasificadores sobre las características extraídas por MobileNetV2. La validación cruzada estratificada de cinco particiones se utilizó para comparar modelos mediante F1 macro, variabilidad y tiempo de ejecución. La semilla registrada para Python, NumPy y PyTorch es 42; también se configuró la reproducibilidad de CUDA. Métricas finales: accuracy, precisión macro, recall macro y F1 macro. El baseline de clase mayoritaria obtuvo F1 macro medio 0,0453 ± 0,0002 y tiempo 0,17 s en la misma comparación de cinco folds.
- Cómo se registraron los experimentos (enlace a `experimentos/registro.csv`). El proyecto dispone del fichero `experimentos/registro.csv`, que se actualizó durante los experimentos. Debe enlazarse desde el repositorio y comprobarse que la versión entregada contiene los resultados finales y los parámetros correspondientes. Repositorio: https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS

## 4. Modelado y experimentos (2-3 páginas) · *R3, R4 · criterio C*

- Baseline y ≥ 3 modelos (**al menos uno neuronal**, o LLM/RAG en el brief 3): qué son, por qué se eligieron e hiperparámetros probados. La solución de visión utiliza MobileNetV2 como extractor de características; no se debe confundir este extractor con el clasificador final. Sobre el vector de 1.280 características se compararon:
  - **Regresión Logística:** clasificador lineal elegido como candidato final por su rendimiento competitivo y menor coste de entrenamiento/inferencia frente a alternativas más costosas.
  - **Random Forest:** conjunto de árboles de decisión, incluido para comparar un método no lineal basado en árboles.
  - **SVM:** clasificador de margen, incluido como alternativa para separar las clases en el espacio de características.
  - **MLPClassifier:** red neuronal multicapa, incluida para cumplir la comparación con un modelo neuronal y evaluar relaciones no lineales.
  - **Gradient Boosting:** se realizó un experimento adicional con `GradientBoostingClassifier`, `n_estimators=100`, `learning_rate=0.1`, `max_depth=3` y `random_state=42`. El entrenamiento registrado fue de 4.407,5079 segundos (aproximadamente 73,45 minutos). Obtuvo accuracy 0,8977, precisión macro 0,8761, recall macro 0,8491 y F1 macro 0,8582. Este resultado fue inferior al candidato final y el coste de entrenamiento fue elevado.

  En la última comparación documentada de validación cruzada agrupada de cinco particiones, Regresión Logística obtuvo F1 macro medio 0,9257 ± 0,0061 y MLPClassifier 0,9244 ± 0,0055. Regresión Logística quedó seleccionada por la diferencia pequeña de rendimiento y el menor tiempo registrado (27,55 s frente a 68,86 s).

- **Tabla comparativa** con media ± desviación y tiempo.

  | Modelo | F1 macro medio CV | Desv. estándar | Tiempo | Decisión |
|---|---:|---:|---:|---|
| Baseline (clase mayoritaria) | 0,0453 | 0,0002 | 0,17 s | Referencia mínima. |
| Regresión Logística | **0,9257** | 0,0061 | **27,55 s** | Candidato seleccionado. |
| MLPClassifier | 0,9244 | 0,0055 | 68,86 s | Rendimiento muy próximo; mayor tiempo. |
| SVM | 0,9064 | 0,0066 | 353,84 s | Comparado; inferior a los dos anteriores. |
| Random Forest | 0,7441 | 0,0068 | 223,52 s | Comparado; F1 macro inferior. |

  Las desviaciones estándar y tiempos de esta tabla corresponden a la ejecución revisada del 09/12/2026 y deben mantenerse vinculados a esa misma ejecución. No se mezclan con resultados preliminares anteriores. Gradient Boosting se conserva como experimento independiente: F1 0,8582; accuracy 0,8977; entrenamiento 4.407,5079 s.

- Justificación de la elección con **coste / beneficio** y explicación del **porqué** de los resultados. Regresión Logística obtuvo una media F1 macro ligeramente superior a MLPClassifier en la última ejecución (0,9257 frente a 0,9244; diferencia 0,0013). Además, registró menor tiempo (27,55 s frente a 68,86 s), por lo que ofreció el mejor equilibrio observado entre rendimiento y coste computacional. La elección favorece una solución más sencilla de mantener y desplegar. El experimento de Gradient Boosting refuerza la decisión de no elegir un método cuyo resultado fue inferior y cuyo entrenamiento duró aproximadamente 73,45 minutos. La explicación causal detallada de las diferencias entre modelos no se ha medido; se presenta como interpretación técnica, no como hallazgo experimental.
- Fugas detectadas y cómo se evitaron. La regla de trabajo fue mantener TEST fuera del entrenamiento y de la selección de modelos y utilizarlo una sola vez para la evaluación final. Se comprobó que no había identificadores compartidos entre los conjuntos. La extracción de características y cualquier transformación deben mantenerse coherentes entre TRAIN, VALIDACIÓN y TEST; cualquier ajuste aprendido debe calcularse solo con TRAIN. No se documenta una fuga confirmada en el resultado final.

## 5. Evaluación y resultados (2-3 páginas) · *R5 · criterio D*

- Métricas finales en el test (una sola evaluación), **con incertidumbre** (intervalos o variación).

  | Métrica TEST | Resultado |
  |---|---:|
  | Número de imágenes | 3.634 |
  | Accuracy | 94,28 % |
  | Precisión macro | 92,52 % |
  | Recall macro | 93,03 % |
  | F1 macro | 92,70 % |
  | Tiempo de entrenamiento registrado | 6,57 s |

  El cuaderno carga `sprint-15/modelo_candidato.joblib` y aplica `predict` directamente a `X_test`; verifica que la entrada tiene forma (3.634, 1.280) y que el modelo reconoce las diez clases. No ejecuta `fit` ni ajusta el modelo con TEST. El cuaderno no localizó `resultados_test_final.csv`, por lo que no pudo realizar la comparación histórica con ese registro. TEST se utilizó para una única evaluación final y no para ajustar el modelo. No se dispone de intervalo de confianza ni de una estimación de incertidumbre calculada sobre TEST; por tanto, las cifras anteriores son estimaciones puntuales y no deben presentarse como si incluyeran un intervalo estadístico. La variabilidad de validación cruzada se informa por separado; el cuaderno no calcula intervalos de confianza ni bootstrap para TEST.

**Métricas por clase en TEST (informe de clasificación del cuaderno):**

| Clase | n TEST | Precisión | Recall | F1 | Errores |
|---|---:|---:|---:|---:|---:|
| Bacterial spot | 436 | 0,9551 | 0,9748 | 0,9648 | 11 |
| Early blight | 215 | 0,8602 | 0,7442 | 0,7980 | 55 |
| Late blight | 372 | 0,9245 | 0,9543 | 0,9392 | 17 |
| Leaf Mold | 172 | 0,9709 | 0,9709 | 0,9709 | 5 |
| Septoria leaf spot | 337 | 0,9192 | 0,9110 | 0,9151 | 30 |
| Spider mites | 320 | 0,9018 | 0,9469 | 0,9238 | 17 |
| Target Spot | 288 | 0,8649 | 0,8889 | 0,8767 | 32 |
| Tomato Yellow Leaf Curl Virus | 1100 | 0,9926 | 0,9791 | 0,9858 | 23 |
| Tomato mosaic virus | 66 | 0,9028 | 0,9848 | 0,9420 | 1 |
| Healthy | 328 | 0,9599 | 0,9482 | 0,9540 | 17 |

La matriz de confusión del TEST identifica 55 errores en Early blight, 32 en Target Spot y 30 en Septoria leaf spot. Entre las confusiones más frecuentes: Early blight → Late blight (16) y → Septoria leaf spot (13); Target Spot → Spider mites (14) y → hojas saludables (8).

- Visualizaciones y explicabilidad: El cuaderno `04_evaluacion_generado.ipynb` ya genera la matriz de confusión y el informe de clasificación del modelo guardado sobre TEST, además de las curvas ROC y precisión-recall por clase sobre VALIDACIÓN. Para explicar el comportamiento del modelo se generaron dos análisis complementarios:
- explicacion_modelo.png e importancia_caracteristicas.csv: importancia por permutación de las 1.280 características extraídas por MobileNetV2. El análisis se realizó sobre 500 ejemplos de VALIDACIÓN del primer fold, con cinco repeticiones. Permite identificar las características que más influyen globalmente en el rendimiento del clasificador.
- sensibilidad_por_oclusion.png: análisis de sensibilidad por oclusión sobre seis imágenes de VALIDACIÓN (tres aciertos y tres errores). Muestra cómo cambia la confianza de la predicción al ocultar diferentes regiones de las hojas. Es una explicación visual localizada, aunque no constituye una segmentación de lesiones.- **Análisis de errores**: dónde falla y ejemplos. El análisis detallado disponible se realizó sobre VALIDACIÓN, no sobre TEST: 2.914 imágenes, 2.757 aciertos y 157 errores; accuracy 94,61 % y F1 macro 93,34 %. Las clases con más dificultades identificadas fueron:
  - **Early blight (tizón temprano):** 37 errores y recall del 77,44 %.
  - **Target Spot (mancha objetivo):** 29 errores y recall del 87,05 %.
  - Se registraron 82 predicciones erróneas con confianza igual o superior al 80 % y 65 con confianza igual o superior al 90 %. La confianza media indicada para los errores fue del 80,47 %.

  En VALIDACIÓN, la prueba `class_weight="balanced"` obtuvo accuracy 94,44 % y F1 macro 0,9302, por debajo de la referencia (94,61 % y 0,9334), por lo que se descartó. Estos resultados muestran que algunas predicciones incorrectas pueden aparecer con confianza alta. Por ello, la confianza no debe interpretarse automáticamente como probabilidad calibrada de acierto. Los ejemplos individuales deben insertarse desde las imágenes y salidas guardadas en el análisis de VALIDACIÓN; no se inventan nombres de archivo ni diagnósticos concretos. Los resultados de VALIDACIÓN no sustituyen ni modifican las métricas finales de TEST.
- Generalización: rendimiento con datos distintos (otro periodo, fotos reales, preguntas nuevas…). No se ha documentado una evaluación externa con fotografías nuevas tomadas en explotaciones, otros dispositivos o condiciones ambientales diferentes. Por tanto, el 94,28 % de accuracy en TEST no demuestra por sí solo generalización a cualquier entorno agrícola. Se necesita una prueba piloto con imágenes reales, etiquetadas por personal experto y procedentes de condiciones distintas a las del conjunto de referencia.

## 6. IA responsable (2 páginas) · *R6 · criterio E*

- Checklist ético actualizado (resumen) y registro de riesgos (tabla de los riesgos altos). Riesgos relevantes identificados para el uso previsto: error de clasificación que induzca a una decisión agronómica inadecuada; exceso de confianza en predicciones incorrectas; diferencias de rendimiento ante condiciones de captura no representadas; uso fuera de las diez clases conocidas; y tratamiento de imágenes que puedan contener información identificable o metadatos. La evaluación formal del registro de riesgos, su probabilidad, impacto, responsable y estado de mitigación debe incorporarse desde el anexo de riesgos; esos valores no constan en la información recuperada.

  | Riesgo | Consecuencia | Medida/estado documentado |
  |---|---|---|
  | Clasificación incorrecta | Diagnóstico orientativo equivocado y posible decisión agronómica inadecuada. | Supervisión humana; no utilizar como diagnóstico autónomo. |
  | Error con confianza alta | El usuario puede confiar indebidamente en una predicción errónea. | Se identificaron errores de VALIDACIÓN con confianza ≥80 % y ≥90 %; umbral de abstención o incertidumbre aún no acreditado como mitigación evaluada. |
  | Cambio de dominio | Menor rendimiento con fotos reales, otras cámaras, iluminación o cultivos. | Limitación reconocida; falta evaluación externa. |
  | Imagen fuera de las diez clases | El modelo puede forzar una clase conocida aunque la imagen no corresponda. | Debe advertirse que solo contempla las diez clases entrenadas; detector de desconocidos no acreditado. |
  | Privacidad y metadatos | Exposición accidental de datos personales o de localización. | No consta tratamiento específico ni análisis de imágenes con datos personales; aplicar minimización y revisar metadatos antes de una eventual puesta en producción. |

- **Sesgos por subgrupos**: métricas, hallazgos y **mitigación aplicada y evaluada**. Las clases del dataset representan enfermedades/etiquetas de hojas, no subgrupos demográficos. No se dispone de variables verificadas para comparar el rendimiento por región, variedad, explotación, dispositivo, iluminación, temporada u otras condiciones de captura. Por ello no es posible afirmar que se haya realizado una evaluación de sesgo por subgrupos. Se probó `class_weight="balanced"`, pero no mejoró los resultados y se descartó; esta prueba es un ajuste por clase y no demuestra por sí sola la eliminación de sesgos de muestreo. No consta una mitigación por subgrupos aplicada y evaluada con datos separados por esos grupos.
- Clasificación **RGPD / AI Act** con justificación. El sistema clasifica imágenes de hojas de tomate y no tiene como finalidad evaluar o decidir sobre personas. Con la información disponible no se identifica un tratamiento necesario de datos personales ni un supuesto de alto riesgo del AI Act por el mero hecho de clasificar imágenes vegetales. La clasificación jurídica definitiva depende del uso real, del contexto de despliegue, de los datos que se recojan y de si las imágenes incorporan datos personales o metadatos identificables. No debe afirmarse una exención absoluta sin revisar el flujo real de datos y el uso previsto.
- Limitaciones, usos no permitidos y supervisión humana. No utilizar el modelo como diagnóstico definitivo, como sustituto de un técnico agrícola ni para recomendar tratamientos automáticamente. No extrapolar el resultado a especies, enfermedades o clases que no estén entre las diez etiquetas. No asumir que una confianza alta garantiza una predicción correcta. Toda decisión de tratamiento o intervención debe ser revisada por personal cualificado.

## 7. Demostrador y reproducibilidad (1 página) · *R7, R8 · criterio F*

- Qué hace el demostrador, tecnología, captura de pantalla y **manejo de errores del usuario**. El objetivo del demostrador es permitir introducir una imagen de hoja y obtener una predicción entre las diez clases contempladas. En el contexto del proyecto se ha trabajado con Python y Streamlit, pero no se ha recuperado evidencia suficiente para afirmar que la versión final del demostrador esté terminada, desplegada y probada. Insertar una captura real de la versión entregable. Documentar mensajes para archivo no válido, formato no admitido, imagen ausente, dimensiones incorrectas y predicción de baja fiabilidad únicamente si esos controles están implementados y probados.
- Cómo reproducir todo (resumen de los pasos del README), versiones y pruebas. El repositorio del equipo es https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS. Se registró semilla 42 para Python, NumPy y PyTorch, y configuración de reproducibilidad CUDA. En el proyecto se han utilizado, entre otras, las bibliotecas NumPy, Pandas y scikit-learn; también PyTorch/Torchvision para el flujo de extracción cuando corresponde. En conversaciones anteriores constan versiones de entorno distintas en momentos diferentes (Python 3.13.14/3.13.16/3.13.18, NumPy 2.4.6, Pandas 2.2.3 y scikit-learn 1.6.1), por lo que no deben presentarse como un único entorno reproducible sin contrastarlas con el entorno definitivo del README y los metadatos. La versión exacta final de todas las dependencias y las pruebas de reproducción deben copiarse de los ficheros entregados.
- Plan B y limitaciones técnicas. El cuaderno de modelado se desarrolló inicialmente en Google Colab y algunas rutas estaban vinculadas a `/content`; se identificó la necesidad de adaptar las rutas para poder ejecutar el proyecto fuera de Colab. La ejecución local requiere que las rutas, dependencias y ubicación de los artefactos estén documentadas. No se afirma que la ejecución fuera de Colab haya quedado verificada hasta disponer de una prueba completa.

## 8. Gestión del proyecto (½–1 página) · *R9, R11 · criterio G*

- Roles y rotación, backlog y sprints (objetivo y resultado de cada uno). Equipo: Montse, Cande, Marisol y Elena. El trabajo se organizó mediante sprints del proyecto IFCD107 y el repositorio compartido de Las Guerreras. Para Sprint 16 se propusieron estas responsabilidades: Montse, evaluación; Cande, sesgos y riesgos; Marisol, demostrador y pruebas; Elena, memoria técnica, model card y coordinación. Este reparto debe identificarse como reparto propuesto si no existe evidencia de que se mantuviera exactamente. No se dispone aquí de un resumen verificable de objetivo y resultado de cada sprint anterior ni de la rotación efectiva de roles.
- **Mejoras entre retrospectivas** (acción → efecto). No se han recuperado acuerdos concretos de retrospectivas con su evidencia de seguimiento y efecto medido. No se atribuyen mejoras a una retrospectiva sin acta, tablero o evidencia.
- Reparto de trabajo y evidencias (commits, tablero). La evidencia debe obtenerse del historial de commits, tablero y actas/retros del repositorio. Repositorio: https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS. No se incluyen cantidades de commits ni tareas cerradas porque no constan en la información recuperada.

## 9. Conclusiones y recomendaciones (1 página) · *criterio H*

- **Qué recomendamos al cliente** (acciones concretas y priorizadas).
  1. Mantener la Regresión Logística sobre características extraídas por MobileNetV2 como candidato de esta entrega: obtuvo 94,28 % de accuracy y 92,70 % de F1 macro en TEST.
  2. Utilizar el demostrador únicamente como apoyo a la revisión humana, no como sistema autónomo de diagnóstico o tratamiento.
  3. Antes de un despliegue real, realizar un piloto con fotografías de explotaciones y condiciones variadas, etiquetadas por personal experto.
  4. Estudiar un mecanismo de abstención o aviso de incertidumbre, ya que en VALIDACIÓN se observaron errores con confianza elevada. La mitigación deberá evaluarse con datos independientes antes de afirmar que mejora la seguridad.
  5. Completar la documentación de licencias, dependencias, pruebas, riesgos, evidencias Scrum y evaluación externa.
- Qué **no** debe hacerse con el modelo. No debe utilizarse para diagnosticar definitivamente, prescribir tratamientos, sustituir el criterio agronómico, clasificar enfermedades fuera de sus diez clases ni asumir que el rendimiento de TEST garantiza el mismo resultado en cualquier explotación.
- Límites del estudio y **trabajo futuro** (3 líneas). El estudio se basa en imágenes de PlantVillage y no acredita todavía generalización en condiciones reales de cultivo. Faltan una evaluación externa, métricas por condiciones de captura y una política de abstención validada. El siguiente paso es un piloto controlado con supervisión experta, registro de errores y revisión de riesgos.

## Referencias y licencias

- PlantVillage, conjunto de imágenes de hojas de plantas; licencia indicada en el proyecto: Creative Commons Attribution-ShareAlike 3.0 (CC BY-SA 3.0). La referencia bibliográfica completa y la URL exacta de descarga deben consignarse desde la ficha de datos original del repositorio.
- Sandler, M. et al. (2018). *MobileNetV2: Inverted Residuals and Linear Bottlenecks*. Referencia de la arquitectura MobileNetV2 utilizada para extracción de características.
- Documentación de scikit-learn: Regresión Logística, Random Forest, SVM, MLPClassifier, GradientBoostingClassifier y métricas de clasificación. Añadir las versiones exactas utilizadas en el entorno final.
- Documentación de PyTorch/Torchvision y Streamlit, en las versiones que figuren en el entorno definitivo.
- Repositorio del proyecto Las Guerreras: https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS

## Anexos (no cuentan para las páginas)

A. Ficha de proyecto · B. Plan de datos y licencias · C. Registro de experimentos (`experimentos/registro.csv`) · D. Model card · E. Registro de riesgos éticos · F. Capturas del tablero y retros · G. Enlace al repositorio y a la etiqueta `v1.0-entrega`.

Los anexos deben incorporarse desde los ficheros reales del repositorio. No se considera acreditada la existencia de la etiqueta `v1.0-entrega` hasta comprobarla en GitHub.

---

### Mapa de requisitos (comprobad que cada uno tiene su sección)

| Requisito | Dónde se demuestra | ✔ |
|---|---|---|
| R1 Problema y métricas | §1 | |
| R2 Datos con fuente y licencia, EDA | §2 | |
| R3 Baseline + ≥ 3 modelos, validación sin fuga | §3, §4 | |
| R4 Modelo neuronal o LLM/RAG | §4 | |
| R5 Evaluación con visualizaciones | §5 | |
| R6 IA responsable (checklist, sesgos, riesgo) | §6 | |
| R7 Demostrador ejecutable | §7 | |
| R8 Repositorio reproducible | §7 y README | |
| R9 Evidencia Scrum | §8 y anexo F | |
| R10 Memoria de 10-15 páginas | este documento | |
| R11 Defensa con todos los integrantes | Sprint 17 | |

### Presupuesto de páginas (total 10-15)

Resumen 1 · Problema 1 · Datos 2 · Metodología 1 · Modelado 2 · Evaluación 2 · IA responsable 2 · Demostrador 1 · Gestión 0,5 · Conclusiones 1 = **13,5** (holgura de 1,5 páginas).

### Lista de comprobación de calidad

- [ ] Cada figura tiene título-conclusión, ejes con nombre y se cita en el texto.
- [ ] Las cifras coinciden con el README, el registro de experimentos y la presentación.
- [ ] Cada afirmación importante tiene evidencia (tabla, figura o referencia).
- [ ] Sin párrafos genéricos sobre «qué es la IA»: solo lo necesario para entender el proyecto.
- [ ] Revisada por una persona que no la escribió.
