# Autoevaluación y coevaluación · Sprint 13
## Reto «Informe visual para dirección»

**Equipo:** Las Guerreras  
**Proyecto:** TurisData Canarias · Dirección de Ingresos  
**Nombre:** Elena  
**Fecha:** 27/11/2026

---

## 1. Autoevaluación

### Repaso rápido

| Pregunta | Mi respuesta |
|---|---|
| ¿Es una sola página con titular-decisión, 3 o 4 gráficos, 3 viñetas y pie? | **Sí.** El informe contiene un titular de decisión, cuatro gráficos, tres viñetas y un pie con los datos del análisis. |
| ¿Cada gráfico tiene título-conclusión y ejes con nombre? | **A medias.** Los cuatro gráficos tienen título y los ejes están identificados; el título del gráfico de importancia de variables podría ser más concreto e indicar la variable principal. |
| ¿Las barras empiezan en 0, sin 3D y con 3–4 colores con sentido? | **Sí.** El gráfico de costes parte de cero, no se utilizan gráficos 3D y se distingue el coste sin modelo del coste con modelo. |
| ¿Las métricas están calculadas sobre el test? | **Sí.** Se utiliza una partición estratificada con 4.500 reservas de entrenamiento y 1.500 de prueba. |
| ¿Indicamos con cuántos datos, qué modelo y qué límites? | **Sí.** Se indican 6.000 reservas sintéticas, regresión logística, AUC 0,744 y las limitaciones de los datos y de las falsas alarmas. |
| ¿El cuaderno se ejecuta de arriba abajo con semillas fijas? | **Sí, según la comprobación registrada en el cuaderno.** Se fija la semilla 42 y el checklist del notebook indica que se ha ejecutado completo. |
| ¿Otro equipo entendió la decisión en 30 segundos? | **A medias.** El informe recoge la decisión en el titular, pero falta incorporar el resultado concreto de la prueba con otro equipo. |
| ¿Está guardado en el repositorio del equipo como semilla de la memoria? | **No todavía.** Los materiales se están reuniendo en Drive; la subida a GitHub está prevista para el lunes 30/11/2026. |

### Puntuación según la rúbrica (1–4)

| Criterio | Mi puntuación | Por qué / evidencia | Qué haría para subir un punto |
|---|---:|---|---|
| Corrección técnica | **3** | El modelo se evalúa sobre 1.500 reservas de prueba; el cuaderno calcula AUC 0,744, matriz de confusión y costes con umbral 0,35. | Revisar todos los títulos, unidades y etiquetas del panel y volver a contrastar cada cifra tras la ejecución final. |
| Reproducibilidad | **3** | El notebook fija `SEMILLA = 42`, utiliza `random_state=42` y contiene una lista de comprobación que indica ejecución completa. | Hacer que otra compañera ejecute el archivo descargado desde un entorno limpio y confirme que obtiene el mismo panel y métricas. |
| Análisis y comunicación al cliente | **2** | El titular recomienda una acción y cuantifica un ahorro estimado de 16.590 € en 1.500 reservas; falta documentar la prueba de 30 segundos y concretar el título del gráfico de importancia. | Registrar la respuesta literal del otro equipo y mejorar el título del gráfico de variables para que comunique la conclusión principal. |
| IA responsable | **3** | El informe identifica el riesgo de falsas alarmas y de uso para rechazar clientes; propone revisión humana y seguimiento trimestral por canal, y declara el apoyo de ChatGPT y la revisión manual de cifras. | Añadir seguimiento documentado de resultados por canal y validar el modelo con reservas reales antes de aplicarlo. |

**Lo que más me costó fue** convertir los resultados técnicos en una recomendación breve para Dirección, porque había que explicar los porcentajes de falsas alarmas sin confundir sus denominadores.

**He usado IA para** apoyar la redacción y simplificación del informe; **lo que he comprobado a mano es** que las cifras del texto coinciden con las salidas del notebook y que se explican el umbral, los costes y las limitaciones.

**Mi valoración de mi participación:** he formado parte del trabajo colaborativo de Las Guerreras para preparar el informe, el panel y la documentación del Sprint 13. La distribución exacta de tareas individuales debe reflejarse según las aportaciones reales de cada integrante, no atribuirse por suposición.

**Qué mejoraría:** documentaría mejor las tareas individuales y completaría la prueba de 30 segundos y la revisión externa antes de cerrar la entrega.

---

## 2. Coevaluación

**Trabajo que me corresponde revisar:**   
**Revisado por:** Marisol  
**Fecha de la review:** 27/11/2026.



### Entregables que comprobaré durante la review

| Entregable | ¿Está y se entiende? | Comentario / comprobación |
|---|---|---|
| `informe_visual.md` | **  ** | Comprobar titular-decisión, tres viñetas, límites, IA responsable y correspondencia de cifras. |
| `informe_visual_panel.png` | **  ** | Comprobar cuatro gráficos, títulos-conclusión, ejes, unidades y barras desde cero. |
| `informe_visual.ipynb` | **  ** | Reiniciar y ejecutar todo; comprobar métricas, semilla y generación del PNG. |
| `README.md` y archivos individuales | **  ** | Comprobar que se explica qué se entrega, quién hizo qué y cómo reproducirlo. |

### Puntuación de la coevaluación (1–4)

| Criterio | Puntuación | Comentario / evidencia |
|---|---:|---|
| Corrección técnica | **3** | Asignar nivel después de comprobar los gráficos y contrastar las cifras con el notebook. |
| Reproducibilidad | **2** | Asignar nivel después de ejecutar el cuaderno de principio a fin. |
| Análisis y comunicación al cliente | **3** | Asignar nivel después de realizar la prueba de 30 segundos y comprobar la claridad del mensaje. |
| IA responsable | **3** | Asignar nivel después de comprobar que el equipo explica el riesgo, las medidas, el uso de IA y la revisión humana. |

**Lo que está muy bien:** Valoro especialmente el trabajo colaborativo del equipo y la atención prestada a la IA responsable. Se han identificado los riesgos de las falsas alarmas, la importancia de la revisión humana y la necesidad de realizar un seguimiento del modelo antes de utilizarlo en un entorno real.
**Lo que cambiaría, y por qué:** Reforzaría el apartado de IA responsable, incorporando un seguimiento periódico del rendimiento del modelo y resultados diferenciados por canal. También dejaría más clara la necesidad de supervisión humana antes de tomar decisiones sobre los clientes.

¿Por qué? Porque el modelo debe servir como herramienta de apoyo y no sustituir el criterio humano, garantizando un uso responsable y evitando decisiones injustas.


