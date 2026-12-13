# AGROVISIÓN IA
## Guion oral · Defensa del Sprint 17

**Equipo:** Las Guerreras · **Defensa:** Marisol, Cande y Elena  
**Duración prevista:** 12 minutos de exposición + 4 minutos de demostración = **16 minutos en total**.

## Mensaje central

AgroVisión IA utiliza inteligencia artificial para clasificar imágenes de hojas de tomate en diez categorías. Los resultados son prometedores en el conjunto de prueba, pero todavía se necesita validación con fotografías reales y supervisión profesional.

**Criterio de rigor:** este guion distingue los resultados medidos de las propuestas futuras. No presenta el prototipo como diagnóstico agronómico ni atribuye al sistema capacidades que no han sido validadas.

## Distribución de tiempos

La exposición oral de las 12 diapositivas está planificada para 12:00 minutos. La demostración se realiza dentro del bloque de la diapositiva 8 y dispone de 4:00 minutos adicionales.

| N.º | Contenido | Ponente | Tiempo |
|---:|---|---|---:|
| 1 | Gancho y presentación | Marisol | 0:55 |
| 2 | El problema | Marisol | 1:00 |
| 3 | Objetivo y alcance | Marisol | 0:50 |
| 4 | Los datos | Cande | 1:00 |
| 5 | Cómo desarrollamos la solución | Cande | 1:15 |
| 6 | Selección y resultados | Cande | 1:25 |
| 7 | Qué aprende el modelo | Cande | 1:05 |
| 8 | Demostrador + demo | Elena | 0:40 + 4:00 |
| 9 | Análisis de errores | Elena | 1:00 |
| 10 | Limitaciones y uso responsable | Elena | 1:15 |
| 11 | Propuestas al cliente | Elena | 1:05 |
| 12 | Cierre | Marisol | 0:30 |

**Total exposición:** 12:00 · **Demostración:** 4:00 · **Total previsto:** 16:00.

El tiempo del tribunal para preguntas puede ser adicional o estar incluido en el turno asignado; confirmadlo con el docente. El README del Sprint 17 indica un intervalo de defensa de 13 a 22 minutos según el equipo, no una duración fija.

---

## DIAPOSITIVA 1 · Los síntomas pueden parecerse: ¿puede ayudarnos la IA?

**Interviene:** Marisol  
**Tiempo objetivo:** 0:55

Buenos días.

Los síntomas de las enfermedades del tomate pueden parecerse. ¿Podría la inteligencia artificial ayudarnos a analizar las hojas y orientar una primera clasificación?

Esta es la pregunta que dio origen a nuestro proyecto. Somos Las Guerreras y hoy presentamos AgroVisión IA, una herramienta que utiliza inteligencia artificial para analizar imágenes de hojas de tomate y clasificarlas en diez categorías.

Durante la presentación veremos qué problema abordamos, cómo construimos la solución, qué resultados obtuvimos, dónde presenta dificultades y qué pasos proponemos para seguir mejorándola.

**Enlace con la siguiente diapositiva:** Para entender por qué nos planteamos esta pregunta, primero vamos a situarnos en el problema.

## DIAPOSITIVA 2 · Distinguir enfermedades solo por el aspecto de una hoja puede ser difícil

**Interviene:** Marisol  
**Tiempo objetivo:** 1:00

En una planta de tomate, distintas enfermedades pueden producir manchas, cambios de color o lesiones que visualmente se parecen.

Por eso, observar una fotografía y decidir a qué problema corresponde no siempre es sencillo. Una clasificación equivocada puede orientar la atención hacia una categoría que no es la correcta.

Nuestro proyecto no pretende sustituir la experiencia de agricultores ni el diagnóstico de profesionales. Nos preguntamos si un sistema de inteligencia artificial podría servir como apoyo inicial para ordenar y clasificar imágenes.

**Enlace con la siguiente diapositiva:** A partir de esa necesidad definimos un objetivo concreto para el prototipo.

## DIAPOSITIVA 3 · AgroVisión IA ofrece una primera clasificación entre diez categorías

**Interviene:** Marisol  
**Tiempo objetivo:** 0:50

El objetivo fue desarrollar un prototipo capaz de recibir una imagen de una hoja de tomate y asignarla a una de las diez categorías contempladas en los datos de entrenamiento.

La finalidad es ofrecer una orientación inicial que pueda revisarse, no emitir un diagnóstico definitivo ni recomendar tratamientos.

Para construirlo necesitábamos imágenes etiquetadas y separadas correctamente. Cande va a explicar ahora qué datos utilizamos y cómo organizamos el trabajo.

**Enlace con la siguiente diapositiva:** Cede la palabra a Cande.

## DIAPOSITIVA 4 · El proyecto se entrenó y evaluó con 18.160 imágenes

**Interviene:** Cande  
**Tiempo objetivo:** 1:00

Para desarrollar AgroVisión IA utilizamos el conjunto de imágenes PlantVillage. En total trabajamos con 18.160 imágenes distribuidas en diez categorías.

