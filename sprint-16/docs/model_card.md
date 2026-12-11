# Model card · AgroVisión IA – Regresión Logística

> Ficha del modelo candidato de AgroVisión IA. Debe mantenerse coherente con la memoria técnica y con el aviso del demostrador.

## 1. Detalles del modelo

| Campo | Contenido |
|---|---|
| Nombre y versión | AgroVisión IA · Regresión Logística · candidato seleccionado en Sprint 15 y evaluado en Sprint 16. Etiqueta formal de versión pendiente. |
| Equipo / responsables | Las Guerreras: Montse, Cande, Marisol y Elena. Desarrollo y evaluación del proyecto realizados en equipo. |
| Fecha de entrenamiento y enlace al repositorio | Entrenamiento final documentado en Sprint 15; evaluación de referencia: 10/12/2026. [Repositorio del proyecto](https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS). |
| Tipo de modelo y librería (con versión) | Pipeline multiclase `StandardScaler` + `LogisticRegression` de scikit-learn 1.6.1. Recibe 1.280 características extraídas previamente por MobileNetV2; no clasifica directamente los píxeles. |
| Hiperparámetros principales | `C=1.0`, `penalty="l2"`, `solver="lbfgs"`, `max_iter=2000`, `random_state=42`, `class_weight=None`; `StandardScaler()` con centrado y escalado. |
| Semilla y cómo reproducirlo | Semilla 42. Entorno documentado: Python 3.11.15, NumPy 2.4.6, Pandas 2.2.3 y scikit-learn 1.6.1. Cargar `sprint-15/datos/caracteristicas_agrovision.npz` y el artefacto `sprint-15/modelo_candidato.joblib`. El cuaderno de Sprint 16 carga el modelo guardado y realiza inferencia; no lo reentrena. Para reproducir el entrenamiento, seguir el cuaderno de Sprint 15 y respetar las particiones. |
| Licencia del modelo y del código | No consta una licencia explícita independiente para el modelo ni para el código del repositorio. La ficha de Hugging Face consultada para PlantVillage declara CC BY-SA 3.0; la licencia de la fuente original queda pendiente de contraste. |

## 2. Uso previsto

- **Uso principal:** clasificar fotografías de hojas de tomate en diez clases: nueve categorías de enfermedad y una clase de hoja sana.
- **Usuarios previstos:** equipo desarrollador y alumnado para demostración y evaluación experimental. Agricultores y personal técnico agrícola son usuarios potenciales, pero no se ha validado un despliegue real.
- **Decisión que apoya (y cuál sigue siendo humana):** orientar una primera revisión de la hoja. La identificación agronómica definitiva y cualquier decisión sobre tratamientos o intervenciones corresponden a una persona experta.
- **Usos fuera de alcance / no permitidos:** diagnóstico definitivo, prescripción automática de tratamientos, sustitución del personal experto, clasificación de otros cultivos o especies, o identificación de enfermedades que no estén entre las diez clases.

## 3. Datos

| | Entrenamiento | Validación | Test |
|---|---|---|---|
| Fuente y licencia | Subconjunto PlantVillage · licencia declarada en la ficha consultada: CC BY-SA 3.0, pendiente de contraste con la fuente original. | Misma fuente y condición de licencia. | Misma fuente y condición de licencia. |
| Periodo / tamaño | 11.612 imágenes. | 2.914 imágenes. | 3.634 imágenes. |
| Cómo se partió | Partición del proyecto con semilla 42 y auditoría de identificadores de hoja (`leaf_id`). | Partición del proyecto con semilla 42; utilizada para comparación y selección. | Conjunto reservado para evaluación. La auditoría encontró limitaciones en la correspondencia de algunos `leaf_id`; no se puede garantizar identidad física de todas las hojas. |

- **Total:** 18.160 imágenes de hojas de tomate, diez clases. Cada imagen se representa mediante 1.280 características extraídas con MobileNetV2.
- **Sesgos de muestreo conocidos y qué falta:** el conjunto procede de PlantVillage. No se ha demostrado que represente fotografías de explotaciones reales ni distintas regiones, variedades, temporadas, dispositivos o condiciones de iluminación. En los metadatos evaluados todas las imágenes figuran como `Tomato` y `color`; faltan variables de procedencia, dispositivo e iluminación.
- **Datos personales:** no se han identificado datos personales en las imágenes de hojas ni en las columnas auditadas. Revisar los metadatos si se incorporan nuevas imágenes.

## 4. Factores relevantes

La clase de enfermedad y el desequilibrio entre clases influyen en el rendimiento. También pueden influir la iluminación, sombras, fondo, cámara, enfoque, resolución, encuadre, variedad, fase o gravedad de la enfermedad y las condiciones reales de campo. No hay metadatos suficientes para medir el rendimiento por dispositivo, iluminación, variedad, explotación o procedencia.

## 5. Métricas

**Métrica técnica principal: F1 macro.** En validación cruzada agrupada de cinco folds, con TEST excluido, el baseline de clase mayoritaria obtuvo F1 macro 0,0453 (desviación estándar 0,0002) y la Regresión Logística 0,9257 (desviación estándar 0,0061). La Regresión Logística fue seleccionada por el mejor F1 macro medio entre los modelos comparados en esa ejecución.

