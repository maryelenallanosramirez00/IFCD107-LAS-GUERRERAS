# Informe visual · Regresión logística para TurisData Canarias

**Para:** Dirección · **Equipo:** Las Guerreras · **Fecha:** 27/11/2026 · **Versión:** 1

---

## TITULAR: Avisar a las reservas de riesgo alto ahorra 16.590 € por cada 1.500 reservas

## Los cuatro gráficos

| **¿Qué falla y cuánto?** | **¿Podemos fiarnos del modelo?** |
|---|---|
| **Detectamos el 83 % de las cancelaciones; avisamos por error al 49 % de quien no cancela** — Gráfico 1: matriz de confusión. | **Acierta bastante mejor que el azar, pero no es perfecto** — Gráfico 2: curva ROC. |
| De las reservas que realmente cancelan, el modelo detecta el 83 %. Entre las que no cancelan, genera avisos erróneos en el 49 %. No son el mismo porcentaje: uno mide cancelaciones detectadas y el otro falsas alarmas entre quienes finalmente no cancelan. | El AUC en prueba es 0,744. Esto indica que el modelo distingue entre reservas que cancelan y las que no mejor que el azar, aunque todavía comete errores. |
| **¿Qué mueve el resultado?** | **¿Cuánto vale?** |
| **Lo que más pesa en una cancelación** — Gráfico 3: importancia de variables. | **Con el modelo perdemos 16.590 € menos en 1500 reservas** — Gráfico 4: coste con y sin modelo. |
| La antelación de la reserva es la variable más importante; le siguen el depósito y el canal de reserva. También influyen la tarifa y otras características de la reserva. | El coste estimado baja de 34.400 € sin modelo a 17.810 € con modelo. El cálculo supone 50 € por cada cancelación no detectada (FN) y 30 € por cada falsa alarma (FP). |

![Panel del informe](informe_visual_panel.png)

## Tres viñetas

- **Qué hemos hecho:** Hemos desarrollado un modelo de regresión logística que estima la probabilidad de cancelación de una reserva. Hemos utilizado 6.000 reservas sintéticas de TurisData, registradas entre el 01/01/2024 y el 30/12/2025: 4.500 para entrenar el modelo y 1.500 para comprobar sus resultados. En la prueba obtiene un AUC de 0,744.

- **Qué recomendamos:** Recomendamos que el equipo de ingresos revise las reservas con una probabilidad estimada de cancelación igual o superior al 35 % y valore solicitar un depósito. En las 1.500 reservas de prueba se generaron 967 avisos. Con los costes establecidos, el coste estimado baja de 34.400 € a 17.810 €, un ahorro de 16.590 €. Esta estimación supone que actuar sobre los avisos evita las cancelaciones correspondientes; no garantiza que todas puedan evitarse.

- **Qué límites tiene:** Los datos son sintéticos y deben validarse con reservas reales. De los 967 avisos, 397 fueron falsas alarmas (41 %). Además, el modelo detecta el 62 % de las cancelaciones de reservas directas, frente al 91 % de las reservas de intermediarios web (agencia: 81 %; empresa: 74 %). No debe utilizarse para denegar reservas ni tomar decisiones automáticas sobre clientes. Se recomienda revisar sus resultados por canal cada trimestre.

## IA responsable

El principal riesgo es que las puntuaciones se utilicen para perjudicar a clientes o denegar reservas, especialmente en los canales donde el modelo detecta peor las cancelaciones. Se utilizará únicamente como apoyo para priorizar avisos y se revisará su rendimiento por canal cada trimestre.  
Se ha utilizado ChatGPT como apoyo para redactar y simplificar el informe; el equipo ha contrastado manualmente las cifras con las salidas del notebook. Los datos utilizados son sintéticos.

## Pie

Datos: reservas sintéticas de TurisData (n = 6.000; periodo 01/01/2024–30/12/2025; prueba = 1.500) · Modelo: regresión logística · Umbral: 0,35 · Coste FN: 50 € · Coste FP: 30 € · Semilla: 42 · Notebook: `informe_visual.ipynb` · Responsable: Las Guerreras

---

### Lista de comprobación antes de entregar

- [x] ¿Entiende la decisión una persona no técnica en 30 segundos?
- [x] ¿Cada título dice algo que se pueda discutir (una conclusión), no solo describe?
- [x] ¿Barras desde 0, ejes con nombre y unidades, colores con sentido? (Comprobar en el PNG definitivo).
- [x] ¿Métricas del test, no del entrenamiento?
- [x] ¿Las cifras del texto coinciden con las del notebook?
- [x] ¿Figura al menos un límite y un riesgo?
- [x] ¿Cabe en una página y se lee proyectada? (Comprobar en Preview después de subir el PNG).

### Reglas de oro de comunicación de datos

1. **Un gráfico, un mensaje.**
2. **El título es la conclusión.**
3. **Ejes honestos:** las barras empiezan en 0.
4. **Color con sentido:** uno para destacar, gris para el resto; accesible a daltónicos.
5. **Nada de 3D ni tartas de más de 3 trozos.**
6. **Etiqueta directa** de los valores.
7. **Di lo que no sabes:** tamaño de la muestra, incertidumbre y límites.

---

## Revisión con la rúbrica

*(Esta sección la completa una persona del equipo que no haya redactado el informe, después de ejecutar el cuaderno y comprobar la página.)*

**Revisado por:** [Nombre de la persona revisora] · **Fecha:** [dd/mm/aaaa]

| **Criterio** | **Nivel (1–4)** | **Prueba: una frase de lo que has comprobado** |
|---|---:|---|
| Corrección técnica | [3] | Comprobar que los cuatro gráficos utilizan los datos de prueba, que las barras empiezan en 0 y que las cifras coinciden con el notebook. |
| Reproducibilidad | [3] | Reiniciar y ejecutar todo el cuaderno para verificar que se obtiene el mismo PNG y las mismas cifras. |
| Análisis y comunicación al cliente | [3] | Pedir a una persona de otro equipo que identifique la decisión recomendada en 30 segundos y comprobar que entiende las cifras. |
| IA responsable | [3] | Comprobar que se explica un riesgo concreto, una medida para reducirlo, el uso de IA y qué cifras se revisaron. |

**Lo primero que mejoraríamos:** Validar el modelo con reservas reales y comprobar periódicamente su rendimiento y sus errores en cada canal de reserva.
