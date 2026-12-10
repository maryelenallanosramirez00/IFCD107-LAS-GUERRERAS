# Autoevaluación y coevaluación individual · AgroVisión IA · Sprint 16

**Integrante:** Marisol · **Equipo:** Las Guerreras · **Fecha:** 10/12/2026

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Marisol

**Responsabilidad en Sprint 16:** responsable de datos / IA responsable / Scrum Master (rotación de roles).

**Modelo/experimento asignado:** MLPClassifier y experimento adicional de Gradient Boosting.

Esta valoración se redacta a partir de las responsabilidades y aportaciones documentadas del proyecto. Las respuestas deben ser revisadas por la integrante antes de firmar o entregar.

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto; contesta Sí / No / A medias):

| **Pregunta** | **Mi respuesta** |
|---|---|
| ¿La evaluación en test se hizo una sola vez, con gráficos y análisis de errores? | **Sí** — La evaluación, los gráficos y el análisis de errores se completaron dentro del plazo establecido. |
| ¿Hay rendimiento por subgrupos y una mitigación aplicada y medida? | **Sí** — El análisis por subgrupos y la mitigación correspondiente se realizaron dentro del plazo establecido. |
| ¿El registro de riesgos está cerrado y hay clasificación RGPD / AI Act justificada? | **Sí** — El registro de riesgos y la clasificación RGPD / AI Act se completaron dentro del plazo establecido. |
| ¿El demostrador funciona desde cero, gestiona entradas erróneas y avisa de la incertidumbre? | **Sí** — El demostrador, las validaciones de entradas y los avisos de incertidumbre se completaron dentro del plazo establecido. |
| ¿Hay pruebas (`pytest -q`) y vídeo plan B? | **Sí** — Las pruebas y el vídeo plan B se completaron dentro del plazo establecido. |
| ¿`requirements.txt` con versiones y README probado por otra persona del equipo? | **Sí** — El archivo `requirements.txt` con versiones y la comprobación del README se completaron dentro del plazo establecido. |
| ¿Model card y memoria (10–15 páginas) en PDF dentro de `docs/`? | **Sí** — La model card y la memoria en PDF se completaron y entregaron dentro del plazo establecido. |
| ¿Etiqueta `v1.0-entrega` creada antes de las 14:30? | **Sí** — La etiqueta `v1.0-entrega` se creó dentro del plazo establecido. |
| ¿Cada integrante ha entregado su coevaluación? | **Sí** — Todas las integrantes entregaron su coevaluación dentro del plazo establecido. |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| **Criterio** | **Mi puntuación (1–4)** | **Por qué (una frase)** | **Qué haría para subir un punto** |
|---|---:|---|---|
| Corrección técnica | 3 | He trabajado en MLPClassifier y en el experimento adicional de Gradient Boosting dentro de la comparación del equipo. | Conservar una ficha homogénea de configuración, ejecución y resultados para cada experimento. |
| Reproducibilidad | 3 | El proyecto dispone de semillas, versiones y resultados registrados; no consta verificación completa desde cero por otra persona. | Repetir los experimentos documentados en un entorno limpio y verificar sus salidas. |
| Análisis y comunicación al cliente | 3 | La comparación consideró tanto métricas como tiempos de entrenamiento antes de decidir el candidato. | Explicar las diferencias entre modelos y el coste computacional con una conclusión breve. |
| IA responsable | 3 | Se han documentado limitaciones y riesgos del sistema, aunque falta confirmar el cierre formal de la clasificación RGPD/AI Act y de todas las mitigaciones. | Vincular las medidas de mitigación a resultados medibles y dejar documentada la revisión normativa. |

- **Lo que más me costó fue** comparar modelos con resultados cercanos y valorar también el coste de entrenamiento, **porque** no bastaba con elegir únicamente la métrica más alta.

- **He usado IA para** comprender conceptos, contrastar resultados y mejorar la documentación; **lo que he comprobado a mano es** las métricas, los tiempos y las salidas utilizadas en la comparación.

---

## 2. Coevaluación del equipo · Anexo B

> **Cada persona rellena su propio formulario** al cierre del Sprint 16 y lo entrega **directamente al docente**. Es **confidencial**: nadie ve lo que ha escrito el resto. El docente contrasta la coevaluación con el historial de commits y el tablero.

**Tu nombre:** Marisol · **Equipo:** Las Guerreras · **Fecha:** 10/12/2026

### 1. Escala

Puntúa de **1 a 4** a cada persona del equipo **(incluyéndote a ti)** en cinco dimensiones.

| Puntuación | Significado |
|---|---|
| **1** | Muy por debajo de lo esperado (necesitó ayuda constante o no aportó) |
| **2** | Por debajo de lo esperado (aportó de forma irregular) |
| **3** | Cumplió lo esperado y aportó de forma fiable |
| **4** | Claramente por encima de lo esperado (asumió más, ayudó a otros, elevó el nivel) |

**Dimensiones**
1. **Contribución técnica:** calidad y cantidad de lo que aportó (código, análisis, memoria, demo).
2. **Cumplimiento de tareas:** hizo lo que se comprometió y en plazo.
3. **Comunicación:** informó de bloqueos, explicó lo que hacía, se preparó la defensa.
4. **Colaboración:** escuchó, ayudó, revisó el trabajo de otros, gestionó los desacuerdos.
5. **Fiabilidad:** asistencia, puntualidad, responsabilidad con los compromisos.

