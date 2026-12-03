# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Montse

**Repaso rápido**

| **Pregunta** | **Mi respuesta** |
|---|---|
| ¿Hay baseline + ≥ 3 modelos + 1 neuronal (o LLM/RAG) con la **misma** partición? | A medias |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | Sí |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | Sí |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | Sí |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | Sí |
| ¿El test se evaluó una sola vez, después de elegir? | Sí |
| ¿Hay modelo guardado y primera explicación? | A medias |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | A medias |

**Puntúate de 1 a 4 en cada criterio de la rúbrica:**

| **Criterio** | **Mi puntuación (1–4)** | **Por qué (una frase)** | **Qué haría para subir un punto** |
|---|---:|---|---|
| Corrección técnica | 3 | He participado en el trabajo técnico de preparación del proyecto y en la revisión de los modelos. | Completar las comprobaciones técnicas y revisar los entregables finales. |
| Reproducibilidad | 3 | El proyecto cuenta con semilla común, versiones del entorno y validación cruzada agrupada. | Completar el registro CSV con los experimentos y sus parámetros. |
| Análisis y comunicación al cliente | 3 | Se han comparado los resultados y se ha seleccionado un candidato con criterios medibles. | Explicar con mayor claridad qué significan las métricas para una persona no técnica. |
| IA responsable | 3 | Se ha trabajado para evitar que imágenes de una misma hoja aparezcan en particiones diferentes. | Documentar con más detalle las limitaciones de los datos y del modelo. |

- **Lo que más me costó fue** comprender y preparar el proceso técnico de extracción y utilización de características, **porque** era necesario transformar las imágenes en datos que pudieran utilizar los modelos.
- **He usado IA para** resolver dudas y apoyar la documentación del proyecto, **y lo que he comprobado a mano es** que los datos, las características y los resultados utilizados correspondan al proyecto.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Cande  
**Revisado por (yo):** Montse

**¿Está lo que pide el reto?**

| **Entregable (nómbralo)** | **¿Está y se entiende?** | **Comentario breve** |
|---|---|---|
| `03_modelos.ipynb` | ✔ | Presenta los modelos evaluados y los resultados de validación cruzada. |
| `justificacion_candidato.md` | ✔ | Justifica la selección del modelo mediante métricas y tiempos. |
| `registro.csv` | ✔ | Falta incorporar las filas correspondientes a los experimentos realizados. |
| `metadatos.json` | ✔ | Incluye información del modelo seleccionado y del entorno. |
| `explicacion_modelo.png` | ✔ | Presenta una primera explicación de las características utilizadas. |

**Puntuación (1–4) de quien revisa:**

| **Criterio** | **Puntuación** | **Comentario breve** |
|---|---:|---|
| Corrección técnica | 3 | Los modelos se han comparado utilizando los datos de AgroVisión IA. |
| Reproducibilidad | 3 | Se han documentado las versiones y la semilla, aunque falta completar el registro. |
| Análisis y comunicación al cliente | 3 | La justificación permite entender por qué se ha elegido el candidato. |
| IA responsable | 3 | Se han aplicado medidas para reducir el riesgo de fuga de información. |

- **Lo que está muy bien:** el trabajo de preparación de las características y la comparación de los modelos.
- **Lo que yo cambiaría, y por qué:** completaría el registro de experimentos y ampliaría la explicación de los resultados para facilitar su comprensión.

> Se valora el trabajo, no a la persona. La coevaluación se realiza sobre el trabajo de la compañera asignada.