**Evaluación en TEST del artefacto guardado (Sprint 16):**

| Métrica | Resultado | IC 95 % (bootstrap, 300 remuestreos) |
|---|---:|---:|
| Accuracy | 0,9428 | 0,9351–0,9498 |
| Precisión macro | 0,9252 | 0,9146–0,9354 |
| Recall macro | 0,9303 | 0,9209–0,9393 |
| F1 macro | 0,9270 | 0,9172–0,9364 |
| ROC-AUC macro OvR | 0,9969 | 0,9963–0,9975 |

El TEST contiene 3.634 imágenes: 3.426 aciertos y 208 errores. El bootstrap fue estratificado por clase, con semilla 42. El registro histórico de Sprint 15 no contiene AUC; por eso no se compara esa métrica con dicho registro.

**Métrica de negocio:** el objetivo planteado por el equipo fue reducir un 30 % el tiempo de detección. No se ha medido con usuarios, por lo que no hay baseline ni resultado que permitan afirmar que se haya alcanzado.

## 6. Rendimiento por subgrupos

Se presentan resultados por clase real, que es el único subgrupo evaluable con los metadatos disponibles. La métrica es recall por clase; el IC 95 % procede del bootstrap.

| Clase | n | Recall (IC 95 %) | Diferencia frente al recall macro global (0,9303) |
|---|---:|---:|---:|
| Early blight | 215 | 0,7442 (0,6837–0,8000) | −0,1861 |
| Target Spot | 288 | 0,8889 (0,8507–0,9167) | −0,0414 |
| Septoria leaf spot | 337 | 0,9110 (0,8754–0,9436) | −0,0193 |
| Spider mites | 320 | 0,9469 (0,9219–0,9673) | +0,0166 |
| Healthy | 328 | 0,9482 (0,9222–0,9695) | +0,0179 |
| Late blight | 372 | 0,9543 (0,9328–0,9731) | +0,0240 |
| Leaf Mold | 172 | 0,9709 (0,9419–0,9914) | +0,0406 |
| Bacterial spot | 436 | 0,9748 (0,9610–0,9885) | +0,0445 |
| Tomato Yellow Leaf Curl Virus | 1.100 | 0,9791 (0,9718–0,9864) | +0,0488 |
| Tomato mosaic virus | 66 | 0,9848 (0,9466–1,0000) | +0,0545 |

La diferencia se calcula respecto al recall macro global y sirve como referencia descriptiva, no como prueba de igualdad estadística. Early blight presenta el recall más bajo y requiere especial cautela. Tomato mosaic virus tiene una muestra pequeña (n=66), por lo que su estimación es menos estable. No se pueden comparar subgrupos por iluminación, dispositivo, ubicación o variedad.

## 7. Análisis ético y de riesgos

- **Clasificación AI Act / RGPD:** herramienta experimental de clasificación de imágenes vegetales; no se ha realizado una evaluación jurídica formal ni una clasificación regulatoria específica. No se han identificado datos personales en el conjunto auditado. Revisar esta valoración si cambian los datos o el uso.
- **Riesgos principales y mitigaciones:** errores de clasificación, confianza elevada en predicciones incorrectas, desequilibrio entre clases y falta de representatividad de condiciones reales de campo. Se informa del rendimiento por clase y de sus intervalos de confianza; se limita el uso a orientación y se exige revisión humana. No hay un umbral de abstención ni calibración de confianza validados.
- **Supervisión humana:** obligatoria antes de cualquier diagnóstico o intervención. **Transparencia:** comunicar que es un modelo experimental, indicar las diez clases posibles y advertir que una predicción no constituye un diagnóstico definitivo.

## 8. Limitaciones y recomendaciones

- **Cuándo no fiarse:** imágenes que no sean hojas de tomate; enfermedades no incluidas; síntomas mixtos o atípicos; hojas ocultas o muy deterioradas; fotografías desenfocadas, oscuras, sobreexpuestas o tomadas en condiciones distintas de las representadas en PlantVillage. La generalización a fotografías de campo no está demostrada.
- **Recomendaciones:** utilizar la salida como orientación inicial, no como diagnóstico. Comprobar visualmente la hoja y consultar a personal técnico ante dudas. Prestar especial atención a Early blight, clase con menor recall.
- **Antes de un despliegue real:** evaluar con fotografías de campo autorizadas y etiquetadas por personal experto; ampliar los metadatos de captura; revisar las limitaciones de los identificadores `leaf_id`; validar calibración y posibles mecanismos de abstención; medir el tiempo de uso con personas y mantener supervisión humana.

## 9. Contacto y mantenimiento

Responsable colectivo: equipo Las Guerreras (Montse, Cande, Marisol y Elena). Revisar esta ficha antes de publicar una nueva versión y siempre que cambien los datos, el modelo o el uso previsto. No consta un responsable individual de mantenimiento ni un canal de contacto específico.
