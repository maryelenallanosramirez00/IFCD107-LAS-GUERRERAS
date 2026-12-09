# Model card · AgroVisión IA – Regresión Logística

> Ficha de uso y limitaciones del modelo. Debe mantenerse coherente con la memoria técnica y con el aviso del demostrador.

## 1. Detalles del modelo

| Campo | Información |
|---|---|
| Nombre y versión | AgroVisión IA · Regresión Logística · candidato seleccionado en Sprint 15, verificado en Sprint 16. |
| Equipo | Las Guerreras: Montse, Cande, Marisol y Elena. |
| Artefacto evaluado | `sprint-15/modelo_candidato.joblib`, descargado desde el repositorio y cargado en `sprint-16/04_evaluacion_generado.ipynb`. |
| Arquitectura | Pipeline `StandardScaler` + `LogisticRegression`. MobileNetV2 extrae previamente 1.280 características por imagen; la Regresión Logística no recibe directamente los píxeles. |
| Hiperparámetros | `C=1.0`, `solver="lbfgs"`, `max_iter=2000`, `random_state=42`, `class_weight=None`; escalado `StandardScaler()`. |
| Entorno de evaluación | Python 3.13.16, NumPy 2.4.6, Pandas 2.2.3 y scikit-learn 1.6.1, según los metadatos cargados en el cuaderno. Semilla 42. |
| Reproducción | Usar `sprint-15/datos/caracteristicas_agrovision.npz` y el modelo guardado. El cuaderno de Sprint 16 carga el artefacto y predice sobre TEST sin volver a entrenarlo. |
| Licencia | El dataset se documenta bajo CC BY-SA 3.0. No consta una licencia explícita independiente para el modelo o el código en la documentación revisada. |

## 2. Uso previsto

- **Uso principal:** clasificar imágenes de hojas de tomate en diez clases: nueve categorías de enfermedad y una clase de hoja sana.
- **Usuarios previstos:** equipo desarrollador y alumnado para demostración y evaluación experimental; agricultores y personal técnico agrícola son usuarios potenciales, no usuarios de un despliegue validado.
- **Decisión que apoya:** orientar una primera revisión y priorizar hojas que requieren comprobación. El diagnóstico definitivo, los tratamientos y cualquier intervención siguen siendo decisiones humanas.
- **Fuera de alcance:** diagnóstico agronómico definitivo, prescripción automática de tratamientos, sustitución de personal experto, otros cultivos, otras especies o enfermedades que no estén entre las diez clases.

## 3. Datos

| Conjunto | Imágenes | Uso |
|---|---:|---|
| TRAIN | 11.612 | Entrenamiento de los clasificadores. |
| VALIDACIÓN | 2.914 | Comparación, análisis de errores y explicabilidad. |
| TEST | 3.634 | Evaluación final del modelo guardado. |
| **Total** | **18.160** | Diez clases de hojas de tomate. |

- **Fuente/licencia:** subconjunto de PlantVillage; licencia indicada en el proyecto: CC BY-SA 3.0. Conservar atribución y respetar las condiciones de compartir bajo la misma licencia cuando sean aplicables.
- **Representación:** 1.280 características por imagen extraídas mediante MobileNetV2.
- **Distribución desigual:** en VALIDACIÓN, Tomato Yellow Leaf Curl Virus cuenta con 848 imágenes y Tomato mosaic virus con 61.
- **Auditoría de metadatos:** CSV con 18.160 registros y 11 columnas. Todas las imágenes auditadas son `color` y `Tomato`. No hay variables de procedencia geográfica, dispositivo o iluminación/captura.
- **Trazabilidad de hojas:** 11.411 registros tienen correspondencia en `leaf-map` y 6.749 no. Para estos últimos se generaron 6.735 IDs `fallback_`; 6.721 aparecen una vez y 14 IDs agrupan dos imágenes. La marca `posible_fuga` aparece en 10 registros de TRAIN y ninguno de TEST. Estos controles no demuestran que todos los IDs alternativos correspondan a hojas físicas únicas.
- **Datos personales:** no se identifican datos personales en las imágenes de hojas ni en las columnas auditadas. Revisar metadatos si se incorporan nuevas imágenes.

## 4. Factores relevantes

El rendimiento puede variar según la clase, el desequilibrio de ejemplos, la iluminación, sombras, fondo, cámara, enfoque, resolución, encuadre, variedad, fase o gravedad de la enfermedad y condiciones reales de campo. No se dispone de métricas separadas por dispositivo, iluminación, variedad, explotación o procedencia.

## 5. Métricas

**Validación cruzada agrupada de cinco folds (TEST excluido):**

| Modelo | F1 macro medio | Desv. estándar | Tiempo |
|---|---:|---:|---:|
| Baseline (clase mayoritaria) | 0,0453 | 0,0002 | 0,17 s |
| Regresión Logística | **0,9257** | 0,0061 | **27,55 s** |
| MLPClassifier | 0,9244 | 0,0055 | 68,86 s |
| SVM | 0,9064 | 0,0066 | 353,84 s |
| Random Forest | 0,7441 | 0,0068 | 223,52 s |

