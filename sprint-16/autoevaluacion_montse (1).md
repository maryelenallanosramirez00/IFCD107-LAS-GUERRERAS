# Autoevaluación y coevaluación · «Entrega final: evaluar, demostrar y documentar»

> Documento individual del equipo **Las Guerreras** · Proyecto **AgroVisión IA**.
>
> Nota de cumplimentación: las respuestas se han preparado tomando como evidencia los notebooks `03_modelos.ipynb` y `04_evaluacion.ipynb`. Cuando un requisito no aparece en esos dos cuadernos, se indica como pendiente de acreditar; no significa necesariamente que no exista en otra parte del repositorio.


## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Montse

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| **Pregunta** | **Mi respuesta** |
| --- | --- |
| ¿La evaluación en test se hizo una sola vez, con gráficos y análisis de errores? | A medias |
| ¿Hay rendimiento por subgrupos y una mitigación aplicada **y medida**? | A medias |
| ¿El registro de riesgos está cerrado y hay clasificación RGPD / AI Act justificada? | No |
| ¿El demostrador funciona desde cero, gestiona entradas erróneas y avisa de la incertidumbre? | No |
| ¿Hay pruebas (`pytest -q`) y vídeo plan B? | No |
| ¿`requirements.txt` con versiones y README probado por otra persona del equipo? | A medias |
| ¿Model card y memoria (10–15 páginas) en PDF dentro de `docs/`? | No |
| ¿Etiqueta `v1.0-entrega` creada antes de las 14:30? | A medias |
| ¿Cada integrante ha entregado su coevaluación? | A medias |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| **Criterio** | **Mi puntuación (1–4)** | **Por qué (una frase)** | **Qué haría para subir un punto** |
| --- | --- | --- | --- |
| Corrección técnica | 3 | Los cuadernos muestran preparación de datos, separación train/validación/test, comparación de clasificadores y evaluación con métricas. La auditoría reconoce límites en la asignación de hojas. | Completar y dejar documentadas las comprobaciones finales y las limitaciones de los datos. |
| Reproducibilidad | 2 | Se fijan semillas y se reutilizan características MobileNetV2, pero no se acredita aquí una ejecución limpia desde cero ni un README y requirements probados por otra persona. | Probar el flujo completo en un entorno limpio y documentar versiones, rutas y pasos. |
| Análisis y comunicación al cliente | 3 | Se presentan matriz de confusión, errores por clase, curvas ROC y precisión-recall, y se explican las dificultades de Early blight y Target Spot. | Añadir una explicación orientada al usuario final sobre el alcance, los límites y cuándo pedir revisión humana. |
| IA responsable | 2 | Se analiza el desequilibrio y se comunica que la ponderación de clases no mejoró; en los notebooks revisados no consta el cierre del registro de riesgos ni la clasificación RGPD/AI Act. | Completar la evaluación de riesgos, privacidad, supervisión humana e incertidumbre y aportar evidencias. |

- **Lo que más me costó fue ajustar el modelo y analizar los resultados sin utilizar el conjunto de test para tomar decisiones**
- **He usado IA para ChatGPT para ordenar y revisar explicaciones; he comprobado manualmente el código, las métricas y que las conclusiones coincidan con las salidas del notebook**

Mi aportación, según el reparto identificado en `03_modelos.ipynb`, se centró en **el entrenamiento y la evaluación del modelo de Regresión Logística**. La puntuación valora el trabajo documentado del equipo y debe ajustarse si dispongo de evidencias adicionales de mi contribución individual.

---

## 2. Coevaluación conjunta · Las Guerreras

**Trabajo revisado de (persona o equipo):** Las Guerreras – AgroVisión IA  
**Revisado por (yo):** Montse, Elena, Cande y Marisol (revisión conjunta del propio equipo; si el docente asigna otro equipo, esta parte debe sustituirse por la review correspondiente).

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| **Entregable (nómbralo)** | **¿Está y se entiende?** | **Comentario breve** |
| --- | --- | --- |
| `03_modelos.ipynb` | ✔ | Incluye auditoría y división de datos, comparación de Regresión Logística, Random Forest, SVM y MLPClassifier, validación cruzada y selección de Regresión Logística. |
| `04_evaluacion.ipynb` | ✔ | Incluye evaluación en validación, informe por clase, matriz de confusión, análisis de errores y curvas ROC y precisión-recall. |
| Análisis de subgrupos y mitigación del desequilibrio | ✔ | Se informa el rendimiento por enfermedad. Se prueba `class_weight="balanced"` y se compara: el F1 macro baja de 0,9334 a 0,9302 y la exactitud de 0,9461 a 0,9444; se justifica mantener el modelo de referencia. |
| Demostrador, pruebas automatizadas y vídeo | — | No se aportan en los dos notebooks revisados; comprobar su existencia en el repositorio antes de cerrar la entrega. |
| Registro de riesgos, RGPD / AI Act, model card y memoria PDF | — | No se acreditan en los dos notebooks revisados; falta verificar la documentación complementaria. |

**Puntuación (1–4) de quien revisa:**

| **Criterio** | **Puntuación** | **Comentario breve** |
| --- | --- | --- |
| Corrección técnica | 3 | Buen flujo de modelado y evaluación; queda documentada una limitación en la separación por `leaf_id` para imágenes sin identificador fiable. |
| Reproducibilidad | 2 | Hay semillas fijadas y uso de características guardadas; falta acreditar con estos archivos la reproducción integral desde un entorno limpio, las dependencias versionadas y una prueba por otra persona. |
| Análisis y comunicación al cliente | 3 | Se interpretan métricas globales y por clase, se identifican Early blight y Target Spot como clases difíciles y se explica el resultado de la mitigación. |
| IA responsable | 2 | Se consideran desequilibrio, fugas y limitaciones, pero no aparece en estos cuadernos un registro de riesgos cerrado ni una clasificación RGPD / AI Act justificada. |

- **Lo que está muy bien:** La comparación de varios algoritmos está respaldada por validación cruzada por grupos. La evaluación distingue train, validación y test, analiza errores por enfermedad y mide una posible mitigación en vez de asumir que funciona.
- **Lo que yo cambiaría, y por qué:** Completaría y enlazaría las evidencias de riesgos, RGPD / AI Act, model card, memoria, demostrador, pruebas `pytest`, vídeo plan B y guía de instalación. También dejaría explícita la limitación de las imágenes sin `leaf_id` y evitaría afirmar que la separación por hojas es completa cuando no puede garantizarse para todos los registros.


