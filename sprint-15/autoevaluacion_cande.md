# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Cande

**Repaso rápido**

| **Pregunta** | **Mi respuesta** |
|---|---|
| ¿Hay baseline + ≥ 3 modelos + 1 neuronal (o LLM/RAG) con la **misma** partición? | A medias |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | Sí |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? |Sí |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | Sí |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | Sí |
| ¿El test se evaluó una sola vez, después de elegir? | Sí |
| ¿Hay modelo guardado y primera explicación? | A medias |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | A medias |

**Puntúate de 1 a 4 en cada criterio de la rúbrica:**

| **Criterio** | **Mi puntuación (1–4)** | **Por qué (una frase)** | **Qué haría para subir un punto** |
|---|---:|---|---|
| Corrección técnica | 3 | He realizado la extracción de características con MobileNetV2, que permite utilizar las imágenes como entrada para los modelos. | Completar la documentación técnica del proceso y comprobar todos los archivos de salida. |
| Reproducibilidad | 3 | Las características se han guardado en un archivo NPZ y se han registrado las condiciones principales del entorno. | Incorporar todas las pruebas al registro CSV y documentar los pasos de extracción. |
| Análisis y comunicación al cliente | 3 | Se han comparado diferentes modelos y se ha elegido un candidato atendiendo a sus resultados. | Explicar mejor cómo se transforman las imágenes en características y qué significan los resultados. |
| IA responsable | 3 | Se ha trabajado con las particiones del conjunto de datos para evitar fugas entre grupos. | Documentar las limitaciones de la extracción y los posibles errores de clasificación. |

- **Lo que más me costó fue** realizar la extracción de características de las imágenes con MobileNetV2, **porque** era necesario conseguir que las imágenes se transformaran correctamente en vectores utilizables por los modelos.
- **He usado IA para** aclarar dudas técnicas y ayudar con la documentación, **y lo que he comprobado a mano es** el archivo de características generado, sus dimensiones y los resultados utilizados en el proyecto.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Marisol  
**Revisado por (yo):** Cande

**¿Está lo que pide el reto?**

| **Entregable (nómbralo)** | **¿Está y se entiende?** | **Comentario breve** |
|---|---|---|
| `03_modelos.ipynb` | ✔ | Incluye la comparación de los modelos entrenados con las características de MobileNetV2. |
| `justificacion_candidato.md` | ✔ | Presenta los resultados y explica la elección de Regresión Logística. |
| `registro.csv` | ✔ | Está definido el formato, pero todavía faltan las filas de los experimentos. |
| `metadatos.json` | ✔ | Identifica el modelo candidato, la métrica y las versiones utilizadas. |
| `explicacion_modelo.png` | ✔ | Incluye una primera explicación basada en la importancia de características. |

**Puntuación (1–4) de quien revisa:**

| **Criterio** | **Puntuación** | **Comentario breve** |
|---|---:|---|
| Corrección técnica | 3 | El proyecto utiliza características extraídas con MobileNetV2 y compara distintos clasificadores. |
| Reproducibilidad | 3 | Se conserva el archivo de características y se documentan las condiciones principales. |
| Análisis y comunicación al cliente | 3 | Los resultados están comparados y la selección del candidato está justificada. |
| IA responsable | 3 | Se ha prestado atención a la separación de grupos y a las limitaciones de la explicación. |

- **Lo que está muy bien:** la revisión de las particiones y la comprobación de que los grupos no se mezclen entre entrenamiento, validación y test.
- **Lo que yo cambiaría, y por qué:** añadiría más detalle sobre las características extraídas y completaría el registro CSV para mejorar la trazabilidad.

> Se valora el trabajo, no a la persona. La coevaluación se realiza sobre el trabajo de la compañera asignada.
