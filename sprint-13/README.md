 Sprint 13 · Informe visual para dirección

**Proyecto:** TurisData Canarias  
**Cliente:** TurisData Canarias · Dirección de Ingresos  
**Equipo:** Las Guerreras  
**Integrantes:** Montse, Cande, Marisol y Elena  
**Fecha:** 27/11/2026

## 1. Objetivo

Presentar a Dirección de Ingresos, en una sola página y con un lenguaje claro, los resultados del modelo de predicción de cancelaciones y una recomendación práctica para actuar sobre las reservas de mayor riesgo.

La recomendación que se comunica es:

> **Avisar a las reservas de riesgo alto y valorar la solicitud de depósito**, utilizando la predicción como apoyo a la decisión y no como motivo para denegar automáticamente una reserva.

## 2. Archivos entregados

La carpeta `sprint-13/` contiene los siguientes materiales:

| Archivo | Descripción |
|---|---|
| `informe_visual.md` | Informe de una página dirigido a la Dirección de Ingresos. Incluye la decisión, los resultados, las limitaciones y las consideraciones de uso responsable. |
| `informe_visual_panel.png` | Panel visual con los cuatro gráficos del análisis. |
| `informe_visual.ipynb` | Cuaderno de Google Colab con la preparación, ejecución del modelo, cálculo de resultados y generación del panel. |
| `README.md` | Este documento: descripción de la entrega, organización del equipo e instrucciones de reproducción. |
| `autoevaluacion_*.md` | Archivos individuales de autoevaluación y coevaluación de cada integrante. |

## 3. Datos y metodología

- **Datos:** `reservas_turisdata.csv`.
- **Registros:** 6.000 reservas.
- **Periodo:** del 01/01/2024 al 30/12/2025.
- **Modelo:** regresión logística.
- **Separación de datos:** 75 % para entrenamiento y 25 % para prueba, con estratificación y `random_state=42`.
- **Preprocesamiento:** escalado de variables numéricas y codificación de variables categóricas mediante un `Pipeline`.
- **Umbral de aviso:** 0,35.
- **Coste supuesto de un falso negativo:** 50 €.
- **Coste supuesto de un falso positivo:** 30 €.

Los costes son los valores utilizados en el cuaderno para comparar los errores del modelo.

## 4. Resultados principales

Los resultados siguientes corresponden al conjunto de prueba de 1.500 reservas:

| Indicador | Resultado |
|---|---:|
| AUC | 0,744 |
| Reservas de prueba | 1.500 |
| Avisos generados | 967 |
| Falsas alarmas | 397 |
| Falsas alarmas sobre el total de avisos | 41 % |
| Cancelaciones detectadas | 83 % |
| Reservas que no cancelan y recibieron aviso por error | 49 % |
| Coste estimado sin modelo | 34.400 € |
| Coste estimado con modelo | 17.810 € |
| Ahorro estimado en la muestra de prueba | 16.590 € |

Los porcentajes del 41 % y del 49 % utilizan denominadores distintos: el primero se calcula sobre los avisos realizados y el segundo sobre las reservas que finalmente no cancelaron.

El resultado económico es una estimación basada en los costes definidos para el ejercicio y en las 1.500 reservas de prueba; no debe interpretarse como una garantía de ahorro futuro.

## 5. Reparto del trabajo

El trabajo se prepara de forma colaborativa entre las cuatro integrantes. Para que el registro refleje fielmente las aportaciones individuales, completad la columna de contribución antes de la entrega final.

| Integrante | Responsabilidad / contribución |
|---|---|
| Montse | Pendiente de concretar con la integrante. |
| Cande | Pendiente de concretar con la integrante. |
| Marisol | Responsable de realizar la subida del equipo a GitHub el lunes 30/11/2026. Añadir aquí otras aportaciones realizadas. |
| Elena | Pendiente de concretar con la integrante. |

Cada integrante prepara además su propio archivo de autoevaluación y coevaluación.

## 6. Cómo reproducir el trabajo

1. Abrir `informe_visual.ipynb` en [Google Colab](https://colab.research.google.com/).
2. Comprobar que el archivo de datos `reservas_turisdata.csv` está disponible en la ubicación que utiliza el cuaderno. Si no está incluido en el repositorio, cargarlo en Colab o ajustar la ruta de lectura.
3. En el menú de Colab, seleccionar **Entorno de ejecución → Reiniciar y ejecutar todo**.
4. Ejecutar las celdas de arriba abajo y comprobar que no aparece ningún error.
5. Verificar que las métricas calculadas coinciden con las reflejadas en `informe_visual.md`.
6. Comprobar que se genera `informe_visual_panel.png` y que corresponde a los resultados del cuaderno.

La semilla `42` permite mantener la misma partición aleatoria de entrenamiento y prueba, siempre que se utilicen los mismos datos y el mismo código.

## 7. Uso responsable y limitaciones

- El modelo ofrece una estimación de riesgo; no determina con certeza qué reservas se cancelarán.
- Una falsa alarma puede generar avisos innecesarios a clientes que finalmente sí acudirán.
- La predicción debe utilizarse como apoyo para revisar y gestionar reservas, no para denegar automáticamente una reserva.
- Conviene revisar periódicamente los resultados y comprobar si el rendimiento cambia entre canales u otros grupos de reservas.
- Las conclusiones económicas dependen de los costes supuestos y de que las condiciones futuras sean comparables con los datos analizados.

## 8. Comprobaciones antes de la entrega

- [ ] El cuaderno se ejecuta completo con **Reiniciar y ejecutar todo**.
- [ ] El PNG se ha generado desde la última ejecución del cuaderno.
- [ ] Las cifras del informe, el panel y el cuaderno coinciden.
- [ ] Se ha realizado la prueba de comprensión de 30 segundos con otro equipo y se ha anotado su respuesta en el informe.
- [ ] La revisión de la rúbrica incluye un nivel y una frase de evidencia para cada criterio.
- [ ] Se ha completado el reparto real de tareas en este README.
- [ ] Están preparados los cuatro archivos individuales de autoevaluación y coevaluación.

---

**Equipo Las Guerreras · Sprint 13 · IFCD107**
