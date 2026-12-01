# Ficha de proyecto (1 página) · Anexo A

**Equipo (nombre de la consultora):** Las Guerreras · **Fecha:** 27/11/2026 · **Versión:** 1

## 1. Equipo y roles iniciales

| Persona | Rol en el Sprint 14 | Rotación prevista (S15 / S16) |
|---|---|---|
| Montse | Scrum Master | Técnica / Datos |
| Cande | Responsable técnico | Datos / IA responsable |
| Marisol | Responsable de datos | IA responsable / Scrum Master |
| Elena | Responsable de IA responsable | Scrum Master / Técnica |

## 2. Brief elegido y pregunta de negocio

- **Brief:** 2 Cultivos.
- **Pregunta de negocio en una frase:** «¿Podemos clasificar fotografías de hojas de tomate para que agricultores y técnicos agrícolas puedan identificar posibles enfermedades y priorizar las plantas que necesitan una inspección profesional?»

## 3. Cliente y decisión que se apoyará

- **Quién usará el resultado:** Agricultores y técnicos agrícolas.
- **Decisión concreta que mejorará** (y qué pasa hoy sin el modelo): Ayudar a identificar de forma preliminar posibles enfermedades en las hojas y priorizar qué plantas revisar primero. Actualmente, la identificación inicial depende de la inspección visual y de la experiencia de la persona. La herramienta será un apoyo orientativo y no sustituirá el diagnóstico de un profesional.

## 4. Datos

