# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Marisol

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
| Corrección técnica | 3 | He participado en la revisión de la información del proyecto y en la comprobación de los resultados y documentos. | Completar las verificaciones pendientes y revisar los archivos de entrega. |
| Reproducibilidad | 3 | El proyecto dispone de semilla común, versiones del entorno y particiones agrupadas. | Completar el registro de experimentos y dejar documentado todo el proceso. |
| Análisis y comunicación al cliente | 3 | Se han comparado los modelos y se ha documentado la elección del candidato. | Mejorar la explicación de los resultados para que sean comprensibles para un cliente no técnico. |
| IA responsable | 3 | Se han tenido en cuenta la separación de grupos y las limitaciones de las características visuales. | Ampliar la documentación sobre errores, limitaciones y uso responsable del modelo. |

- **Lo que más me costó fue** revisar que los datos estuvieran correctamente separados y que la comparación de los modelos fuera válida, **porque** era importante evitar que imágenes relacionadas aparecieran en particiones diferentes.
- **He usado IA para** resolver dudas y apoyar la redacción de la documentación, **y lo que he comprobado a mano es** la información de los datos, los resultados de validación y las conclusiones del proyecto.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Elena  
**Revisado por (yo):** Marisol

**¿Está lo que pide el reto?**

| **Entregable (nómbralo)** | **¿Está y se entiende?** | **Comentario breve** |
|---|---|---|
| `03_modelos.ipynb` | ✔ | Contiene la comparación de modelos y la validación cruzada agrupada. |
| `justificacion_candidato.md` | ✔ | Explica la elección del candidato con resultados de validación y coste computacional. |
| `registro.csv` | ✔ | Falta completar el historial de experimentos con las pruebas realizadas. |
| `metadatos.json` | ✔ | Recoge los datos principales del modelo seleccionado y del entorno. |
| `explicacion_modelo.png` | ✔ | Ofrece una primera explicación de la importancia de las características. |

**Puntuación (1–4) de quien revisa:**

| **Criterio** | **Puntuación** | **Comentario breve** |
|---|---:|---|
| Corrección técnica | 3 | La separación por grupos y la comparación de modelos están documentadas. |
| Reproducibilidad | 3 | Se han registrado las versiones y la semilla, pero el CSV necesita completarse. |
| Análisis y comunicación al cliente | 3 | La elección de Regresión Logística está respaldada por resultados medibles. |
| IA responsable | 3 | Se han considerado las fugas de información y las limitaciones de la explicación del modelo. |

- **Lo que está muy bien:** la revisión de las particiones y la comprobación de que los grupos no se mezclen entre entrenamiento, validación y test.
- **Lo que yo cambiaría, y por qué:** completaría el registro de experimentos y reforzaría la explicación de las limitaciones del modelo para que el cliente conozca también sus posibles errores.

> Se valora el trabajo, no a la persona. La coevaluación se realiza sobre el trabajo de la compañera asignada.
