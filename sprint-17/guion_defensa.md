# GUION DE DEFENSA · AGROVISIÓN IA

**Sprint 17 · Las Guerreras**

## Reparto de intervenciones

-   **Marisol:** diapositivas 1, 2, 3 y 12.
-   **Cande:** diapositivas 4, 5, 6 y 7. Coordina las preguntas del
    tribunal.
-   **Elena:** diapositivas 8, 9, 10 y 11. Realiza la demostración
    práctica.

------------------------------------------------------------------------

## DIAPOSITIVA 1 · Presentación del proyecto

**Responsable: Marisol**

Buenos días.

Somos Las Guerreras y hoy vamos a presentar AgroVisión IA, un proyecto
en el que hemos aplicado inteligencia artificial para analizar imágenes
de hojas de tomate y clasificarlas en diez categorías.

Nuestro objetivo ha sido desarrollar una herramienta que pueda ayudar a
realizar una primera clasificación visual de posibles enfermedades del
tomate.

A lo largo de la presentación explicaremos cómo hemos desarrollado el
proyecto, qué resultados hemos obtenido y cuáles son sus limitaciones.

## DIAPOSITIVA 2 · El problema

**Responsable: Marisol**

Las enfermedades del tomate pueden presentar síntomas visuales parecidos
en sus hojas.

Esto puede dificultar su identificación, especialmente cuando se intenta
distinguir unas enfermedades de otras únicamente mediante la
observación.

Por eso nos planteamos una pregunta: ¿podría la inteligencia artificial
ayudarnos a analizar estas imágenes y clasificarlas?

## DIAPOSITIVA 3 · Nuestro objetivo

**Responsable: Marisol**

A partir de esta necesidad desarrollamos AgroVisión IA.

La herramienta analiza fotografías de hojas de tomate y las clasifica en
diez categorías.

Está pensada como un recurso de apoyo orientativo para agricultores y
técnicos agrícolas, no como sustituto de un diagnóstico profesional.

Ahora vamos a explicar de dónde proceden las imágenes y cómo hemos
construido el sistema.

## DIAPOSITIVA 4 · Los datos

**Responsable: Cande**

Para desarrollar el proyecto utilizamos el conjunto de imágenes
PlantVillage.

Trabajamos con un total de 18.160 imágenes, distribuidas en diez
categorías.

Las dividimos en tres conjuntos: 11.612 imágenes para entrenamiento,
2.914 para validación y 3.634 para las pruebas finales.

Esta separación nos permitió entrenar el modelo y evaluar posteriormente
su rendimiento con imágenes que no había utilizado durante el
entrenamiento.

## DIAPOSITIVA 5 · Cómo desarrollamos la solución

**Responsable: Cande**

Para construir AgroVisión IA seguimos un proceso de extracción de
características y clasificación.

Primero utilizamos MobileNetV2, una red neuronal que analiza las
imágenes y extrae información visual. De cada imagen obtenemos 1.280
características numéricas.

Después estudiamos distintos algoritmos de clasificación.

En total exploramos cinco: Regresión Logística, Random Forest, SVM,
MLPClassifier y Gradient Boosting.

Gradient Boosting fue un experimento adicional. Para la comparación
principal mediante validación cruzada agrupada utilizamos los otros
cuatro modelos.

## DIAPOSITIVA 6 · Selección y resultados de los modelos

**Responsable: Cande**

Comparamos los cuatro modelos mediante validación cruzada agrupada de
cinco particiones.

La Regresión Logística obtuvo un F1 macro medio de 0,9257;
MLPClassifier, 0,9243; SVM, 0,9064; y Random Forest, 0,7441.

Elegimos Regresión Logística porque obtuvo la mejor media y registró el
menor tiempo de ejecución de los cuatro modelos comparados.

Después evaluamos el modelo seleccionado con el conjunto de TEST,
formado por 3.634 imágenes.

Obtuvimos un accuracy del 94,28 % y un F1 macro del 92,70 %.

Estos resultados corresponden al conjunto de prueba utilizado; no
significan que el sistema vaya a conseguir necesariamente el mismo
rendimiento con fotografías tomadas en explotaciones agrícolas.

## DIAPOSITIVA 7 · Qué aprende el modelo

**Responsable: Cande**

MobileNetV2 transforma cada fotografía en un conjunto de 1.280 valores
numéricos que representan características visuales de la imagen.

A continuación, la Regresión Logística utiliza esos valores para asignar
la imagen a una de las diez categorías.

También analizamos qué características y regiones de la imagen podían
influir en las predicciones, mediante el estudio de características y el
análisis por oclusión.

