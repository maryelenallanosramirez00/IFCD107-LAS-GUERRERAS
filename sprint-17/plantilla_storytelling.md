# Plantilla de storytelling · AgroVisión IA · Las Guerreras

**Sprint:** 17 · La defensa  
**Proyecto:** AgroVisión IA  
**Equipo:** Las Guerreras  
**Integrantes:** Cande, Marysol y Elena  
**Duración prevista:** 12 minutos de exposición + 4 minutos de vídeo demostrativo.  
**Presentación:** 12 diapositivas.

---

# 1. Audiencia

| Pregunta | Respuesta |
|---|---|
| ¿Quién escucha? | El tribunal evaluador, que representa al cliente y a su equipo directivo. |
| ¿Qué saben ya del tema? ¿Qué no saben? | Conocen los objetivos generales del proyecto y los fundamentos de la inteligencia artificial del curso. No tienen por qué conocer la arquitectura MobileNetV2, la extracción de características ni los detalles de los modelos comparados. |
| ¿Qué decisión tienen que tomar o qué quieren entender? | Deben comprender qué problema aborda AgroVisión IA, cómo funciona el prototipo, qué resultados hemos obtenido y qué sería necesario para avanzar hacia su utilización en condiciones reales. |
| ¿Qué les preocupa? | La fiabilidad de los resultados, la utilidad práctica, los errores del modelo, la reproducibilidad y los riesgos de confiar en una clasificación automática. |
| ¿Qué palabras técnicas hay que traducir? | MobileNetV2, características, Regresión Logística y F1 macro. |

## Tabla de traducción de términos técnicos

| Término técnico | Explicación para la audiencia |
|---|---|
| MobileNetV2 | Una red neuronal entrenada previamente que nos ayuda a extraer información visual de las imágenes. |
| Características | La información visual importante que el sistema obtiene de cada imagen para poder clasificarla. |
| Regresión Logística | Un modelo de clasificación que utiliza las características extraídas para decidir a qué categoría pertenece una imagen. |
| F1 macro | Una medida que resume el equilibrio entre aciertos y detección de cada categoría, dando la misma importancia a todas ellas. |

---

# 2. Mensaje único

> Una sola frase que la audiencia pueda recordar y repetir.

**Nuestro mensaje único:**

AgroVisión IA utiliza inteligencia artificial para clasificar imágenes de hojas de tomate en diez categorías, con resultados favorables en nuestro conjunto de prueba, aunque necesita validación con fotografías reales de campo.

## Test del ascensor (20 segundos)

AgroVisión IA es un prototipo que analiza imágenes de hojas de tomate y las clasifica en diez categorías. Hemos obtenido un F1 macro del 92,70 % en nuestro conjunto de prueba de 3.634 imágenes. El siguiente paso es comprobar su funcionamiento con fotografías reales y supervisión agronómica.

**Resultado del test del ascensor:** [PENDIENTE: confirmar con una persona ajena al proyecto que comprende y puede repetir el mensaje con sus propias palabras].

---

# 3. Pirámide de la comunicación

La conclusión se presenta primero y se sostiene mediante tres argumentos.

## Conclusión / recomendación

AgroVisión IA demuestra que es posible clasificar imágenes de hojas de tomate en diez categorías mediante inteligencia artificial. Los resultados obtenidos en TEST son favorables, pero antes de utilizarlo en condiciones reales es necesario ampliar los datos y validar el sistema en campo.

| Nivel | Contenido | Evidencia |
|---|---|---|
| **Conclusión** | El prototipo permite clasificar imágenes de hojas de tomate en diez categorías. | Resultados finales del conjunto TEST y demostrador de Streamlit. |
| **Argumento 1: por qué importa** | Los síntomas visuales pueden parecerse y una clasificación inicial puede ayudar a orientar una revisión posterior. | Problema presentado en las diapositivas 1 y 2. |
| **Argumento 2: cómo lo sabemos** | Se han utilizado 18.160 imágenes y se han comparado diferentes modelos. La Regresión Logística obtuvo un buen equilibrio entre rendimiento y coste. | Distribución del conjunto de datos, registro de experimentos y resultados de validación cruzada y TEST. |
| **Argumento 3: límites y riesgos** | El rendimiento no es igual en todas las categorías y todavía no se ha demostrado la generalización a fotografías reales de campo. | Métricas por categoría, análisis de errores y documentación de riesgos éticos. |

## Evidencias principales

- 18.160 imágenes en total.
- 10 categorías.
- 11.612 imágenes de entrenamiento.
- 2.914 imágenes de validación.
- 3.634 imágenes de TEST.
- 1.280 características extraídas por imagen mediante MobileNetV2.
- F1 macro final en TEST: 92,70 %.
- Accuracy final en TEST: 94,28 %.

