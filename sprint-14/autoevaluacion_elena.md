# Autoevaluación y coevaluación · Proyecto final AgroVision IA

**Nombre:** Elena
**Responsabilidad en Sprint 14:** Responsable de IA responsable del Sprint 14
## 1. Autoevaluación

**Repaso rápido**

| Pregunta | Mi respuesta |
|---|---|
| ¿La ficha se entregó antes de las 14:30 del día 1 y tiene el go del docente? | Si |
| ¿Los datos son reales, con fuente y licencia, y el script o enlace de descarga funciona? |Si |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | Si |
| ¿El baseline usa una métrica técnica definida antes de mirar resultados? | Si |
| ¿La partición evita fugas (temporal si hay series)? |Si |
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? | Si |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | Sí |
| ¿El repositorio tiene README, requirements.txt y commits de todas las personas? | Si |
| ¿Hemos hecho coevaluación breve y retro? | Si|

**Puntuación orientativa de 1 a 4**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---:|---|---|
| Corrección técnica | 3 | El baseline registra F1-macro 0,0442 y accuracy 0,2834 con DummyClassifier; falta confirmar la ejecución completa en Colab limpio. | Reiniciar y ejecutar el notebook completo y conservar la salida de resultados. |
| Reproducibilidad | 2 | La métrica y los resultados están documentados, pero aún hay que comprobar que el README permite reproducirlos sin ayuda adicional. | Completar y probar las instrucciones de reproducción con otra integrante. |
| Análisis y comunicación al cliente | 3 | El baseline ofrece una referencia inicial y el proyecto define una métrica técnica y otra de negocio; falta explicar claramente qué significa el resultado inicial. | Añadir una interpretación sencilla del baseline y de por qué se comparará con otros modelos. |
| IA responsable | 3 | Se han registrado cinco riesgos específicos con probabilidad, impacto, mitigación y responsables; falta evaluar las medidas con evidencias en los siguientes sprints. | Acordar cómo se comprobará la eficacia de las mitigaciones y registrar los resultados. |

- **Lo que más me costó fue** concretar riesgos específicos y relacionarlos con medidas de mitigación verificables, **porque** requiere coordinación y comprobaciones que deben quedar respaldadas por evidencias.
- **He usado IA para** apoyar la elaboración y revisión del baseline, la documentación y el registro de riesgos; he comprobado manualmente las métricas y los resultados registrados.

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** Elena  
**Revisado por (yo):** Montse

**Aportación revisada:** Responsabilidad de IA responsable y documentación de riesgos.

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| Ficha del proyecto | ✔ | La documentación del proyecto recoge el problema, el alcance y los objetivos. |
| EDA, partición y baseline | ✔ | Se han documentado el análisis de los datos, la separación por grupos y el baseline inicial. |
| README, backlog y riesgos éticos | ✔ | Se han recogido la planificación, las instrucciones del proyecto y los riesgos principales. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---:|---|
| Corrección técnica | 3 | Ha contribuido a que el proyecto tenga en cuenta las limitaciones y posibles errores de clasificación. |
| Reproducibilidad | 3 | Ha colaborado en documentar las condiciones y precauciones necesarias para interpretar los resultados del sistema. |
| Análisis y comunicación al cliente | 3 | Ha ayudado a explicar que la herramienta ofrece resultados orientativos y no sustituye un diagnóstico profesional. |
| IA responsable | 4 | Ha identificado riesgos específicos, como errores de clasificación, imágenes no válidas y falta de generalización a condiciones reales. |

- **Lo que está muy bien:** Ha dado importancia a la seguridad de uso, la transparencia y los límites del sistema.
- **Lo que yo cambiaría, y por qué:** Concretaría cómo se comprobará el umbral de confianza y cuándo la aplicación debe mostrar «No concluyente».