Separamos los datos en tres grupos: 11.612 imágenes para entrenamiento, 2.914 para validación y 3.634 para el conjunto de prueba, o TEST.

Esta separación permite entrenar el modelo y después medir su rendimiento con imágenes reservadas para la evaluación final. Es importante señalar que estos datos proceden de PlantVillage: no equivalen a una validación independiente con fotografías tomadas en explotaciones agrícolas.

**Enlace con la siguiente diapositiva:** Con los datos preparados, el siguiente paso fue transformar las imágenes en información que un clasificador pudiera utilizar.

## DIAPOSITIVA 5 · MobileNetV2 extrae la información visual y se estudiaron cinco algoritmos

**Interviene:** Cande  
**Tiempo objetivo:** 1:15

El proceso tiene dos partes. Primero utilizamos MobileNetV2, una red neuronal ya entrenada que analiza cada imagen y extrae información visual. En nuestro caso, cada imagen se representa mediante 1.280 valores numéricos, que llamamos características.

Después utilizamos esas características para entrenar algoritmos de clasificación. Exploramos cinco modelos: Regresión Logística, Random Forest, SVM, MLPClassifier y Gradient Boosting.

Para la comparación principal mediante validación cruzada agrupada de cinco particiones comparamos cuatro modelos: Regresión Logística, MLPClassifier, SVM y Random Forest. Gradient Boosting fue un experimento adicional y no forma parte de esa tabla comparativa principal.

Así pudimos comparar tanto el rendimiento como el coste de ejecución antes de seleccionar el modelo candidato.

**Enlace con la siguiente diapositiva:** Veamos qué modelo seleccionamos y qué resultados obtuvo.

## DIAPOSITIVA 6 · La Regresión Logística fue la mejor opción de la comparación principal

**Interviene:** Cande  
**Tiempo objetivo:** 1:25

Comparamos los cuatro modelos mediante validación cruzada agrupada de cinco particiones. La Regresión Logística obtuvo un F1 macro medio de 0,9257; MLPClassifier, 0,9243; SVM, 0,9064; y Random Forest, 0,7441.

Seleccionamos Regresión Logística porque obtuvo la media más alta de F1 macro y el menor tiempo registrado entre esos cuatro modelos: 33,15 segundos en aquella ejecución experimental.

Después evaluamos el modelo seleccionado en el conjunto TEST, formado por 3.634 imágenes que estaban reservadas para la evaluación final. Obtuvimos un accuracy del 94,28 %, una precisión macro del 92,52 %, un recall macro del 93,03 % y un F1 macro del 92,70 %.

El accuracy indica la proporción total de imágenes clasificadas correctamente. El F1 macro resume el equilibrio entre precisión y recall dando el mismo peso a cada categoría.

Estos resultados describen el comportamiento con nuestro conjunto de prueba. No garantizan que el mismo rendimiento se consiga con fotografías reales de campo.

**Enlace con la siguiente diapositiva:** Además de medir el resultado, quisimos comprender qué información utiliza el sistema para clasificar.

## DIAPOSITIVA 7 · El modelo transforma cada imagen en características antes de clasificarla

**Interviene:** Cande  
**Tiempo objetivo:** 1:05

Podemos resumir el funcionamiento así: MobileNetV2 analiza la fotografía y la convierte en un conjunto de 1.280 valores numéricos. La Regresión Logística utiliza esos valores para asignar la imagen a una de las diez categorías.

También estudiamos la importancia de las características y realizamos análisis por oclusión. En este último análisis observamos cómo cambia la predicción cuando se ocultan partes de la imagen.

Estas técnicas ayudan a estudiar el comportamiento del modelo, pero no demuestran que una zona concreta de la hoja sea la causa de una enfermedad.

Con esto explicado, pasamos de cómo funciona por dentro a cómo se utiliza desde la aplicación.

**Enlace con la siguiente diapositiva:** Cande da paso a Elena para mostrar el demostrador.

## DIAPOSITIVA 8 · La aplicación permite cargar una imagen y obtener una clasificación

**Interviene:** Elena  
**Tiempo objetivo:** 0:40 de introducción + 4:00 de demostración

Hemos preparado una aplicación con Streamlit para mostrar el flujo de uso de AgroVisión IA. El usuario carga una imagen de una hoja de tomate y la aplicación presenta la categoría que devuelve el modelo.

La imagen que aparece en esta diapositiva es ilustrativa; no debe confundirse con una predicción obtenida en directo. Ahora voy a realizar la demostración práctica.

**Enlace con la siguiente diapositiva:** Al terminar la demostración, Elena enlaza con el análisis de los resultados por categoría.

**Indicación:** Si la aplicación falla, pasar directamente al vídeo de respaldo. No invertir tiempo de defensa en resolver incidencias técnicas. Las puntuaciones que muestre la interfaz son orientativas y no deben describirse como probabilidades calibradas.

### DEMOSTRACIÓN PRÁCTICA · 4:00

**Responsable:** Elena