**Regla de agrupación:** cada cifra debe apoyar una conclusión concreta. No se introducirán datos que no ayuden a explicar el problema, el método, los resultados o las limitaciones.

---

# 4. Arco narrativo

El protagonista de la historia es el usuario que necesita interpretar los síntomas de una hoja de tomate. AgroVisión IA es una herramienta de apoyo, no el protagonista ni un sustituto del criterio profesional.

| Momento | Pregunta que responde | Nuestro contenido | Tiempo |
|---|---|---|---:|
| **1. Situación** | ¿Cuál es el contexto? | Las hojas de tomate pueden presentar síntomas visuales diferentes y, en ocasiones, parecidos. | 1:30 |
| **2. Complicación** | ¿Qué problema aparece? | Diferenciar visualmente algunas categorías puede resultar complicado. | 1:00 |
| **3. Pregunta** | ¿Qué necesitamos saber? | ¿Puede la inteligencia artificial clasificar imágenes de hojas de tomate en diez categorías? | 0:30 |
| **4. Resolución** | ¿Qué hicimos y qué encontramos? | Preparamos los datos, utilizamos MobileNetV2, comparamos modelos y evaluamos el seleccionado. | 5:00 |
| **5. Demostración** | ¿Cómo se utiliza? | Presentamos el funcionamiento del demostrador mediante un vídeo de cuatro minutos. | 4:00 |
| **6. Límites y riesgos** | ¿De qué no debemos fiarnos? | Explicamos los errores, las diferencias entre categorías y la falta de validación externa con fotografías de campo. | 2:00 |
| **7. Llamada a la acción** | ¿Qué proponemos hacer después? | Ampliar los datos, mejorar las categorías más difíciles y validar el sistema con profesionales agrónomos. | 2:00 |

**Duración narrativa total prevista: 16 minutos.**

## Gancho de apertura

«Los síntomas de las enfermedades del tomate pueden parecerse. ¿Podría la inteligencia artificial ayudarnos a analizar las hojas y orientar una primera clasificación?»

## Frase de cierre

«AgroVisión IA demuestra que la inteligencia artificial puede ayudar a clasificar imágenes de hojas de tomate en diez categorías. Hemos obtenido resultados favorables en nuestro conjunto de prueba; ahora debemos validar el sistema con fotografías reales y supervisión de técnicos agrónomos».

---

# 5. Storyboard (12 diapositivas)

Una diapositiva = una idea. El título expresa una conclusión. El gráfico aporta la evidencia y la persona que expone desarrolla la explicación.

| Nº | Título-conclusión | Elemento visual | Persona que habla | Tiempo |
|---:|---|---|---|---:|
| 1 | Una imagen puede ser el primer paso para reconocer qué le ocurre a un tomate. | Imagen de una hoja de tomate, titular y logotipo. | Marysol | 0:55 |
| 2 | Los síntomas de distintas enfermedades del tomate pueden parecerse. | Imagen o composición relacionada con el problema. | Marysol | 1:00 |
| 3 | La inteligencia artificial puede ayudarnos a clasificar imágenes de hojas de tomate. | Esquema sencillo: imagen → modelo → categoría. | Marysol | 0:50 |
| 4 | Contamos con 18.160 imágenes para entrenar y evaluar el modelo. | Gráfico original del EDA y distribución de datos. | Cande | 1:00 |
| 5 | Transformamos cada imagen en información que los modelos pueden aprender. | Diagrama real o fiel al proceso: preparación, MobileNetV2 y clasificación. | Cande | 1:15 |
| 6 | La Regresión Logística ofreció el mejor equilibrio entre rendimiento y coste. | Gráfico original de comparación de modelos y resultados. | Cande | 1:25 |
| 7 | MobileNetV2 extrae características visuales que utiliza el clasificador. | Visualización original del repositorio sobre características o análisis por oclusión. | Cande | 1:05 |
| 8 | AgroVisión IA permite analizar una imagen y obtener una clasificación. | Capturas o vídeo del demostrador de Streamlit. | Elena | 0:40 + 4:00 de vídeo |
| 9 | El rendimiento no es igual en todas las categorías. | Gráfico real de recall por categoría en TEST. | Elena | 1:00 |
| 10 | El modelo tiene límites y debe utilizarse con supervisión humana. | Esquema de riesgos y medidas propuestas. | Elena | 1:15 |
| 11 | El siguiente paso es mejorar los datos y validar el sistema en campo. | Tres acciones priorizadas. | Elena | 1:05 |
| 12 | AgroVisión IA demuestra el potencial de la IA y el camino que todavía debemos recorrer. | Imagen final, logotipo, GitHub y datos de contacto. | Marysol | 0:30 |

