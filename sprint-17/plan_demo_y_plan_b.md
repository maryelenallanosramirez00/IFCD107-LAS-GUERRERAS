# Sprint 17 · Plan de demostración y Plan B

**Proyecto:** AgroVisión IA · **Equipo:** Las Guerreras  
**Responsable de la demostración:** Elena  
**Duración prevista:** 4 minutos, dentro de la diapositiva 8.

## 1. Objetivo

Mostrar al tribunal el funcionamiento del demostrador de AgroVisión IA: cargar una imagen de una hoja de tomate y presentar la clasificación que devuelve el modelo.

La demostración ilustra el uso del prototipo. No constituye una validación adicional del modelo ni demuestra que funcione con el mismo rendimiento en fotografías reales de campo.

## 2. Qué se va a mostrar

1. La interfaz de Streamlit.
2. La selección y carga de una imagen de hoja de tomate.
3. El procesamiento de la imagen por la aplicación.
4. La categoría que devuelve el modelo y la información que presenta la interfaz.
5. El recordatorio de que la predicción es orientativa y requiere revisión humana.

La aplicación utiliza MobileNetV2 para extraer características visuales y un Pipeline de StandardScaler y Regresión Logística para clasificar entre diez categorías conocidas.

## 3. Preparación previa

- [ ] Tener disponible el equipo y la carpeta del demostrador.
- [ ] Comprobar que se utiliza un intérprete de Python compatible con las dependencias.
- [ ] Comprobar las dependencias fijadas en `requirements.txt`, especialmente `scikit-learn==1.6.1`.
- [ ] Ejecutar `python comprobar_entorno.py` y revisar el diagnóstico.
- [ ] Comprobar que el modelo, los metadatos y el archivo de clases están presentes.
- [ ] Comprobar la conexión a Internet si los pesos de MobileNetV2 DEFAULT no están en caché.
- [ ] Abrir la aplicación con `python -m streamlit run app.py`.
- [ ] Cargar una imagen de prueba y comprobar que la aplicación presenta una salida.
- [ ] Tener preparado el vídeo de respaldo.
- [ ] Abrir el vídeo y comprobar que se reproduce correctamente.
- [ ] Cerrar ventanas y aplicaciones que no sean necesarias.

**Precaución de entorno:** el README del demostrador establece Python 3.11.x y scikit-learn 1.6.1 como entorno objetivo. No se debe instalar software ni modificar políticas de un equipo administrado sin autorización. Si el intérprete disponible no tiene las dependencias necesarias, se debe utilizar un entorno autorizado o activar el Plan B.

## 4. Secuencia durante la demostración (4 minutos)

| Tiempo orientativo | Acción | Qué explicar |
|---|---|---|
| 0:00–0:30 | Presentar la aplicación | Es un demostrador local para clasificar imágenes de hojas de tomate. |
| 0:30–1:15 | Seleccionar y cargar una imagen | La aplicación recibe una imagen y la prepara para el procesamiento. |
| 1:15–2:15 | Mostrar el resultado | El modelo devuelve una de las diez categorías contempladas. |
| 2:15–3:15 | Explicar la salida | La interfaz presenta la categoría y la información asociada a la predicción. |
| 3:15–4:00 | Recordar límites y cerrar | Es una clasificación orientativa, no un diagnóstico ni una recomendación de tratamiento. |

## 5. Plan B: vídeo de respaldo

Si la aplicación no se abre, no carga la imagen, aparece un error, falla la conexión necesaria para cargar los pesos o el equipo no permite ejecutar el entorno:

1. No invertir el tiempo de la defensa en instalar paquetes ni cambiar configuraciones del ordenador.
2. Informar brevemente al tribunal de que se utilizará el vídeo de respaldo.
3. Abrir el vídeo previamente comprobado.
4. Reproducir la secuencia completa de la demostración.
5. Continuar con la explicación de los resultados y las limitaciones.

**Vídeo de respaldo:**  
https://drive.google.com/file/d/1xqIx0ZZXjnj0vfSwjlglQhks_Py41dlY/view

El vídeo debe estar accesible también desde el equipo que se utilizará para exponer. Si es posible, conservar una copia local en el equipo o en un dispositivo USB.

## 6. Incidencias y respuesta prevista

| Incidencia | Respuesta |
|---|---|
| Streamlit no arranca | No instalar ni modificar el equipo durante la defensa; utilizar el vídeo. |
| Faltan dependencias o la versión no es compatible | Detener la ejecución y utilizar un entorno autorizado o el vídeo. |
| No se descargan los pesos de MobileNetV2 | Si no están en caché y no hay conexión, utilizar el vídeo. |
| La imagen no se carga o el resultado no aparece | No improvisar una predicción; utilizar el vídeo. |
| El vídeo no se reproduce | Utilizar la copia local previamente comprobada. Si tampoco está disponible, explicar el flujo con las capturas de la presentación, sin afirmar que se está realizando una demostración en directo. |

## 7. Comprobaciones y evidencias disponibles

- El equipo comunicó que el demostrador corregido se había ejecutado y comprobado.
- En la comprobación comunicada por el equipo, las pruebas automáticas finalizaron con **21 pruebas superadas**.
- El equipo indicó que había comprobado el vídeo de respaldo y realizado el ensayo de la defensa.
- El repositorio incluye instrucciones para ejecutar pruebas automáticas y cinco pruebas manuales. Las instrucciones no se consideran por sí solas evidencia de que esas cinco pruebas se hayan ejecutado.

No se atribuye aquí una prueba manual concreta ni una prueba limpia en otro equipo si no existe un registro verificable de esa ejecución.

## 8. Límites que deben recordarse

- El modelo clasifica entre diez categorías conocidas.
- No se ha acreditado validación externa con fotografías de explotaciones agrícolas.
- Las probabilidades y niveles visuales de confianza son orientativos y no se han demostrado calibrados.
- La aplicación no debe utilizarse para emitir diagnósticos definitivos ni prescribir tratamientos.
- El resultado de una imagen mostrada en la demostración no representa la precisión global del modelo.

## 9. Cierre de la demostración

«Hemos visto cómo el prototipo recibe una imagen y devuelve una clasificación entre diez categorías. Es un resultado orientativo; antes de plantear un uso real, necesitamos validarlo con fotografías de campo y supervisión de profesionales agrónomos».
