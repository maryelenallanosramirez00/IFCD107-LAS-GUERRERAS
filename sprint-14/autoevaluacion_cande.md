# Autoevaluación y coevaluación · Proyecto final AgroVision IA

**Nombre:** Cande
**Responsabilidad en Sprint 14:** Responsable técnica del Sprint 14

## 1. Autoevaluación

**Repaso rápido**

| Pregunta | Mi respuesta |
|---|---|
| ¿La ficha se entregó antes de las 14:30 del día 1 y tiene el go del docente? | Si |
| ¿Los datos son reales, con fuente y licencia, y el script o enlace de descarga funciona? |Si |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | Si|
| ¿El baseline usa una métrica técnica definida antes de mirar resultados? | Si|
| ¿La partición evita fugas (temporal si hay series)? |Si|
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? | Si |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | Sí|
| ¿El repositorio tiene README, requirements.txt y commits de todas las personas? | Si|
| ¿Hemos hecho coevaluación breve y retro? |Si|

**Puntuación orientativa de 1 a 4**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---:|---|---|
| Corrección técnica | 3 | La partición está documentada con GroupShuffleSplit y agrupación por leaf_id; falta confirmar la ejecución integral y revisar los casos problemáticos. | Repetir las comprobaciones de grupos y documentar las limitaciones detectadas. |
| Reproducibilidad | 2 | Se registra SEMILLA = 42 y los tamaños de train, validación y test, pero falta completar la reproducción desde un Colab limpio. | Verificar que los pasos del README permiten repetir la partición y el baseline. |
| Análisis y comunicación al cliente | 3 | Los tamaños de las particiones y las limitaciones de leaf-map están identificados; falta explicar su efecto sobre la confianza en la evaluación. | Añadir una explicación sencilla de por qué la separación por hoja es importante. |
| IA responsable | 3 | La prevención de fuga de datos está recogida como riesgo; falta aportar la comprobación final y valorar el impacto de los identificadores incompletos. | Documentar la evidencia de separación y revisar los grupos con identificadores fallback. |

- **Lo que más me costó fue** comprobar que la partición evita fugas y documentar las limitaciones de los identificadores leaf_id, **porque** requiere coordinación y comprobaciones que deben quedar respaldadas por evidencias.
- **He usado IA para** apoyar la revisión de código y documentación técnica; he comprobado manualmente los tamaños de las particiones y la separación de grupos registrada.

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** Cande  
**Revisado por (yo):** Marisol

**Aportación revisada:** Responsabilidad técnica del proyecto durante el Sprint 14.

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| Ficha del proyecto | ✔ | La documentación del proyecto recoge el problema, el alcance y los objetivos. |
| EDA, partición y baseline | ✔ | Se han documentado el análisis de los datos, la separación por grupos y el baseline inicial. |
| README, backlog y riesgos éticos | ✔ | Se han recogido la planificación, las instrucciones del proyecto y los riesgos principales. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---:|---|
| Corrección técnica | 3 | Ha contribuido al desarrollo de la parte técnica y a la preparación del baseline del proyecto. |
| Reproducibilidad | 3 | Se ha trabajado con notebooks y procedimientos que permiten repetir los análisis; conviene comprobarlos desde un entorno limpio. |
| Análisis y comunicación al cliente | 3 | Ha contribuido a explicar los resultados técnicos y su utilidad para el objetivo del proyecto. |
| IA responsable | 3 | Ha tenido en cuenta las limitaciones técnicas del sistema y la necesidad de evitar predicciones poco fiables. |

- **Lo que está muy bien:** Su aportación técnica permite establecer una base para comparar los futuros modelos.
- **Lo que yo cambiaría, y por qué:** Documentaría con más detalle las instrucciones de ejecución y las dependencias para facilitar la reproducción del trabajo.