| Fuente (enlace) | Licencia | Tamaño | Variables clave | Limitaciones previstas |
|---|---|---|---|---|
| [Hugging Face – mohanty/PlantVillage](https://huggingface.co/datasets/mohanty/PlantVillage). Fuente original: Hughes, D. P. y Salathé, M. (2015), *An open access repository of images on plant health to enable the development of mobile disease diagnostics*. | CC BY-SA 3.0, según la ficha de Hugging Face;  es una licencia libre, reconocida para contenidos y bases de datos, aunque no es una licencia de software.Entrenar modelos de Machine Learning. Utilizarlas con fines comerciales. | PlantVillage: 54.305 imágenes. Subconjunto de tomate: 18.160 imágenes en 10 clases (1 sana y 9 enfermedades): 14.521 para train y 3.639 para test. | `image`, `image_path`, `label` y `leaf_id`. | Imágenes tomadas en condiciones controladas, por lo que pueden diferir de fotografías reales de campo. Posible desbalance entre clases. Hay que comprobar nulos y duplicados tras la descarga y revisar `leaf_id` para evitar fugas de información entre train y test; si corresponde, separar por grupos. |

Licencia: CC BY-SA 3.0 Unported (Creative Commons Atribución-CompartirIgual).
La licencia está declarada expresamente en la ficha oficial de Hugging Face y en la publicación original de Hughes y Salathé (2015). Esta publicación indica que el conjunto de imágenes se distribuye bajo dicha licencia y establece que los algoritmos entrenados con estos datos también quedan sujetos a sus condiciones.
Se permite el uso y la adaptación del conjunto de datos, incluido el uso comercial, respetando las obligaciones de atribución y compartir bajo la misma licencia cuando corresponda. Se conserva la referencia a la fuente original y a la versión exacta utilizada. Aunque existe una declaración de licencia para el conjunto, no se ha podido verificar documentalmente la titularidad individual de los derechos de todas las fotografías.

## 5. Métrica de éxito y baseline

- **Métrica de negocio:**Reducir el tiempo de detección de enfermedades en hojas de tomate en un 30 %, respecto a la inspección visual manual.
- **Métrica técnica:**  F1-macro, para evaluar el rendimiento del modelo en las 10 clases (1 clase sana y 9 enfermedades).
- **Umbral de éxito acordado:**F1-macro ≥ 0,80 y reducción del tiempo de detección ≥ 30 %.
- **Baseline previsto:** DummyClassifier(strategy="most_frequent"), que predice siempre la clase mayoritaria. Resultado obtenido en validación: F1-macro = 0,0442 y accuracy = 0,2834.
- **Partición de los datos:** División por grupos leaf_id, para evitar que imágenes de una misma hoja aparezcan en entrenamiento y validación:
Entrenamiento: 11.513 imágenes (63,4 %)
Validación: 3.013 imágenes (16,6 %)
Test: 3.634 imágenes (20 %)

## 6. Modelos previstos (≥ 3, incluyendo redes neuronales / LLM según el brief)

- **Enfoque elegido y por qué:** Clasificación supervisada de imágenes. Se dispone de 18.160 fotografías de hojas de tomate etiquetadas en 10 clases. Se compararán modelos clásicos y redes neuronales para evaluar su capacidad de distinguir las clases y detectar los errores por enfermedad.
1. **Baseline:** predicción de la clase mayoritaria.
2. **HOG + SVM:** extracción de características visuales HOG y clasificación mediante Support Vector Machine.
3. **CNN sencilla:** red neuronal convolucional entrenada con las imágenes del conjunto de datos.
4. **MobileNetV2:** red neuronal convolucional con transferencia de aprendizaje.

## 7. Demostrador previsto

- **Tecnología:** Streamlit · Gradio · notebook con widgets · API. **Qué hará:** ______
- **Plan B si falla la demo:** vídeo de 90 s.

## 8. Riesgos y mitigación

| Riesgo | Tipo (datos / cómputo / ética / equipo) | Mitigación |
|---|---|---|
| | | |
| | | |
| | | |

*Clasificación preliminar AI Act: ______ · ¿Datos personales? sí / no*

## 9. Backlog inicial (10-15 historias) y objetivo de cada sprint

# Backlog, objetivos por sprint y evidencias Scrum

**Proyecto:** AgroVision IA · **Product Owner:** el docente · **Scrum Master (rota):** Montse (S14), Elena (S15), Marisol (S16), Cande (S17)

> Requisito R9: tablero, backlog, planning / review / retro de cada sprint. Guardad **capturas o exportación** del tablero (o su enlace en el README) al final de cada sprint; si son ficheros, en una carpeta `scrum/` dentro de ese `sprint-NN/`.

## 1. Formato de historia de usuario

> **Como** integrante del equipo responsable de datos **quiero** documentar la fuente, versión y licencia del conjunto PlantVillage **para** asegurar la trazabilidad de los datos y comprobar las condiciones de uso.
>
> **Criterios de aceptación:** ① Se identifica el repositorio y la revisión exacta del conjunto de datos. ② Se documentan la licencia, la atribución y sus condiciones de uso. ③ Se registran las limitaciones conocidas y se indica si los datos se incluyen o no en el repositorio del proyecto.
>
> **Estimación:** M · **Responsable:** Marisol · **Sprint:** 14 · **Estado:** Hecho

## 2. Backlog inicial (10-15 historias)
| ID | Historia | Criterios de aceptación | Tam. | Sprint | Responsable | Estado |
|---|---|---|---|---|---|---|
| H1 | Como equipo queremos definir el problema, el usuario, el alcance y las métricas de AgroVision IA para trabajar con un objetivo común | Ficha del proyecto completada; pregunta de negocio y métricas documentadas; decisión GO/NO-GO  | M | 14 | Montse | Hecho |
| H2 | Como responsable de datos quiero documentar la fuente, versión y licencia de PlantVillage para asegurar la trazabilidad y el uso adecuado | Repositorio y revisión fijados; licencia y atribución documentadas; limitaciones y condiciones de uso indicadas en el plan de datos | M | 14 | Marisol | Hecho |
| H3 | Como equipo queremos explorar las imágenes de tomate para conocer su distribución y calidad antes de modelar | EDA documentado; distribución de las 10 clases revisada; calidad, duplicados y limitaciones descritos con hallazgos verificables | M | 14 | Marisol | Hecho |
| H4 | Como equipo queremos disponer de una partición reproducible sin fuga entre hojas para evaluar los modelos de forma fiable | Particiones train/validación/test documentadas; separación por `leaf_id`; semilla y tamaños registrados; comprobación de grupos compartidos | M | 14 | Cande | Hecho |
| H5 | Como equipo queremos medir un baseline para disponer de una referencia con la que comparar los modelos | Baseline ejecutado; F1 macro y accuracy registrados; partición y resultados exportados; conclusión documentada | S | 14 | Elena | Hecho |
| H6 | Como equipo queremos identificar y documentar los riesgos específicos de AgroVision IA para prevenir usos o resultados perjudiciales | Registro con al menos cinco riesgos específicos; probabilidad, impacto, mitigación y responsable asignados; checklist S14 cumplimentado | M | 14 | Elena | Hecho |
| H7 | Como equipo queremos entrenar y comparar al menos tres enfoques de clasificación de imágenes para encontrar un modelo adecuado | Comparación de al menos tres enfoques previstos; misma partición y métricas; resultados de cada ejecución conservados | L | 15 | Montse | Por hacer |
| H8 | Como equipo queremos entrenar y registrar una red neuronal con transferencia de aprendizaje para evaluar su rendimiento en las diez clases | MobileNetV2 entrenada y configuración registrada; ejecución y métricas documentadas; la prueba preliminar de 100 imágenes se identifica como prueba piloto, no como resultado final | L | 15 | Montse | Por hacer |
| H9 | Como equipo queremos registrar los experimentos y seleccionar un candidato para justificar técnicamente la elección | Registro con configuración, métricas y resultados; comparación reproducible; candidato elegido y decisión justificada | M | 15 | Cande | Por hacer |
| H10 | Como cliente queremos visualizar el rendimiento y los errores del candidato para comprender sus aciertos y limitaciones | Métricas finales calculadas; matriz de confusión y gráficos por clase disponibles; errores relevantes comentados | M | 16 | Elena | Por hacer |
| H11 | Como responsable de IA responsable quiero revisar los riesgos, el comportamiento por clase y las medidas de mitigación para reducir posibles daños | Riesgos revisados con evidencias; errores y limitaciones analizados; medidas y evaluación de mitigación documentadas | M | 16 | Cande | Por hacer |
| H12 | Como equipo queremos probar el candidato con fotografías propias autorizadas para comprobar sus limitaciones fuera de PlantVillage | Fotografías propias obtenidas con permiso; prueba externa separada del entrenamiento y test; resultados y limitaciones registrados; si no se consiguen, ausencia justificada | M | 16 | Marisol | Por hacer |
| H13 | Como usuario quiero probar el modelo en una aplicación para obtener una clasificación orientativa de una hoja de tomate | Aplicación Streamlit ejecutable; permite subir imagen; muestra clase y confianza o «No concluyente»; instrucciones de uso y plan B documentados | L | 16 | Elena | Por hacer |
| H14 | Como equipo queremos cerrar la memoria y preparar la presentación y defensa para comunicar el proyecto y sus resultados | Memoria técnica completa; presentación de máximo 12 diapositivas; ensayo realizado; preguntas repartidas y todas las integrantes participan | L | 17 | Las Guerreras | Por hacer |

## 3. Objetivo de cada sprint (Sprint Goal)
| Sprint | Duración | Objetivo (una frase medible) | Hito |
|---|---|---|---|
| 14 | 3 días | Dejar completadas la ficha, la documentación y auditoría de datos, el EDA, la partición reproducible, el baseline y el registro inicial de riesgos. | día 1 brief y ficha · día 2 go / no-go |
| 15 | 3 días | Entrenar y comparar al menos tres enfoques, registrar sus experimentos y seleccionar un modelo candidato justificado, sin realizar preparación de datos. | último día: modelo candidato |
| 16 | 3 días | Evaluar el candidato con métricas y análisis de errores, revisar riesgos, probar fotografías propias si están disponibles, y cerrar el demostrador y la memoria técnica. | último día, 14:30: congelación |
| 17 | 2 días | Entregar una memoria y una presentación de máximo 12 diapositivas, realizar un ensayo y completar la defensa con participación de las cuatro integrantes. | día 1 ensayo · día 2 defensa |

## 4. Ceremonias (dentro de las horas del sprint)
| Ceremonia | Cuándo | Qué se anota |
|---|---|---|
| Planning | Primeros 30 min | Se definió el objetivo del sprint, se seleccionaron las historias del backlog y se repartieron las responsabilidades entre Montse, Cande, Marisol y Elena. |
| Daily (10 min) | Inicio de cada sesión | Cada integrante comenta qué ha hecho, qué va a hacer y si tiene algún bloqueo. Se revisa el avance de la ficha, los datos, el EDA, la partición, el baseline y los riesgos éticos. |
| Review | Última hora | Presentación de cinco minutos al docente: problema de negocio, datos utilizados, hallazgo del EDA, baseline, tres riesgos éticos y planificación de los siguientes sprints. |
| Retrospectiva (15 min) | Tras la review | Se acuerda qué ha funcionado bien, qué se debe mejorar y una acción concreta para aplicar durante el Sprint 15.|

## 5. Retrospectivas (una fila por sprint)
| Sprint | Qué fue bien | Qué mejorar | **Acción concreta acordada** | ¿Se cumplió la acción del sprint anterior? |
|---|---|---|---|---|
| 14 | Se repartieron las responsabilidades entre las cuatro integrantes y se avanzó en la documentación del proyecto, la auditoría de datos, el EDA, la partición y el baseline. | Mejorar la organización de las evidencias, completar la documentación del README y comprobar la reproducibilidad de los cuadernos antes de entregar. | Durante el Sprint 15, cada responsable actualizará el registro de experimentos y subirá sus avances al repositorio al finalizar cada sesión de trabajo. Montse comprobará que los avances estén documentados. | — |
| 15 | Pendiente de completar en la retrospectiva real del S15. | Pendiente de comentar por el equipo. | Pendiente de acordar y asignar responsable en la reunión. | Se comprobará la acción acordada en S14. |
| 16 | Pendiente de completar en la retrospectiva real del S16. | Pendiente de comentar por el equipo. | Pendiente de acordar y asignar responsable en la reunión. | Se comprobará la acción acordada en S15. |

*La rúbrica premia la **mejora entre retrospectivas**: comprobad en cada retro si cumplisteis la acción anterior.*


---

**Firmas del equipo (nombres):** Elena, Cande, Marisol, Montse · **Respuesta del docente:** ☐ GO ☐ GO con cambios ☐ NO-GO — Comentarios: ______
