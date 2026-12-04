# Model card · AgroVisión IA – Regresión Logística

> Proyecto de clasificación de enfermedades en hojas de tomate mediante Inteligencia Artificial. Equipo: Las Guerreras. Esta ficha recoge únicamente información documentada del proyecto; los datos no disponibles se dejan en blanco.

## 1. Detalles del modelo

| Campo | Contenido |
|---|---|
| Nombre y versión | AgroVisión IA – Regresión Logística · Versión: |
| Equipo / responsables | Las Guerreras: Montse, Cande, Marisol y Elena |
| Fecha de entrenamiento y enlace al repositorio | 03/12/2026 · https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS |
| Tipo de modelo y librería (con versión) | Clasificador de Regresión Logística sobre características de imágenes extraídas con MobileNetV2 · scikit-learn 1.6.1 |
| Hiperparámetros principales | `C=1.0`; `max_iter=2000`; `solver="lbfgs"` |
| Semilla y cómo reproducirlo | Semilla: `42`. Pasos completos de reproducción: |
| Licencia del modelo y del código | |

**Entorno registrado:** Python 3.13.16 · NumPy 2.4.6 · Pandas 2.2.3 · scikit-learn 1.6.1.

## 2. Uso previsto

- **Uso principal:** clasificación de imágenes de hojas de tomate en 10 clases, para identificar hojas sanas o con alguna de las enfermedades contempladas en el conjunto de datos.
- **Usuarios previstos:** agricultores y personal técnico agrícola.
- **Decisión que apoya (y cuál sigue siendo humana):** orientar la identificación inicial y la revisión de hojas. La valoración agronómica y cualquier decisión posterior siguen correspondiendo a una persona.
- **Usos fuera de alcance / no permitidos:** utilizar la predicción como diagnóstico definitivo o como única base para decidir tratamientos o actuaciones sobre los cultivos.

## 3. Datos

| | Entrenamiento | Validación | Test |
|---|---|---|---|
| Fuente y licencia | PlantVillage · Licencia: | PlantVillage · Licencia: | PlantVillage · Licencia: |
| Periodo / tamaño | 11.612 imágenes | 2.914 imágenes | 3.634 imágenes |
| Cómo se partió | Partición documentada por `leaf_id`; semilla 42 | Partición documentada por `leaf_id`; semilla 42 | Conjunto independiente reservado; separación documentada por `leaf_id` |

- **Total documentado:** 18.160 imágenes de hojas de tomate, distribuidas en 10 clases.
- **Representación utilizada:** 1.280 características por imagen extraídas mediante MobileNetV2.
- **Entrenamiento del candidato final:** la documentación indica que se entrenó con TRAIN + VALIDACIÓN (14.526 imágenes) y se evaluó con TEST (3.634 imágenes).
- **Sesgos de muestreo conocidos y qué falta en los datos:** el conjunto documentado corresponde a imágenes de PlantVillage. No consta una evaluación suficiente de representatividad frente a fotografías tomadas en distintas explotaciones, dispositivos, iluminaciones, fondos o condiciones reales de campo. La generalización a esas condiciones no está demostrada.
- **Datos personales:**

## 4. Factores relevantes

Las condiciones de captura pueden influir en el rendimiento: iluminación, fondo, dispositivo/cámara, calidad y encuadre de la fotografía, estado de la hoja y condiciones de cultivo. No consta una medición del rendimiento separada por estos factores.

En la validación cruzada agrupada se utilizó `StratifiedGroupKFold` con 5 folds y se registró que no había grupos compartidos entre entrenamiento y validación. Queda pendiente confirmar que `leaf_id` identifica de forma consistente hojas físicas reales y que no hay identificadores sustitutos o incompletos.

## 5. Métricas

| Métrica | Baseline | Modelo | Comentario (¿mejora relevante para el negocio?) |
|---|---:|---:|---|
| F1-macro | 0,0442 en validación | 0,9270 en TEST | El baseline y el resultado de TEST no proceden de una evaluación equivalente. En validación, el candidato obtuvo F1-macro 0,9334. |
| Reducción del tiempo de detección | | | Objetivo acordado: reducción del 30 % frente a la inspección visual manual. Resultado medido: |

**Resultados registrados en TEST (3.634 imágenes):**

- Accuracy: **0,9428 (94,28 %)**
- Precision macro: **0,9252 (92,52 %)**
- Recall macro: **0,9303 (93,03 %)**
- F1-macro: **0,9270 (92,70 %)**

**Validación cruzada:** `StratifiedGroupKFold`, 5 folds; F1-macro medio **0,9257** y desviación estándar **0,0061**. Esta variación corresponde a la validación cruzada, no a un intervalo de confianza calculado sobre TEST.

**Incertidumbre:** intervalo de confianza del 95 % para las métricas de TEST:

## 6. Rendimiento por subgrupos

| Subgrupo | n | Métrica | Diferencia con el global | ¿Es aceptable? |
|---|---:|---|---|---|
| | | | | |

No se dispone aquí de resultados documentados de rendimiento por subgrupos que permitan completar esta tabla.

## 7. Análisis ético y de riesgos

- **Clasificación AI Act / RGPD:**
- **Riesgos principales y mitigaciones aplicadas (con su evaluación):**
- **Supervisión humana:** la predicción debe servir como apoyo y ser revisada por agricultores o personal técnico; no sustituye el criterio agronómico.
- **Transparencia hacia el usuario:** informar de que el sistema ofrece una clasificación automática orientativa y de que puede equivocarse.

## 8. Limitaciones y recomendaciones

- **Cuándo no fiarse del modelo:** ante fotografías muy diferentes de las imágenes utilizadas, condiciones de iluminación o captura no representadas, hojas dañadas o casos atípicos. El rendimiento fuera del conjunto PlantVillage no está demostrado.
- **Recomendaciones para quien lo use:** considerar la predicción como orientación inicial; revisar visualmente la hoja y solicitar valoración técnica antes de tomar decisiones agronómicas.
- **Qué habría que hacer antes de un despliegue real:** evaluar con fotografías reales y variadas de campo, comprobar el rendimiento por condiciones y subgrupos, completar la revisión de `leaf_id`, establecer supervisión y monitorización, y documentar las pruebas y riesgos.

## 9. Contacto y mantenimiento

Responsable: Las Guerreras (Montse, Cande, Marisol y Elena) · ¿Cada cuánto se reevalúa?:

