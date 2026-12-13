# Sprint 17 · Preguntas del tribunal y respuestas preparadas

**Proyecto:** AgroVisión IA · Las Guerreras  
**Finalidad:** documento de apoyo para preparar la defensa en equipo.  
**Estado:** borrador para revisión conjunta; no sustituye la presentación ni el guion de defensa.

## 1. ¿De dónde proceden las imágenes y cómo se distribuyeron?
**Responsable: Marisol**

Las imágenes proceden del conjunto PlantVillage. El proyecto trabaja con 18.160 imágenes de hojas de tomate, distribuidas en diez clases:
- Entrenamiento: 11.612 imágenes.
- Validación: 2.914 imágenes.
- Test: 3.634 imágenes.

Los conjuntos se utilizaron para entrenar, comparar alternativas y evaluar el modelo final con imágenes reservadas.

## 2. ¿Qué es MobileNetV2 y por qué la utilizasteis?
**Responsable: Cande**

MobileNetV2 es una arquitectura de red neuronal convolucional que utilizamos como extractor de características visuales. Cada imagen se transforma en un vector de 1.280 características. Después utilizamos esas características para entrenar distintos clasificadores. MobileNetV2 no se entrenó desde cero ni es el clasificador final del proyecto.

## 3. ¿Por qué elegisteis Regresión Logística como modelo final?
**Responsable: Cande**

Comparamos cuatro clasificadores mediante validación cruzada agrupada de cinco particiones. La Regresión Logística obtuvo un F1 macro medio de 0,9257 y tardó 33,15 segundos. MLPClassifier obtuvo 0,9243 y tardó 105,36 segundos. La diferencia de rendimiento era pequeña, pero la Regresión Logística ofreció un resultado ligeramente superior y un menor coste computacional. Por eso la seleccionamos como candidata final.

## 4. ¿Qué significan los resultados de accuracy del 94,28 % y F1 macro del 92,70 %?
**Responsable: Cande**

La accuracy indica la proporción total de imágenes clasificadas correctamente: un 94,28 % en el conjunto de test. El F1 macro calcula el F1 de cada clase y después obtiene la media dando el mismo peso a las diez clases. El resultado fue del 92,70 %. Las dos métricas se complementan: la primera ofrece una visión global y la segunda permite valorar el comportamiento entre las distintas clases.

## 5. ¿Por qué hay enfermedades que se reconocen peor que otras?
**Responsable: Elena**

El rendimiento no es igual en todas las clases. En test, Early blight obtuvo un recall del 74,42 %, mientras que Tomato mosaic virus alcanzó el 98,48 %. Esto indica que el modelo tiene más dificultades para detectar algunas categorías. Puede influir la similitud visual entre enfermedades, la distribución de imágenes y las condiciones en las que se capturaron. Por eso es importante revisar las métricas por clase y no quedarse únicamente con la accuracy global.

## 6. ¿Cómo explicáis las predicciones del modelo?
**Responsable: Cande**

Utilizamos dos análisis complementarios: la importancia por permutación de las características extraídas por MobileNetV2 y el análisis de sensibilidad por oclusión. Estos métodos ayudan a estudiar qué características influyen en el comportamiento del modelo y cómo cambia su respuesta al ocultar partes de la imagen. Tienen limitaciones: no demuestran causalidad ni identifican por sí solos una lesión concreta. No utilizamos SHAP ni Grad-CAM.

## 7. ¿Funcionaría igual con fotografías reales tomadas en el campo?
**Responsable: Elena**

Todavía no podemos asegurarlo. La evaluación se realizó con particiones del conjunto PlantVillage, pero no se ha acreditado una validación externa con fotografías nuevas de explotaciones agrícolas. Las condiciones reales pueden incluir distintas iluminaciones, fondos, cámaras y variedades. Antes de utilizarlo en producción sería necesario realizar un piloto con fotografías de campo etiquetadas por personal experto.

## 8. ¿Qué ocurre si alguien introduce una fotografía de otra planta o de una enfermedad que no está entre las diez clases?
**Responsable: Marisol**

El modelo está preparado para clasificar entre las diez clases conocidas. No tenemos acreditado un detector fiable de imágenes desconocidas o fuera de distribución. Por tanto, podría asignar una de las diez categorías aunque la imagen no corresponda a ninguna. Es una limitación importante y no debemos interpretar esa predicción como un diagnóstico válido.

## 9. ¿Qué riesgos éticos habéis identificado y cómo proponéis reducirlos?
**Responsable: Elena**

En el registro de riesgos del Sprint 16 identificamos cinco riesgos principales:
1. Falta de generalización a fotografías reales de campo.
2. Diferencias de rendimiento entre clases.
3. Confusiones entre enfermedades o estados de las hojas.
4. Clasificación forzada de imágenes desconocidas o no válidas.
5. Necesidad de completar la trazabilidad de la licencia y atribución de los datos.

Los cinco riesgos permanecen abiertos en el registro. Como medidas, proponemos ampliar las pruebas con imágenes de campo, revisar las métricas por clase, mantener la supervisión humana, advertir de las limitaciones y desarrollar controles para detectar imágenes desconocidas. El sistema debe utilizarse como apoyo orientativo, nunca como diagnóstico definitivo ni para prescribir tratamientos.

## 10. ¿Qué mejoraríais en una siguiente versión?
**Responsable: Marisol**

Priorizaríamos tres líneas de trabajo:
1. Incorporar fotografías reales de campo, variadas y etiquetadas por especialistas, para comprobar la generalización.
2. Mejorar la detección de imágenes desconocidas y estudiar mecanismos de abstención para evitar predicciones engañosas.
3. Analizar las clases con más errores y revisar el rendimiento bajo diferentes condiciones de captura.

El objetivo sería conseguir un sistema más robusto y fiable antes de plantear un uso real.

---

## Recomendaciones para responder al tribunal

- Responder primero a lo que pregunta el tribunal, sin desviarse.
- Explicar los conceptos con palabras propias.
- Utilizar las cifras exactas de los experimentos.
- No afirmar que el modelo está validado en campo.
- No confundir MobileNetV2 con el clasificador final.
- No presentar los riesgos abiertos como riesgos ya resueltos.
- Si no se conoce una respuesta, reconocerlo y explicar qué comprobación sería necesaria.

## Mensaje clave del proyecto

AgroVisión IA es un prototipo de clasificación orientativa de imágenes de hojas de tomate. Ha obtenido buenos resultados en el conjunto de test, pero necesita validación externa y controles adicionales antes de cualquier uso profesional.

---

**Nota para el equipo:** revisad conjuntamente las respuestas y sus responsables antes de la defensa. Las asignaciones son una propuesta de preparación y no impiden que cualquier integrante pueda responder preguntas sobre el proyecto completo.
