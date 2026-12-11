# Autoevaluación individual · AgroVisión IA · Sprint 16

**Integrante:** Cande · **Equipo:** Las Guerreras · **Fecha:** 10/12/2026

## 1. Autoevaluación

**Nombre:** Cande

**Responsabilidad en Sprint 16:** responsable técnica / responsable de datos / IA responsable (rotación de roles).

**Modelo/experimento asignado:** Random Forest.

Esta valoración se redacta a partir de las responsabilidades y aportaciones documentadas del proyecto. Las respuestas reflejan el estado de las tareas y las evidencias disponibles en el momento de la revisión.

### Repaso rápido

| **Pregunta** | **Mi respuesta** |
|---|---|
| ¿La evaluación en test se hizo una sola vez, con gráficos y análisis de errores? | **Sí** — La evaluación final se realizó sobre el conjunto de test, reservado para la comprobación final. Se documentaron las métricas y el análisis de errores. |
| ¿Hay rendimiento por subgrupos y una mitigación aplicada y medida? | **A medias** — Se han identificado limitaciones y riesgos del sistema, pero no dispongo de evidencia suficiente para afirmar que todas las mitigaciones por subgrupos estén aplicadas y medidas. |
| ¿El registro de riesgos está cerrado y hay clasificación RGPD / AI Act justificada? | **A medias** — Se ha trabajado en la documentación de riesgos y en las consideraciones de IA responsable. Queda pendiente comprobar que el registro esté completamente cerrado y que la clasificación RGPD / AI Act esté justificada en todos sus apartados. |
| ¿El demostrador funciona desde cero, gestiona entradas erróneas y avisa de la incertidumbre? | **A medias** — El demostrador se ha ejecutado y probado en un entorno local, y se han comprobado las validaciones y las predicciones. No doy por acreditada una prueba completa desde cero realizada por otra persona ni todas las comprobaciones de incertidumbre. |
| ¿Hay pruebas (`pytest -q`) y vídeo plan B? | **Sí** — Se ejecutaron las pruebas automatizadas con resultado de 21 pruebas superadas y se preparó un vídeo de demostración como alternativa. |
| ¿`requirements.txt` con versiones y README probado por otra persona del equipo? | **A medias** — Se ha revisado la documentación de dependencias y se han actualizado las referencias a Python 3.11.15. No consta una comprobación completa del README realizada por otra persona del equipo. |
| ¿Model card y memoria (10–15 páginas) en PDF dentro de `docs/`? | **A medias** — Existe documentación de la model card. Queda pendiente verificar que la memoria final en PDF cumple la extensión solicitada y está correctamente ubicada en `docs/`. |
| ¿Etiqueta `v1.0-entrega` creada antes de las 14:30? | **A medias** — La etiqueta `v1.0-entrega` está publicada en GitHub. Sin embargo, no se dispone de una comprobación que permita acreditar que se creó antes de las 14:30.
| ¿Cada integrante ha entregado su coevaluación? | **No aplicable en esta autoevaluación** — Esta pregunta corresponde a la coevaluación del equipo y no permite verificar las entregas individuales de las demás integrantes. |

### Puntuación personal de 1 a 4

| **Criterio** | **Mi puntuación (1–4)** | **Por qué (una frase)** | **Qué haría para subir un punto** |
|---|---:|---|---|
| Corrección técnica | 3 | He trabajado en Random Forest y en responsabilidades técnicas y de datos dentro del desarrollo conjunto. | Revisar las transformaciones y resultados del modelo con una lista de comprobación común. |
| Reproducibilidad | 3 | Se registraron versiones, semillas y particiones; no está acreditada una reproducción completa por otra compañera desde cero. | Ejecutar el proyecto desde un entorno limpio siguiendo el README y anotar incidencias. |
| Análisis y comunicación al cliente | 3 | Los resultados de Random Forest se compararon con los demás modelos para valorar el candidato final. | Explicar con mayor claridad qué errores comete el modelo y cómo afectan a su uso. |
| IA responsable | 3 | El proyecto recoge riesgos y limitaciones; no consta cerrada toda la evidencia de mitigación medida y clasificación normativa. | Relacionar cada riesgo con una medida, una métrica de seguimiento y una evidencia de eficacia. |

### Reflexión personal

- **Lo que más me costó fue** preparar y comprobar la parte técnica del flujo de datos y modelos, **porque** era importante mantener coherencia entre las particiones, las características y las evaluaciones.

- **He usado IA para** resolver dudas, apoyar la documentación y revisar explicaciones; **lo que he comprobado a mano es** los datos, las métricas y los resultados que se incorporaron al proyecto.

---

**Firma:** ____________________

**Nota:** Esta autoevaluación recoge mi valoración individual del trabajo realizado durante el Sprint 16. Las respuestas «A medias» indican que existe trabajo realizado, pero que todavía falta alguna comprobación o evidencia para considerar el requisito completamente acreditado.
