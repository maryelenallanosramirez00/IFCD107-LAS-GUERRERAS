# Storytelling · AgroVisión IA · Sprint 17

## 1. Audiencia

La audiencia es el tribunal que debe valorar el trabajo realizado, la solución desarrollada, las evidencias obtenidas y la viabilidad de continuar el proyecto.

El tribunal puede conocer el ámbito agrícola y la inteligencia artificial, pero no necesariamente los detalles técnicos de la arquitectura utilizada. Por ello, la exposición debe explicar los conceptos técnicos con claridad y relacionarlos con el problema que se quiere abordar.

## 2. Necesidad y problema

Los síntomas de distintas enfermedades del tomate pueden presentar semejanzas visuales. Reconocerlos únicamente mediante la observación de una hoja no siempre resulta sencillo.

El proyecto aborda esta necesidad mediante una herramienta que analiza imágenes de hojas de tomate y las clasifica en diez categorías. Su finalidad es ofrecer una primera orientación visual, no sustituir el diagnóstico de profesionales agrónomos.

## 3. Mensaje principal

**AgroVisión IA aplica inteligencia artificial para detectar enfermedades del tomate a través del análisis de sus hojas y clasificar imágenes en diez categorías.**

En la evaluación final, realizada sobre 3.634 imágenes del conjunto de TEST, el modelo seleccionado obtuvo un F1 macro del 92,70 %. Este resultado corresponde al conjunto de datos utilizado y no demuestra por sí solo el mismo rendimiento en fotografías reales tomadas en explotaciones agrícolas.

El siguiente paso es validar la herramienta con imágenes de campo y supervisión técnica.

## 4. Pirámide del mensaje

### Mensaje principal

AgroVisión IA clasifica imágenes de hojas de tomate en diez categorías mediante inteligencia artificial.

### Evidencias

- Conjunto de datos: 18.160 imágenes.
- Distribución: 11.612 imágenes de entrenamiento, 2.914 de validación y 3.634 de TEST.
- Extracción de características mediante MobileNetV2: 1.280 características por imagen.
- Modelo seleccionado: Regresión Logística.
- Resultado final en TEST: accuracy 94,28 %, precisión macro 92,52 %, recall macro 93,03 % y F1 macro 92,70 %.

### Límites y condiciones de uso

- Los datos utilizados proceden de PlantVillage.
- No se ha demostrado que el rendimiento obtenido se mantenga con fotografías reales de explotaciones agrícolas y distintas condiciones de captura.
- El sistema puede confundir categorías y producir clasificaciones incorrectas.
- No debe utilizarse como diagnóstico agronómico definitivo ni para prescribir tratamientos.
- Las puntuaciones mostradas por la interfaz no deben describirse como probabilidades calibradas.
- La herramienta requiere validación adicional antes de plantear su uso en campo.

## 5. Arco narrativo

1. **Situación:** los síntomas visibles en las hojas de tomate pueden confundirse.
2. **Problema:** una interpretación visual equivocada puede dificultar la identificación inicial del problema.
3. **Necesidad:** disponer de una herramienta que ayude a clasificar imágenes de hojas de tomate.
4. **Respuesta:** AgroVisión IA utiliza MobileNetV2 para extraer características visuales y Regresión Logística para clasificar las imágenes en diez categorías.
5. **Evidencia:** el modelo seleccionado obtuvo un F1 macro del 92,70 % en el conjunto de TEST.
6. **Análisis crítico:** el rendimiento no es igual en todas las categorías; Early blight presenta el recall más bajo de las cuatro categorías mostradas en el análisis de la diapositiva 9.
7. **Límites:** el conjunto PlantVillage no representa toda la diversidad de condiciones reales de campo y no se ha acreditado una validación externa con fotografías de explotaciones.
8. **Propuesta:** ampliar los datos, reforzar la categoría con menor rendimiento y validar el sistema en condiciones agrícolas reales, con supervisión profesional.

## 6. Storyboard alineado con la presentación definitiva

| Diapositiva | Función narrativa | Contenido y evidencia |
|---|---|---|
| 1 | Presentar el proyecto y su propósito | AgroVisión IA. Mensaje: inteligencia artificial para detectar enfermedades del tomate a través del análisis de sus hojas. |
| 2 | Exponer el problema | Los síntomas visuales de las hojas de tomate pueden confundirse. Se plantea la necesidad de clasificar imágenes en diez categorías. |
| 3 | Explicar el objetivo y los destinatarios | La IA puede ayudar a clasificar problemas en las hojas. Se identifican agricultores y técnicos agrícolas como destinatarios de una herramienta de apoyo orientativo. |
| 4 | Mostrar la dimensión de los datos | 18.160 imágenes y diez categorías; distribución entre entrenamiento, validación y TEST. Se identifica PlantVillage como fuente del conjunto utilizado. |
| 5 | Explicar el proceso de desarrollo | Preparación y preprocesado, extracción de 1.280 características por imagen mediante MobileNetV2 y comparación de modelos de clasificación. |
| 6 | Justificar la selección del modelo | Comparación de F1 macro en validación cruzada: Regresión Logística 0,9257; MLPClassifier 0,9243; SVM 0,9064; Random Forest 0,7441. Se selecciona Regresión Logística. Se muestran aparte las métricas finales en TEST. |
| 7 | Explicar qué información utiliza el modelo | MobileNetV2 transforma cada imagen en un vector de 1.280 características. Se presentan la importancia de características y el análisis de sensibilidad por oclusión, sin atribuir causalidad a las regiones visualizadas. |
| 8 | Ilustrar el uso de la aplicación | Imagen de ejemplo del flujo de uso: subir una imagen de hoja, analizarla con el modelo y obtener una categoría. Es una imagen ilustrativa de la aplicación, no una demostración en directo. |
| 9 | Mostrar diferencias de rendimiento y errores | Recall en TEST de cuatro categorías seleccionadas entre las diez: Early blight 74,42 %, Target Spot 88,89 %, Septoria leaf spot 91,10 % y Tomato mosaic virus 98,48 %. Se explican factores que pueden influir y posibles sesgos. |
| 10 | Comunicar límites y uso responsable | Limitaciones de PlantVillage, posibles errores entre enfermedades e imágenes fuera de las diez clases; medidas de uso responsable y necesidad de validación adicional. |
| 11 | Proponer próximos pasos | Ampliar el conjunto de datos con imágenes reales, mejorar la detección de Early blight y validar el sistema en campo. |
| 12 | Cerrar y facilitar el contacto | Agradecimiento, identificación del equipo, nombre del proyecto, mensaje principal y enlace al repositorio. |