Regresión Logística fue seleccionada por el F1 macro medio más alto y menor tiempo entre los modelos comparados en esa ejecución. Gradient Boosting fue un experimento separado: accuracy 0,8977; F1 macro 0,8582; entrenamiento 4.407,5079 s. No forma parte de la tabla de cinco folds.

**Evaluación final reproducida en TEST (modelo guardado; sin reentrenamiento):**

| Métrica | Resultado |
|---|---:|
| Imágenes | 3.634 |
| Aciertos / errores | 3.426 / 208 |
| Accuracy | 0,942763 (94,2763 %) |
| Precisión macro | 0,925177 (92,5177 %) |
| Recall macro | 0,930304 (93,0304 %) |
| F1 macro | 0,927028 (92,7028 %) |

El cuaderno no localizó `resultados_test_final.csv`; no pudo contrastar el resultado con ese CSV histórico. Tampoco calcula intervalos de confianza ni bootstrap para TEST: las métricas son estimaciones puntuales.

## 6. Rendimiento por clase

**Informe de clasificación sobre TEST:**

| Clase | n | Precisión | Recall | F1 | Errores |
|---|---:|---:|---:|---:|---:|
| Bacterial spot | 436 | 0,9551 | 0,9748 | 0,9648 | 11 |
| Early blight | 215 | 0,8602 | 0,7442 | 0,7980 | 55 |
| Late blight | 372 | 0,9245 | 0,9543 | 0,9392 | 17 |
| Leaf Mold | 172 | 0,9709 | 0,9709 | 0,9709 | 5 |
| Septoria leaf spot | 337 | 0,9192 | 0,9110 | 0,9151 | 30 |
| Spider mites | 320 | 0,9018 | 0,9469 | 0,9238 | 17 |
| Target Spot | 288 | 0,8649 | 0,8889 | 0,8767 | 32 |
| Yellow Leaf Curl Virus | 1.100 | 0,9926 | 0,9791 | 0,9858 | 23 |
| Tomato mosaic virus | 66 | 0,9028 | 0,9848 | 0,9420 | 1 |
| Healthy | 328 | 0,9599 | 0,9482 | 0,9540 | 17 |

Las mayores cantidades de errores en TEST corresponden a Early blight (55), Target Spot (32) y Septoria leaf spot (30). En VALIDACIÓN, Early blight obtuvo F1 0,8301 y Target Spot 0,8844. Estas cifras son de conjuntos distintos y no deben mezclarse.

## 7. Sesgos, riesgos y mitigación

- Las diez clases son categorías de hojas, no subgrupos demográficos. No se pueden medir diferencias por región, variedad, explotación, dispositivo, iluminación o temporada con los metadatos disponibles.
- Se probó `class_weight="balanced"` en VALIDACIÓN: accuracy 0,9444 y F1 macro 0,9302, frente a 0,9461 y 0,9334 del modelo de referencia. No mejoró el resultado y se descartó; no se considera mitigación eficaz.
- Se observaron errores de clasificación y errores con confianza alta en VALIDACIÓN. La confianza del modelo no equivale a una probabilidad calibrada de acierto y no hay un umbral de abstención validado.
- El uso previsto es clasificación de imágenes vegetales como apoyo a la revisión agrícola. No se identifica, por el uso descrito, una decisión sobre personas; la valoración RGPD/AI Act debe revisarse si cambian el uso, los datos o el contexto de despliegue.
- Supervisión humana obligatoria para cualquier diagnóstico o intervención. No usar la predicción como única base para aplicar tratamientos.

## 8. Limitaciones y recomendaciones de uso

No fiarse del modelo con imágenes que no sean hojas de tomate, enfermedades fuera de las diez clases, síntomas mixtos o atípicos, hojas ocultas/deterioradas o fotografías desenfocadas, oscuras, sobreexpuestas o tomadas en condiciones no representadas. PlantVillage no acredita generalización a fotografías de campo.

El objetivo de negocio planteado por el equipo fue reducir un 30 % el tiempo de detección; no se ha medido con usuarios. El umbral técnico de referencia trabajado fue F1 macro ≥ 0,80 y el modelo lo supera en TEST, pero eso no demuestra ahorro de tiempo ni rendimiento en explotaciones reales.

Antes de un despliegue: evaluar con fotografías reales autorizadas y etiquetadas por personal experto; revisar los IDs `fallback_`; estudiar condiciones de captura con metadatos; validar cualquier mecanismo de incertidumbre; medir tiempos con usuarios y mantener supervisión humana.

## 9. Mantenimiento

Equipo responsable: Las Guerreras (Montse, Cande, Marisol y Elena). Revisar la ficha antes de cada nueva versión y después de cambios en datos o modelo. No consta un responsable individual de mantenimiento ni un canal de contacto específico.
