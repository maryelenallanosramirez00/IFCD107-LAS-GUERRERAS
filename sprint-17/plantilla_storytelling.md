# Storytelling · AgroVisión IA · Sprint 17

## Audiencia
Tribunal que debe valorar el resultado del proyecto y decidir si tiene sentido continuar con una prueba piloto. Conoce el ámbito agrícola, pero no necesariamente los detalles técnicos de la IA.

## Necesidad
Reconocer enfermedades o estados de las hojas de tomate mediante una imagen no siempre es sencillo. Los síntomas visuales pueden confundirse y una clasificación equivocada puede llevar a una interpretación inadecuada.

## Mensaje principal
AgroVisión IA clasifica imágenes de hojas de tomate en diez categorías. En el conjunto de prueba obtuvo un F1 macro del 92,70 %. Es un resultado favorable en las imágenes evaluadas, pero todavía debe comprobarse con fotografías reales de campo y supervisión agronómica.

## Pirámide del mensaje
1. Necesidad: primera clasificación visual orientativa de hojas de tomate.
2. Evidencia: 3.634 imágenes de TEST; accuracy 94,28 %, precisión macro 92,52 %, recall macro 93,03 % y F1 macro 92,70 %.
3. Límites: datos PlantVillage; sin validación acreditada con fotografías reales de explotaciones. No sustituye el diagnóstico profesional ni prescribe tratamientos.

## Arco narrativo
Situación: los síntomas pueden confundirse. Complicación: una interpretación incorrecta puede conducir a decisiones inadecuadas. Pregunta: ¿puede una herramienta ayudar a ordenar una primera revisión visual? Respuesta: AgroVisión IA clasifica imágenes en diez categorías y obtuvo resultados favorables en TEST. Demostración: carga de imagen en Streamlit. Límites: errores y ausencia de validación externa. Llamada a la acción: valorar una prueba piloto controlada con revisión de técnicos agrónomos.

## Storyboard
| Diapositiva | Función |
|---|---|
| 1 | Presentación del proyecto y del equipo. |
| 2 | Problema: los síntomas visuales pueden confundirse. |
| 3 | Necesidad y usuarios: agricultores y técnicos como destinatarios de apoyo orientativo. |
| 4 | Datos: 18.160 imágenes, diez categorías; 11.612 train, 2.914 validación y 3.634 test. |
| 5 | Método: preparación, MobileNetV2 (1.280 características), entrenamiento y evaluación. |
| 6 | Comparación de modelos y selección de Regresión Logística. |
| 7 | Evaluación final sobre 3.634 imágenes de TEST. |
| 8 | Análisis de errores; Early blight requiere atención. |
| 9 | Demostrador Streamlit. |
| 10 | Impacto y beneficios: distinguir impacto esperado de beneficios efectivamente medidos. |
| 11 | Conclusiones y mejoras futuras. |
| 12 | Cierre y agradecimiento. |

## Gancho
«¿Y si una imagen de una hoja de tomate pudiera ayudarnos a orientar una primera revisión de posibles enfermedades?»

## Cierre
«AgroVisión IA clasifica imágenes de hojas de tomate en diez categorías con buenos resultados en el conjunto de prueba. El siguiente paso debe ser comprobar su comportamiento con fotografías reales y supervisión de técnicos agrónomos».

## Precisión al comunicar
- TEST es el conjunto reservado para la evaluación final.
- F1 macro resume el rendimiento entre las diez categorías, dando el mismo peso a cada clase.
- Las probabilidades de la interfaz no deben presentarse como confianza calibrada.
- El 74,42 % de Early blight de la diapositiva 8 es el recall inicial en TEST; el ajuste posterior de umbral se estudió con predicciones OOF de entrenamiento.
- No afirmar que se han reducido costes, pérdidas o tiempos, ni que se ha demostrado una mejora de producción.