## 7. Gancho inicial

«Los síntomas de las enfermedades del tomate pueden parecerse. ¿Podría la inteligencia artificial ayudarnos a analizar las hojas y orientar una primera clasificación?»

El gancho introduce el problema y conduce directamente al propósito de AgroVisión IA, sin presentar la herramienta como sustituto del criterio profesional.

## 8. Cierre

«AgroVisión IA demuestra que la inteligencia artificial puede ayudar a clasificar imágenes de hojas de tomate en diez categorías. Hemos obtenido resultados favorables en nuestro conjunto de prueba; ahora debemos validar el sistema con fotografías reales y supervisión de técnicos agrónomos».

El cierre recupera el propósito del proyecto, resume la evidencia y señala el siguiente paso sin prometer resultados todavía no demostrados.

## 9. Precisión al comunicar los resultados

- **Validación cruzada (CV):** se utiliza para comparar los modelos durante la selección. Los valores registrados fueron Regresión Logística 0,9257; MLPClassifier 0,9243; SVM 0,9064 y Random Forest 0,7441 de F1 macro medio.
- **TEST:** es el conjunto reservado para la evaluación final del modelo seleccionado. Contiene 3.634 imágenes.
- **Métricas finales en TEST:** accuracy 94,28 %, precisión macro 92,52 %, recall macro 93,03 % y F1 macro 92,70 %.
- **F1 macro:** resume el equilibrio entre precisión y recall dando el mismo peso a cada categoría.
- **Recall por categoría:** la diapositiva 9 muestra cuatro categorías seleccionadas, no las diez. Early blight presenta un recall del 74,42 % en el resultado inicial de TEST mostrado en la documentación.
- **Probabilidades de la interfaz:** no deben presentarse como probabilidades calibradas ni como garantía de acierto.
- **Análisis por oclusión:** permite observar cómo cambia la predicción al ocultar partes de la imagen; no demuestra causalidad.
- **Generalización:** los resultados obtenidos con PlantVillage no prueban por sí solos el rendimiento con fotografías de campo, otras cámaras, iluminación, variedades o condiciones agrícolas.
- **Impacto:** no afirmar que el proyecto ya ha reducido costes, pérdidas o tiempos de detección, ni que ha mejorado la producción. Esos beneficios no se han medido.

## 10. Cuatro términos técnicos explicados de forma sencilla

- **MobileNetV2:** una red neuronal que analiza la imagen y extrae información visual útil para la clasificación.
- **Características:** valores numéricos que representan patrones visuales de la imagen y que utiliza el clasificador.
- **Regresión Logística:** el modelo que utiliza esas características para asignar la imagen a una de las categorías.
- **F1 macro:** una medida que resume el rendimiento de las categorías dando la misma importancia a cada una.

## 11. Llamada a la acción

La propuesta es avanzar mediante tres acciones priorizadas:

1. Ampliar el conjunto de datos incorporando fotografías reales de campo y mayor diversidad de condiciones.
2. Mejorar el rendimiento de la categoría Early blight, que presenta el recall más bajo entre las cuatro categorías mostradas.
3. Validar AgroVisión IA en condiciones agrícolas reales, con revisión de técnicos agrónomos, antes de plantear su utilización como herramienta de apoyo en campo.

## 12. Criterios para la exposición

- Mantener el hilo: problema → objetivo → datos → método → resultados → límites → propuestas.
- Explicar los términos técnicos con palabras sencillas y relacionarlos con la utilidad del proyecto.
- Diferenciar claramente los resultados de validación cruzada de los resultados finales en TEST.
- No confundir la imagen ilustrativa de la diapositiva 8 con una demostración en directo.
- Reconocer las limitaciones sin restar valor al trabajo realizado.
- Presentar las propuestas como próximos pasos, no como capacidades ya implementadas.
- Todas las afirmaciones deben poder relacionarse con una evidencia del proyecto o expresarse claramente como propuesta futura.

## 13. Declaración sobre el uso de inteligencia artificial

Durante el desarrollo del proyecto AgroVisión IA hemos utilizado **ChatGPT como herramienta de apoyo** para la elaboración y revisión de documentación, la organización de contenidos, la preparación de la presentación y la mejora de la redacción.

Su utilización ha servido como apoyo al trabajo del equipo, pero las decisiones técnicas, el desarrollo del proyecto, la ejecución de los experimentos, la evaluación de los modelos y la interpretación de los resultados se han basado en el trabajo realizado y las evidencias obtenidas por el propio equipo.

El equipo ha revisado y comprobado los contenidos antes de incorporarlos al proyecto, manteniendo la responsabilidad sobre el trabajo y sus resultados.
