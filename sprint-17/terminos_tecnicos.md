# Cuatro términos técnicos explicados de forma sencilla

## Proyecto AgroVisión IA · Sprint 17

### 1. MobileNetV2: extractor de características

Es una red neuronal que analiza una imagen y reconoce patrones visuales,
como formas, texturas y estructuras de una hoja.

En nuestro proyecto no realiza la clasificación final: transforma cada
fotografía en información numérica que después utiliza otro modelo.

**En AgroVisión IA:** MobileNetV2 genera 1.280 características por
imagen.

*Explicación para el tribunal:* Es como una persona que observa una hoja
y anota sus características visuales antes de decidir qué puede estar
ocurriendo.

### 2. Características: información visual de la imagen

Son valores numéricos que representan patrones visuales detectados en
una fotografía. El modelo utiliza esos valores para distinguir unas
clases de otras.

**En AgroVisión IA:** cada imagen se transforma en un conjunto de 1.280
características mediante MobileNetV2.

*Explicación para el tribunal:* En lugar de comparar las fotografías
directamente, el sistema trabaja con una descripción numérica de lo que
aparece en ellas.

### 3. Regresión Logística: modelo de clasificación

Es un algoritmo de aprendizaje automático que utiliza los datos
numéricos de entrada para asignar una categoría a cada imagen.

Aunque su nombre contiene la palabra «regresión», en nuestro proyecto se
utiliza para clasificar, no para predecir una cantidad.

**En AgroVisión IA:** es el clasificador final. Recibe las 1.280
características y selecciona una de las diez clases disponibles.

*Explicación para el tribunal:* Después de analizar las características
de la hoja, este modelo decide cuál de las diez categorías conocidas
encaja mejor.

### 4. F1 macro: medida del rendimiento del modelo

Es una métrica que combina precisión y recall para evaluar el
rendimiento de un clasificador. Calcula el F1 de cada clase y después
obtiene la media, dando la misma importancia a todas las clases.

**En AgroVisión IA:** el resultado obtenido en el conjunto de prueba
(TEST) fue del 92,70 %.

*Explicación para el tribunal:* Nos permite comprobar si el modelo
funciona bien teniendo en cuenta las diez categorías, y no solamente las
que aparecen con mayor frecuencia.

------------------------------------------------------------------------

## Resumen para la defensa

  -----------------------------------------------------------------------
  Término                             Qué significa en nuestro proyecto
  ----------------------------------- -----------------------------------
  MobileNetV2                         Extrae información visual de las
                                      fotografías.

  Características                     Representan numéricamente lo que
                                      aparece en la imagen.

  Regresión Logística                 Clasifica la imagen en una de las
                                      diez categorías.

  F1 macro                            Resume el rendimiento teniendo en
                                      cuenta las diez clases por igual.
  -----------------------------------------------------------------------

**Idea clave:** MobileNetV2 analiza visualmente la hoja, genera 1.280
características y la Regresión Logística utiliza esa información para
clasificarla. El F1 macro nos ayuda a evaluar el rendimiento global
entre las diez clases.
