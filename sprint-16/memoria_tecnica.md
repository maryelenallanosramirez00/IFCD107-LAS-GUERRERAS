# Memoria técnica · AgroVisión IA
## Clasificación de enfermedades en hojas de tomate mediante Inteligencia Artificial

**Equipo:** Las Guerreras (Montse, Cande, Marisol y Elena)  
**Brief:** 2 · Cultivos  
**Curso:** IFCD107 · Especialista en Inteligencia Artificial  
**Fecha:** 10/12/2026  
**Enlace al repositorio:** https://github.com/maryelenallanosramirez00/IFCD107-LAS-GUERRERAS

---

## 0. Resumen ejecutivo (½–1 página) · *R1, R10*

- **Problema y decisión del cliente:** El proyecto aborda la identificación de hojas de tomate sanas o afectadas por alguna de las enfermedades incluidas en el conjunto de datos. La herramienta pretende ayudar a agricultores y personal técnico agrícola a reconocer posibles enfermedades y orientar una revisión posterior. La decisión final sobre el diagnóstico y las actuaciones corresponde a una persona.
- **Qué hicimos:** Desarrollamos un sistema de clasificación de imágenes en 10 clases. Utilizamos MobileNetV2 para extraer 1.280 características por imagen y comparamos clasificadores, seleccionando Regresión Logística como modelo candidato.
- **Resultado:** En la evaluación registrada para el conjunto TEST se obtuvo accuracy de 0,9428 (94,28 %), precision macro de 0,9252 (92,52 %), recall macro de 0,9303 (93,03 %) y F1 macro de 0,9270 (92,70 %). En validación cruzada agrupada, la Regresión Logística obtuvo F1 macro medio de 0,9257 ± 0,0061. El baseline DummyClassifier obtuvo F1 macro de 0,0442 y accuracy de 0,2834 en validación. La comparación del baseline no es perfectamente equivalente porque se utilizó una partición distinta.
- **Recomendación y límites:** El modelo puede utilizarse como apoyo experimental para clasificar imágenes similares a las del conjunto de datos, siempre con revisión humana. No debe utilizarse como diagnóstico definitivo ni extrapolarse sin validación a fotografías tomadas en condiciones distintas. La reducción del 30 % del tiempo de detección es el objetivo de negocio acordado, pero no consta una medición que demuestre que se haya alcanzado.

## 1. Problema y valor de negocio (1 página) · *R1 · criterio A*

- **Contexto y pregunta de negocio:** ¿Podemos identificar automáticamente si una hoja de tomate está sana o presenta alguna de las enfermedades contempladas en el conjunto de datos?
- **Decisión que apoya y quién la toma:** La clasificación puede ayudar a agricultores y personal técnico agrícola a identificar posibles enfermedades y decidir qué hojas requieren una revisión más detallada. La decisión agronómica final la toma una persona.
- **Métrica de negocio:** reducir un 30 % el tiempo de detección de enfermedades respecto a la inspección visual manual.
- **Métrica técnica:** F1-macro, porque permite valorar el rendimiento del clasificador en las 10 clases y no solo en la clase mayoritaria.
- **Baseline:** DummyClassifier que predice siempre la clase mayoritaria: F1-macro = 0,0442 y accuracy = 0,2834 en validación.
- **Umbral de éxito acordado:** F1-macro ≥ 0,80 y reducción del tiempo de detección ≥ 30 %.
- **Valor esperado:** agilizar la identificación inicial y orientar la revisión de hojas. La cuantificación económica o el ahorro real de tiempo: ______
- **Supuestos utilizados para estimar el valor:** ______

## 2. Datos y análisis exploratorio (2 páginas) · *R2 · criterio B*

- **Fuente de datos:** PlantVillage.
- **Contenido:** imágenes de hojas de tomate clasificadas en 10 clases.
- **Tamaño indicado en la documentación del proyecto:** 18.160 imágenes.
- **Partición documentada:** 11.612 imágenes de entrenamiento, 2.914 de validación y 3.634 de test. La separación se realizó por `leaf_id`.
- **Representación de las imágenes:** 1.280 características por imagen extraídas mediante MobileNetV2.
- **Periodo de recopilación de las imágenes:** ______
- **Licencia y condiciones de reutilización de PlantVillage:** ______
- **Linaje completo de los datos y transformaciones:** ______
- **Calidad del dato:** ______
- **Defectos detectados, causas y tratamiento:** ______
- **Sesgos de muestreo y limitaciones:** el conjunto utilizado contiene imágenes de hojas de tomate organizadas en 10 clases. No consta aquí una comprobación suficiente de representatividad respecto a fotografías reales tomadas en distintas explotaciones, dispositivos, iluminaciones, fondos o fases de enfermedad. La validez fuera de las condiciones del conjunto de datos debe considerarse pendiente.
- **Comprobación de grupos:** en la validación cruzada con `StratifiedGroupKFold` de 5 particiones se registró que no había grupos compartidos entre entrenamiento y validación en los folds. Sigue pendiente verificar que `leaf_id` identifica de forma consistente hojas físicas reales y que no existen identificadores sustitutos o incompletos.
- **Figuras del análisis exploratorio (EDA), títulos-conclusión y explicación:** ______

## 3. Metodología (1 página) · *R3*

- **Partición:** entrenamiento: 11.612 imágenes; validación: 2.914 imágenes; test independiente: 3.634 imágenes. La separación se documentó por `leaf_id`.
- **Representación:** características de 1.280 dimensiones extraídas con MobileNetV2.
- **Semilla:** 42.
- **Validación cruzada:** `StratifiedGroupKFold`, 5 folds, aplicada a la unión de entrenamiento y validación (14.526 imágenes). El conjunto TEST permaneció separado durante la selección del modelo.
- **Baseline:** `DummyClassifier` de clase mayoritaria. Sus resultados proceden de una partición diferente (11.513 imágenes de entrenamiento y 3.013 de validación), por lo que la comparación es orientativa y no perfectamente equivalente.
- **Métrica principal de selección:** F1-macro. También se registraron accuracy, precision macro y recall macro.
- **Registro de experimentos:** ______
- **Enlace al registro `experimentos/registro.csv` o `sprint-15/registro.csv`:** ______
- **Justificación anti-fuga:** se mantuvo el conjunto TEST fuera de la comparación de modelos y se utilizó validación cruzada agrupada. La garantía depende de que los identificadores `leaf_id` sean correctos y consistentes; esta limitación está documentada.

## 4. Modelado y experimentos (2–3 páginas) · *R3, R4 · criterio C*

- **Representación visual:** MobileNetV2, utilizada para extraer 1.280 características por imagen.
- **Modelos comparados:** DummyClassifier (baseline), Regresión Logística, Random Forest, SVM (RBF) y MLPClassifier.
- **Modelo candidato seleccionado:** Regresión Logística.
- **Parámetros documentados del candidato:** `C=1.0`, `max_iter=2000`, `solver="lbfgs"`.
- **Semilla:** 42.

### Comparación mediante validación cruzada agrupada

| Modelo | F1-macro medio (5 folds) | Desviación F1 | Tiempo total de CV |
|---|---:|---:|---:|
| Regresión Logística | 0,9257 | 0,0061 | 31,87 s |
| MLPClassifier | 0,9243 | 0,0055 | 104,48 s |
| SVM (RBF) | 0,9064 | 0,0066 | 496,90 s |
| Random Forest | 0,7441 | 0,0068 | 271,48 s |
| DummyClassifier | — | — | — |

El baseline obtuvo F1-macro de 0,0442 en validación, pero no consta una validación cruzada agrupada equivalente para este modelo. Por ello no se incluye una media de CV comparable.

- **Resultados de validación de los modelos:** Regresión Logística: F1-macro 0,9334; MLPClassifier: 0,9287; SVM: 0,9150; Random Forest: 0,7537.
- **Justificación de la elección:** Regresión Logística obtuvo el F1-macro medio más alto en la validación cruzada (0,9257) y el menor tiempo total de CV (31,87 segundos). MLPClassifier quedó muy cerca (0,9243), pero necesitó 104,48 segundos. SVM fue más lento y obtuvo menor F1-macro. Random Forest presentó el resultado más bajo.
- **Coste/beneficio:** la Regresión Logística ofrece el mejor equilibrio documentado entre rendimiento y tiempo de ejecución de los modelos comparados.
- **Explicabilidad:** la Regresión Logística ofrece una interpretación más directa de su clasificador que MLPClassifier y SVM; sin embargo, las características profundas extraídas por MobileNetV2 limitan la interpretación directa de los patrones visuales.
- **Fugas detectadas y tratamiento:** se documentó la comprobación de grupos en los folds, con cero grupos compartidos. La verificación de la correspondencia real de `leaf_id` y la revisión de posibles identificadores incompletos queda pendiente.

## 5. Evaluación y resultados (2–3 páginas) · *R5 · criterio D*

La documentación de Sprint 15 registra una evaluación final del modelo candidato sobre el conjunto TEST reservado, formado por 3.634 imágenes. Esta memoria recoge los resultados ya registrados; no se ha realizado una nueva evaluación.

### Resultados registrados en TEST

| Métrica | Resultado |
|---|---:|
| Accuracy | 0,9428 (94,28 %) |
| Precision macro | 0,9252 (92,52 %) |
| Recall macro | 0,9303 (93,03 %) |
| F1 macro | 0,9270 (92,70 %) |
| Imágenes de test | 3.634 |

- **Modelo evaluado:** Regresión Logística, con características MobileNetV2.
- **Tiempo de entrenamiento consignado en `metadatos.json`:** 4,7795 segundos. En otra justificación aparece 10,72 segundos; debe confirmarse cuál corresponde al registro definitivo. No se unifican ambos valores sin verificación.
- **Incertidumbre de las métricas de TEST (intervalos de confianza):** ______
- **Visualizaciones disponibles en el cuaderno de evaluación:** matriz de confusión, curvas ROC, curvas precision-recall, resultados por clase y análisis de errores.
- **Descripción y conclusiones de las figuras:** ______
- **Análisis de errores y ejemplos individuales de imágenes mal clasificadas:** ______
- **Clases con mayor dificultad observadas en los resultados de validación del cuaderno:** Early blight (F1 = 0,8301) y Target Spot (F1 = 0,8844). Estos valores son de validación, no deben presentarse como métricas de TEST.
- **Generalización a fotografías reales, otros periodos o condiciones de captura:** ______

## 6. IA responsable (2 páginas) · *R6 · criterio E*

- **Checklist ético actualizado:** ______
- **Registro de riesgos y riesgos altos:** ______
- **Sesgos por subgrupos, métricas y hallazgos:** ______
- **Mitigaciones aplicadas y evaluación de su eficacia:** ______
- **Clasificación RGPD / AI Act y justificación:** ______
- **Limitaciones:** el rendimiento medido sobre el conjunto de imágenes disponible no demuestra por sí solo un rendimiento equivalente en fotografías reales tomadas en condiciones diferentes.
- **Usos no permitidos:** no utilizar la predicción como diagnóstico agronómico definitivo ni como única base para decidir tratamientos o actuaciones sobre los cultivos.
- **Supervisión humana:** las predicciones deben ser revisadas por agricultores o personal técnico agrícola antes de tomar decisiones.

## 7. Demostrador y reproducibilidad (1 página) · *R7, R8 · criterio F*

- **Qué hace el demostrador:** ______
- **Tecnología utilizada y arquitectura:** ______
- **Captura de pantalla del demostrador:** ______
- **Manejo de errores del usuario:** ______
- **Pasos para reproducir el proyecto según el README:** ______
- **Versiones registradas en `metadatos.json`:**
  - Python: 3.13.16
  - NumPy: 2.4.6
  - Pandas: 2.2.3
  - scikit-learn: 1.6.1
- **Versión de MobileNetV2 / torchvision y demás dependencias:** ______
- **Archivo `requirements.txt` y estado de reproducibilidad fuera de Colab:** ______
- **Pruebas realizadas y resultados:** ______
- **Plan B:** ______
- **Limitaciones técnicas:** ______

## 8. Gestión del proyecto (½–1 página) · *R9, R11 · criterio G*

- **Equipo:** Las Guerreras: Montse, Cande, Marisol y Elena.
- **Metodología de trabajo:** ______
- **Roles y rotación de responsabilidades:** ______
- **Backlog y sprints (objetivo y resultado de cada sprint):** ______
- **Mejoras entre retrospectivas (acción → efecto):** ______
- **Reparto de trabajo:** ______
- **Evidencias (commits, tablero, actas y retrospectivas):** ______
- **Defensa con todos los integrantes (Sprint 17):** ______

## 9. Conclusiones y recomendaciones (1 página) · *criterio H*

- **Recomendación al cliente:** utilizar AgroVisión IA como herramienta experimental de apoyo a la identificación inicial de enfermedades en hojas de tomate, con revisión humana de los resultados.
- **Acciones concretas y priorizadas:** ______
- **Qué no debe hacerse con el modelo:** no considerarlo un diagnóstico definitivo, no utilizarlo como única base para aplicar tratamientos y no asumir que mantiene el mismo rendimiento en cualquier variedad, explotación, cámara, iluminación o condición de captura.
- **Límites del estudio:** el sistema se ha desarrollado y evaluado con un conjunto de imágenes de PlantVillage de 10 clases. La generalización a fotografías reales y condiciones externas no queda demostrada con los resultados disponibles. También queda pendiente confirmar la consistencia de los identificadores `leaf_id`.
- **Trabajo futuro:** ______

## Referencias y licencias

- Conjunto de datos PlantVillage: referencia bibliográfica, año, URL y licencia: ______
- MobileNetV2: referencia y documentación de la arquitectura: ______
- scikit-learn: versión 1.6.1.
- Python: versión 3.13.16.
- NumPy: versión 2.4.6.
- Pandas: versión 2.2.3.
- Otras librerías, artículos y documentación consultada: ______

## Anexos

A. Ficha de proyecto: ______  
B. Plan de datos y licencias: ______  
C. Registro de experimentos: ______  
D. Model card: ______  
E. Registro de riesgos éticos: ______  
F. Capturas del tablero y retrospectivas: ______  
G. Enlace al repositorio y etiqueta `v1.0-entrega`: ______

---

## Mapa de requisitos

| Requisito | Dónde se demuestra | Estado |
|---|---|---|
| R1 Problema y métricas | §1 | Parcial: objetivo y métricas documentados; falta cuantificar el valor real |
| R2 Datos con fuente y licencia, EDA | §2 | Parcial: fuente, tamaño y partición; faltan licencia y evidencias EDA |
| R3 Baseline + ≥ 3 modelos, validación sin fuga | §3, §4 | Parcial: modelos y CV documentados; falta cerrar comprobación de `leaf_id` |
| R4 Modelo neuronal o LLM/RAG | §4 | Parcial: MobileNetV2 como extractor de características |
| R5 Evaluación con visualizaciones | §5 | Parcial: métricas TEST registradas; incertidumbre y explicación de figuras pendientes |
| R6 IA responsable (checklist, sesgos, riesgo) | §6 | Pendiente de completar con evidencias |
| R7 Demostrador ejecutable | §7 | ______ |
| R8 Repositorio reproducible | §7 y README | Parcial: versiones registradas; dependencias y reproducción pendientes |
| R9 Evidencia Scrum | §8 y anexo F | ______ |
| R10 Memoria de 10–15 páginas | este documento | En elaboración |
| R11 Defensa con todos los integrantes | Sprint 17 | ______ |

## Presupuesto de páginas

Resumen 1 · Problema 1 · Datos 2 · Metodología 1 · Modelado 2 · Evaluación 2 · IA responsable 2 · Demostrador 1 · Gestión 0,5 · Conclusiones 1 = **13,5 páginas** (orientativo).

## Lista de comprobación de calidad

- [ ] Cada figura tiene título-conclusión, ejes con nombre y se cita en el texto.
- [ ] Las cifras coinciden con el README, el registro de experimentos y la presentación.
- [ ] Cada afirmación importante tiene evidencia (tabla, figura o referencia).
- [ ] Sin párrafos genéricos sobre «qué es la IA»: solo lo necesario para entender el proyecto.
- [ ] Revisada por una persona que no la escribió.