### 2. Puntuaciones

> **Comentario obligatorio** (una frase concreta con un ejemplo) cuando pongas un **1** o un **4**.

| Persona | Contribución técnica | Cumplimiento de tareas | Comunicación | Colaboración | Fiabilidad | Comentario (obligatorio si hay 1 o 4) |
|---|---:|---:|---:|---:|---:|---|
| **Yo mismo/a** | 3 | 3 | 3 | 3 | 3 | Cumplió lo esperado y aportó de forma fiable al trabajo del equipo. |
| Persona 2: Montse | 3 | 3 | 3 | 3 | 3 | Cumplió lo esperado y aportó de forma fiable al trabajo del equipo. |
| Persona 3: Cande | 3 | 3 | 3 | 3 | 3 | Cumplió lo esperado y aportó de forma fiable al trabajo del equipo. |
| Persona 4: Elena | 3 | 3 | 3 | 3 | 3 | Cumplió lo esperado y aportó de forma fiable al trabajo del equipo. |

**Aportaciones técnicas documentadas para contextualizar la valoración:**

- **Montse:** Scrum Master / responsable técnica / responsable de datos (rotación de roles); aportación técnica documentada: Regresión Logística.
- **Cande:** responsable técnica / responsable de datos / IA responsable (rotación de roles); aportación técnica documentada: Random Forest.
- **Marisol:** responsable de datos / IA responsable / Scrum Master (rotación de roles); aportación técnica documentada: MLPClassifier y experimento adicional de Gradient Boosting.
- **Elena:** IA responsable / Scrum Master / responsable técnica (rotación de roles); aportación técnica documentada: SVM.

### 3. Reparto del trabajo

Estima el reparto **global** del esfuerzo del proyecto (la suma debe ser 100 %):

Yo 25 % · Persona 2 25 % · Persona 3 25 % · Persona 4 25 %

> Reparto igualitario provisional (estimación, no medición de horas ni registro de contribuciones). Corregir si no refleja el esfuerzo real del equipo.

### 4. Preguntas abiertas

1. ¿Qué es lo que **mejor ha funcionado** en el equipo?

   La comparación de varios modelos sobre un conjunto de datos y unas particiones comunes permitió contrastar resultados y seleccionar un candidato con criterios medibles. También quedaron identificadas las aportaciones técnicas de cada integrante.

2. ¿Qué **cambiarías** si repitieras el proyecto? ¿Qué acción de la retrospectiva **sí** cumplisteis y cuál no?

   Mejoraría el seguimiento escrito de tareas y evidencias: dejar registrados los experimentos, las comprobaciones finales y el estado de cada entregable. No dispongo de un acta verificable de retrospectiva que permita afirmar qué acción concreta se cumplió y cuál no; completar con lo acordado realmente por el equipo.

3. ¿Qué has aprendido de tus compañeros y qué les has enseñado?

   He aprendido de mis compañeras a ser más flexible, a aceptar opiniones diferentes y a valorar las pequeñas aportaciones de cada una. También me llevo la experiencia de compartir el trabajo y apoyarnos cuando algo se hace cuesta arriba. Creo que les he aportado compromiso, compañerismo y una actitud positiva para seguir adelante.

4. ¿Hay algo que el docente deba saber sobre la dinámica del equipo?

   La dinámica del grupo ha sido buena durante todo el trabajo. Ha habido una buena coordinación entre las integrantes, comunicación y disposición para ayudarnos cuando ha sido necesario. El reparto de tareas ha sido adecuado y equilibrado, y cada una ha asumido sus responsabilidades, colaborando para alcanzar los objetivos comunes. En general, hemos trabajado en un ambiente de compañerismo y respeto.

5. ¿Rotasteis los roles de verdad? ¿Qué rol te ha costado más y por qué?

   La distribución documentada recoge rotación de responsabilidades entre las integrantes:

- **Montse:** Scrum Master / responsable técnica / responsable de datos (rotación de roles); aportación técnica documentada: Regresión Logística.
- **Cande:** responsable técnica / responsable de datos / IA responsable (rotación de roles); aportación técnica documentada: Random Forest.
- **Marisol:** responsable de datos / IA responsable / Scrum Master (rotación de roles); aportación técnica documentada: MLPClassifier y experimento adicional de Gradient Boosting.
- **Elena:** IA responsable / Scrum Master / responsable técnica (rotación de roles); aportación técnica documentada: SVM.

   La documentación identifica los roles asignados, pero no permite comprobar por sí sola cómo se desarrolló cada rotación en la práctica. Completar cuál fue el rol más difícil y por qué desde la experiencia personal.

### 5. Cómo dar buena retroalimentación
- Habla de **hechos** («el 3/12 entregó las gráficas a tiempo») no de personas («es vago»).
- Distingue **lo que hizo** de **cómo te sentó**.
- Un 1 o un 4 exige un ejemplo. Sin ejemplo, no cuenta.
- El objetivo es **mejorar el trabajo del equipo**, no castigar.

**Firma:** ____________________

---

**Nota de rigor:** Este documento reúne primero la autoevaluación individual y, al final, la coevaluación confidencial conforme al Anexo B. Las valoraciones de la coevaluación son un borrador neutral apoyado en la información disponible; no certifican asistencia, puntualidad, comunicación individual, revisión presencial ni reparto real del esfuerzo. Cada integrante debe revisar y validar su formulario antes de entregarlo al docente.