Esto nos ayuda a estudiar el comportamiento del modelo, aunque no
demuestra que una región concreta sea la causa de una enfermedad.

Ahora veremos cómo se presenta el resultado al utilizar la aplicación.

## DIAPOSITIVA 8 · El demostrador

**Responsable: Elena**

En esta diapositiva vemos una imagen de nuestra aplicación AgroVisión
IA, desarrollada con Streamlit.

El funcionamiento está planteado para que el usuario pueda cargar una
imagen de una hoja de tomate y obtener una clasificación entre las diez
categorías que contempla el modelo.

La imagen de la diapositiva es ilustrativa. A continuación realizaremos
la demostración práctica de la aplicación.

### Demostración práctica de Elena

1.  Abrir la aplicación.
2.  Mostrar la pantalla inicial.
3.  Seleccionar una imagen de hoja de tomate.
4.  Ejecutar el análisis.
5.  Mostrar la categoría que devuelve el modelo.
6.  Explicar brevemente el resultado y recordar que es orientativo.

**Si la aplicación falla:** pasar directamente al vídeo de respaldo, sin
intentar solucionar problemas técnicos durante la exposición.

## DIAPOSITIVA 9 · Análisis de errores

**Responsable: Elena**

Aunque los resultados generales han sido favorables, también hemos
estudiado los errores y las diferencias de rendimiento entre categorías.

En esta diapositiva mostramos cuatro categorías seleccionadas entre las
diez.

Early blight obtuvo un recall del 74,42 %, Target Spot un 88,89 %,
Septoria leaf spot un 91,10 % y Tomato mosaic virus un 98,48 %.

Esto nos muestra que el modelo no funciona igual de bien en todas las
categorías.

Por tanto, es importante analizar los errores y no quedarnos únicamente
con el resultado global.

## DIAPOSITIVA 10 · Limitaciones y uso responsable

**Responsable: Elena**

También hemos identificado limitaciones que debemos tener en cuenta.

La primera es que hemos trabajado con imágenes de PlantVillage y todavía
necesitamos comprobar cómo responde el modelo ante fotografías reales
tomadas en el campo, con distintas condiciones de iluminación, cámaras y
fondos.

La segunda es que existen diferencias de rendimiento entre categorías.
Por ejemplo, Early blight presenta un recall inferior al de las otras
tres categorías que mostramos.

La tercera es que el sistema contempla diez categorías conocidas. No
hemos validado un mecanismo fiable que detecte imágenes desconocidas o
que no pertenezcan a esas categorías.

Por eso proponemos ampliar la validación con fotografías reales, revisar
las predicciones con profesionales y establecer controles antes de
plantear un uso en campo.

AgroVisión IA es un prototipo experimental. No debe utilizarse para
emitir diagnósticos definitivos ni para prescribir tratamientos.

## DIAPOSITIVA 11 · Qué proponemos al cliente

**Responsable: Elena**

A partir de nuestro trabajo proponemos tres acciones.

La primera es ampliar el conjunto de datos incorporando fotografías
reales de explotaciones agrícolas y diferentes condiciones de captura.

La segunda es mejorar el rendimiento de las categorías que presentan más
dificultades, especialmente Early blight.

Y la tercera es validar la herramienta en condiciones reales, con la
supervisión de técnicos agrónomos.

Creemos que estos pasos son necesarios para avanzar desde un prototipo
académico hacia una herramienta que pueda evaluarse en un entorno
agrícola real.

## DIAPOSITIVA 12 · Cierre

**Responsable: Marisol**

Para terminar, queremos recordar nuestro mensaje principal:

AgroVisión IA aplica inteligencia artificial para analizar imágenes de
hojas de tomate y clasificarlas en diez categorías.

Hemos conseguido resultados favorables en nuestro conjunto de prueba,
pero sabemos que todavía necesitamos validar la herramienta con
fotografías reales y supervisión profesional.

Ese es el siguiente paso para seguir mejorando el proyecto.

Muchas gracias por vuestra atención.

------------------------------------------------------------------------

## Indicaciones para el equipo

-   Mantener un tono natural y explicar los términos técnicos con
    palabras sencillas.
-   No presentar los resultados de TEST como garantía de rendimiento en
    campo.
-   No confundir la imagen de la diapositiva 8 con la demostración
    práctica.
-   Si falla la aplicación, utilizar el vídeo de respaldo.
-   Respetar el orden de las intervenciones y enlazar cada bloque con el
    siguiente.
-   Cande coordina las preguntas del tribunal; las respuestas se
    prepararán y repartirán entre las tres participantes.
