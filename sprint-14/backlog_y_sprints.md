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