| Tiempo | Acción |
|---|---|
| 0:00–0:30 | Abrir la aplicación y mostrar brevemente la pantalla inicial. |
| 0:30–1:00 | Seleccionar una imagen de hoja de tomate preparada previamente. |
| 1:00–1:40 | Ejecutar el análisis y esperar a que aparezca la clasificación. |
| 1:40–2:40 | Mostrar la categoría devuelta y explicar qué significa: es la salida del modelo para esa imagen, no un diagnóstico confirmado. |
| 2:40–3:30 | Comentar brevemente las otras puntuaciones que presenta la interfaz, sin llamarlas probabilidades calibradas ni garantías de acierto. |
| 3:30–4:00 | Cerrar recordando que el resultado es orientativo y devolver la palabra al hilo de la presentación. |

**Plan B:** si la aplicación no responde, abrir directamente el vídeo de respaldo previamente comprobado. Presentarlo como grabación del funcionamiento, no como una ejecución en directo.

## DIAPOSITIVA 9 · El rendimiento no es igual en todas las categorías

**Interviene:** Elena  
**Tiempo objetivo:** 1:00

Además del resultado global, analizamos el rendimiento por categoría. Esta diapositiva muestra cuatro de las diez categorías evaluadas.

En TEST, Early blight obtuvo un recall del 74,42 %; Target Spot, un 88,89 %; Septoria leaf spot, un 91,10 %; y Tomato mosaic virus, un 98,48 %.

El recall indica qué proporción de los ejemplos reales de una categoría consigue recuperar el modelo. Por tanto, en Early blight el modelo deja sin identificar correctamente una parte mayor de los ejemplos que en las otras categorías que mostramos.

Esto demuestra por qué no basta con presentar una única cifra global: también debemos observar los resultados y errores de cada categoría.

**Enlace con la siguiente diapositiva:** Estas diferencias nos llevan a explicar con claridad los límites actuales del prototipo.

## DIAPOSITIVA 10 · El prototipo todavía necesita validación antes de utilizarse en campo

**Interviene:** Elena  
**Tiempo objetivo:** 1:15

Hemos identificado varias limitaciones que es importante comunicar. La primera es el origen de los datos: hemos trabajado con PlantVillage y todavía no hemos demostrado que el rendimiento se mantenga con fotografías reales tomadas en explotaciones agrícolas, con distintas cámaras, fondos e iluminación.

La segunda es que el rendimiento varía entre categorías. Early blight presenta un recall del 74,42 % en la evaluación TEST que estamos mostrando.

La tercera es que el sistema contempla diez categorías conocidas. No hemos validado un mecanismo fiable para detectar imágenes desconocidas o para abstenerse de clasificarlas. Una imagen que no corresponda a esas categorías podría recibir igualmente una etiqueta conocida.

Además, las puntuaciones de la interfaz no están demostradas como probabilidades calibradas. Por eso AgroVisión IA debe considerarse un prototipo experimental: no sirve para emitir diagnósticos definitivos ni para prescribir tratamientos.

La revisión humana y la validación externa son pasos necesarios antes de plantear un uso en condiciones reales.

**Enlace con la siguiente diapositiva:** A partir de estas limitaciones hemos definido tres acciones prioritarias.

## DIAPOSITIVA 11 · El siguiente paso es ampliar los datos, mejorar y validar en campo

**Interviene:** Elena  
**Tiempo objetivo:** 1:05

Nuestra primera propuesta es ampliar el conjunto de datos con fotografías reales de explotaciones agrícolas, tomadas con distintas cámaras, condiciones de luz, fondos y estados de las plantas.

La segunda es estudiar cómo mejorar las categorías que presentan más dificultades, especialmente Early blight, y comprobar cualquier mejora con una evaluación rigurosa.

La tercera es validar el sistema en condiciones reales con la supervisión de técnicos agrónomos. Esa validación debe permitir conocer cuándo funciona, cuándo se equivoca y en qué situaciones no debería utilizarse.

Son propuestas de trabajo futuro, no funciones que ya estén implementadas. Creemos que son los pasos necesarios para evaluar si el prototipo puede evolucionar hacia una herramienta de apoyo.

**Enlace con la siguiente diapositiva:** Para terminar, volvemos a la pregunta con la que abrimos la presentación.

## DIAPOSITIVA 12 · La IA puede ayudar a clasificar, pero necesita validación profesional

**Interviene:** Marisol  
**Tiempo objetivo:** 0:30

Al principio nos preguntábamos si la inteligencia artificial podía ayudarnos a analizar las hojas y orientar una primera clasificación.

Nuestro proyecto muestra que sí puede hacerlo en un conjunto de prueba: AgroVisión IA clasifica imágenes en diez categorías y obtuvo un F1 macro del 92,70 % en TEST.

Pero el siguiente paso es imprescindible: validar con fotografías reales y supervisión profesional.

Muchas gracias por vuestra atención.

**Indicación:** Marisol recupera el gancho inicial y responde con un sí prudente, sin prometer diagnóstico ni uso en campo.