**Duración de la exposición oral:** 12 minutos.  
**Vídeo demostrativo:** 4 minutos adicionales.  
**Duración total prevista:** 16 minutos.

## Indicaciones para las evidencias visuales

1. Utilizar los gráficos originales del repositorio, sin inventar resultados.
2. Mantener las cifras exactamente como aparecen en los resultados finales.
3. No confundir las métricas de validación cruzada con las del conjunto TEST.
4. En la diapositiva 7, no presentar SHAP o Grad-CAM como técnicas utilizadas si no forman parte del trabajo realizado.
5. En la diapositiva 9, explicar que se muestran cuatro categorías de las diez, si ese es el contenido del gráfico definitivo.
6. No presentar el resultado de una imagen individual como precisión global del modelo.
7. Mantener el estilo visual tecnológico acordado: fondo oscuro, acentos verdes y elementos relacionados con hojas de tomate.

## Reparto de intervenciones

| Participante | Diapositivas | Responsabilidad |
|---|---|---|
| Marysol | 1, 2, 3 y 12 | Presentación, problema, objetivo y cierre. |
| Cande | 4, 5, 6 y 7 | Datos, metodología, comparación de modelos e interpretación. |
| Elena | 8, 9, 10 y 11 | Vídeo demostrativo, resultados por categoría, riesgos y propuestas. |

**Créditos:** mantener a Montse en los créditos de la diapositiva 12, según la decisión del equipo. No se le asigna intervención oral.

## Demostración

La diapositiva 8 introduce el demostrador mediante un vídeo de cuatro minutos.

El vídeo permite mostrar:
- La interfaz del demostrador.
- La carga de una imagen.
- La clasificación obtenida.
- La categoría presentada por el sistema.
- La información de salida de la aplicación.
- Las limitaciones que deben tenerse en cuenta.

El resultado de una imagen concreta no debe confundirse con la precisión global del modelo ni con una probabilidad calibrada.

---

# 6. El pitch de 3 minutos

Versión breve para explicar el proyecto a una persona que no conoce AgroVisión IA y que no dispone de las diapositivas.

| Segundos | Contenido | Nuestra frase |
|---:|---|---|
| 0–20 | **Gancho** | Los síntomas de distintas enfermedades del tomate pueden parecerse. ¿Podría la inteligencia artificial ayudarnos a clasificar imágenes de sus hojas? |
| 20–50 | **Problema** | Diferenciar algunas categorías únicamente mediante la observación visual puede resultar complicado. Por eso planteamos desarrollar una herramienta que ofreciera una primera clasificación orientativa. |
| 50–100 | **Solución** | Desarrollamos AgroVisión IA. Utilizamos MobileNetV2 para extraer 1.280 características de cada imagen y comparamos distintos modelos de clasificación. Finalmente seleccionamos Regresión Logística. |
| 100–150 | **Resultado** | Trabajamos con 18.160 imágenes distribuidas en diez categorías. En el conjunto de prueba, formado por 3.634 imágenes, obtuvimos un accuracy del 94,28 % y un F1 macro del 92,70 %. |
| 150–170 | **Límite** | Estos resultados corresponden al conjunto de prueba utilizado. Todavía necesitamos comprobar cómo funciona el sistema con fotografías reales de campo y bajo diferentes condiciones. |
| 170–180 | **Petición** | Proponemos ampliar los datos, mejorar las categorías con más dificultades y validar el prototipo con profesionales agrónomos antes de plantear su utilización real. |

**Duración:** 3 minutos.

---

# 7. Técnicas para que se recuerde

Aplicaremos las siguientes técnicas durante la defensa:

- **Una cifra destacada:** el F1 macro del 92,70 % en TEST, siempre acompañado del tamaño del conjunto evaluado.
- **Comparación:** explicar por qué seleccionamos Regresión Logística frente a los demás modelos, utilizando los resultados reales de validación cruzada.
- **Analogía:** explicar MobileNetV2 como una herramienta que transforma una imagen en información que el clasificador puede utilizar.
- **Regla de tres:** tres argumentos principales, tres riesgos relevantes y tres acciones futuras.
- **Silencio:** hacer una breve pausa después de presentar el resultado principal.
- **Contacto visual:** dirigirnos al tribunal y no leer continuamente la pantalla.
- **Honestidad:** explicar las limitaciones y reconocer que todavía falta validar el sistema con fotografías reales de campo.

## Tres acciones que queremos que recuerde el tribunal

1. Ampliar el conjunto de datos con fotografías reales de hojas de tomate.
2. Mejorar el rendimiento en las categorías que presentan mayores dificultades, especialmente Early blight.
3. Validar el prototipo con técnicos agrónomos en condiciones reales.

---

# 8. Comprobación final

