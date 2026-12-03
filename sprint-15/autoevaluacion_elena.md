# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Elena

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
| Corrección técnica | 3 | He participado en la revisión de los resultados y en la comprobación de la validación de los modelos. | Completar todas las comprobaciones y entregables pendientes. |
| Reproducibilidad | 3 | El proyecto utiliza semilla 42, versiones registradas y validación cruzada agrupada. | Completar el registro de experimentos y verificar la ejecución completa del notebook. |
| Análisis y comunicación al cliente | 3 | Se compararon varios modelos y se justificó la elección de Regresión Logística. | Mejorar la explicación visual de las características y de las limitaciones del modelo. |
| IA responsable | 3 | Se ha tenido en cuenta la separación de grupos para evitar fugas de información. | Documentar mejor las limitaciones y los posibles errores de clasificación. |

- **Lo que más me costó fue** coordinar la comprobación de los resultados de los distintos modelos, **porque** era necesario asegurarnos de que las comparaciones fueran válidas y utilizaran las mismas condiciones.
- **He usado IA para** ayudar a revisar y documentar el proyecto, **y lo que he comprobado a mano es** las métricas, las particiones, los resultados y los archivos generados.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Montse  
**Revisado por (yo):** Elena

**¿Está lo que pide el reto?**

| **Entregable (nómbralo)** | **¿Está y se entiende?** | **Comentario breve** |
|---|---|---|
| `03_modelos.ipynb` | ✔ | Contiene la comparación de modelos y la validación cruzada agrupada. |
| `justificacion_candidato.md` | ✔ | Explica la elección de Regresión Logística y compara los resultados. |
| `registro.csv` | ✔ | Está preparado el formato, pero falta completar las filas de los experimentos. |
| `metadatos.json` | ✔ | Recoge el modelo candidato, las métricas y las versiones del entorno. |
| `explicacion_modelo.png` | ✔ | Incluye una primera explicación mediante importancia de características. |

**Puntuación (1–4) de quien revisa:**

| **Criterio** | **Puntuación** | **Comentario breve** |
|---|---:|---|
| Corrección técnica | 3 | La comparación de modelos y la validación agrupada están realizadas. |
| Reproducibilidad | 3 | Se dispone de semilla, versiones y metadatos, aunque falta completar el registro de experimentos. |
| Análisis y comunicación al cliente | 3 | La elección está justificada con métricas y tiempos de ejecución. |
| IA responsable | 3 | Se han considerado las fugas de información y las limitaciones de las características extraídas. |

- **Lo que está muy bien:** la comparación de los modelos y la justificación del candidato elegido.
- **Lo que yo cambiaría, y por qué:** completaría el `registro.csv` con todas las pruebas para que el historial de experimentos sea verificable.

> Se valora el trabajo, no a la persona. La coevaluación se realiza sobre el trabajo de la compañera asignada.