## Contenido y narrativa

- [x] El mensaje principal se expresa en una frase.
- [x] Se ha definido la audiencia.
- [x] Se ha desarrollado la pirámide de comunicación.
- [x] Se ha desarrollado el arco narrativo.
- [x] El gancho inicial está redactado.
- [x] La frase de cierre está redactada.
- [x] Se han desarrollado las doce diapositivas.
- [x] Cada diapositiva tiene un título-conclusión.
- [x] Se ha establecido el reparto de intervenciones.
- [x] Se han incluido cuatro términos técnicos traducidos.
- [x] Se ha preparado el pitch de tres minutos.
- [x] Se han incluido técnicas para mejorar la exposición.

## Resultados y rigor técnico

- [x] Se utilizan los resultados de TEST como resultados finales.
- [x] Se diferencia la validación cruzada de TEST.
- [x] Se reconoce que el modelo tiene limitaciones.
- [x] No se presenta el prototipo como diagnóstico agronómico.
- [x] No se afirma que esté validado en fotografías reales de campo.
- [x] Se evita presentar las puntuaciones de la aplicación como probabilidades calibradas.
- [x] Comprobar que los gráficos definitivos de las diapositivas coinciden con los archivos originales del repositorio.

## Preparación de la defensa

- [x] Presentación de doce diapositivas preparada.
- [x] Reparto de intervenciones definido.
- [x] Ensayo cronometrado realizado, según confirmación del equipo.
- [x] Vídeo de demostración comprobado, según confirmación del equipo.
- [x] Preparación de la demostración revisada, según confirmación del equipo.
- [x] Duración prevista: 12 minutos de exposición y 4 minutos de vídeo.

---

# 9. Revisión con la rúbrica

La revisión debe seguir la rúbrica oficial de los retos PBL, con cuatro criterios valorados de 1 a 4.

La persona que revise cada apartado no debe haber preparado esa parte del trabajo. Cada puntuación debe acompañarse de una frase que explique qué se ha comprobado.

**Revisado por:** Elena.

**Fecha:** 13/12/2026.

## Uso de IA en la preparación de la defensa

Se ha utilizado ChatGPT como herramienta de apoyo para organizar la documentación, estructurar el storytelling, revisar la coherencia del guion, preparar preguntas para la defensa y aclarar conceptos técnicos.

También se han utilizado herramientas de inteligencia artificial generativa para crear recursos visuales de apoyo.

El equipo ha revisado el contenido, las cifras, las explicaciones y los materiales antes de incorporarlos a la documentación y a la presentación. La responsabilidad sobre el contenido final corresponde al equipo.

## Valoración de los cuatro criterios

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---:|---|
| Corrección técnica | 3 | Se han contrastado las cifras de la presentación con los resultados finales de Sprint 16. Se mantienen diferenciadas las métricas de validación cruzada y las del conjunto TEST. Se han respetado los resultados: 94,28 % de accuracy y 92,70 % de F1 macro. |
| Reproducibilidad | 3 | Se ha revisado el procedimiento de instalación y ejecución del demostrador. La revisión docente de Sprint 16 documenta que las 21 pruebas automáticas finalizaron correctamente y que Streamlit arrancó sin errores en un entorno Linux. |
| Análisis y comunicación al cliente | 3 | La presentación explica la comparación de modelos, los resultados obtenidos, las diferencias de rendimiento entre categorías y las limitaciones del prototipo. También incluye tres acciones de mejora priorizadas y propuestas para avanzar hacia una validación en campo. |
| IA responsable | 3 | Se identifican los riesgos de falta de generalización a fotografías reales, diferencias de rendimiento entre categorías y clasificación forzada de imágenes desconocidas. Se propone supervisión humana y validación con profesionales agrónomos, sin presentar el prototipo como diagnóstico definitivo. |

**Lo primero que mejoraríamos:**

Reforzar la validación del modelo con fotografías reales de hojas de tomate tomadas en condiciones de campo. Aunque el modelo ha obtenido un F1 macro del 92,70 % en el conjunto de prueba, todavía no se ha demostrado que mantenga ese rendimiento con imágenes reales. Como siguiente paso, proponemos recopilar fotografías de distintas condiciones de iluminación, fondos y estados de las hojas, y evaluarlas con la colaboración de personal técnico agrónomo.

---

# Mensaje final del proyecto

AgroVisión IA es un prototipo de clasificación de imágenes de hojas de tomate en diez categorías. Los resultados obtenidos en nuestro conjunto de prueba demuestran el potencial del enfoque utilizado, pero también nos muestran que debemos seguir trabajando para mejorar el rendimiento y validar el sistema en condiciones reales, siempre con supervisión profesional.

**Las Guerreras · AgroVisión IA**
