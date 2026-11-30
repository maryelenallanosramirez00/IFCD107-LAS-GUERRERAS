# Plan ético y registro de riesgos

**Proyecto:** AgroVision IA · **Responsable de IA responsable:** Elena (Sprint 14) · **Versión vigente:** S14

> Este documento **actualiza el checklist de IA responsable del Sprint 1** (M8, UD 8.5) para el proyecto final (requisito **R6**).
> Se rellena en el Sprint 14 (plan inicial), se revisa al final del Sprint 15 y se **cierra al final del Sprint 16** (congelación) con evidencias. No es un trámite: cada respuesta debe apoyarse en algo que se pueda comprobar en el repositorio.
> **Cómo se actualiza:** conserva vuestras respuestas del Sprint 1 (columna «S1» si las tenéis), y en cada sprint anota en la columna correspondiente qué ha cambiado y la evidencia.

## Parte A · Checklist ético (versión proyecto final)
Estado: **✔** cumplido con evidencia · **◐** parcial · **✘** no cumplido · **n/a** no aplica (justificar).

### A1. Propósito y proporcionalidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Qué problema resolvemos y para quién? ¿Es necesario usar IA o basta una regla simple? | | ✔ | | | Ficha del proyecto: clasificación orientativa de hojas de tomate para agricultores y técnicos. La visión por computador permite analizar imágenes; se comparará con un baseline. |
| ¿Qué pasa si el modelo falla? ¿Quién sale perjudicado? | | ◐ | | | Ficha y registro de riesgos: una clasificación errónea puede hacer que se retrase la revisión de una planta; afecta al agricultor y al cultivo. |
| ¿Hay usos indebidos previsibles (dual use)? ¿Qué **no** debe hacerse con el resultado? | | ◐ | | | Ficha del proyecto: no usar como diagnóstico definitivo, para recomendar tratamientos ni para clasificar cultivos distintos del tomate o enfermedades fuera de las diez clases. Incorporar a la model card. |

### A2. Datos y privacidad (RGPD / LOPDGDD)
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay **datos personales**? ¿Cuáles? ¿Podemos evitarlos (minimización)? | | ✔ | | | Plan de datos: PlantVillage contiene imágenes de hojas|
| ¿Base legal y finalidad claras? ¿Se informa a las personas? | | ◐ | | | Finalidad definida en la ficha: apoyo orientativo a agricultores y técnicos. No se prevé tratamiento de datos personales; si se incorporan fotos propias, comprobar permisos y condiciones de uso antes de utilizarlas. |
| ¿Datos sensibles (salud, biometría, menores, origen…)? Si sí, ¿justificado y autorizado? | | n/a | | | El proyecto trata imágenes de hojas de tomate, no datos de salud, biometría ni categorías especiales de personas. Revisar las fotografías propias antes de incorporarlas. |
| ¿Se pueden reidentificar personas a partir de los datos o de las salidas del modelo? | | ✔ | | | No se esperan personas en las imágenes|
| ¿Licencia de los datos compatible con el uso? ¿Se ha citado la fuente? | | ✔| | | Plan de datos: PlantVillage en Hugging Face, revisión fijada; licencia declarada CC BY-SA 3.0. Verificar atribución y condiciones aplicables a los ficheros antes de redistribuirlos. |
| ¿Se guardan datos de usuarios en el demostrador? ¿Dónde y cuánto tiempo? | | n/a | | | El demostrador aún no está desarrollado. El diseño previsto no necesita conservar imágenes de usuarios; confirmar y documentar esta decisión al implementarlo en S16. |

### A3. Sesgo y equidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Quién falta o está infrarrepresentado en los datos (sesgo de muestreo)? | | ◐ | | | EDA: PlantVillage contiene imágenes tomadas mayoritariamente en condiciones controladas; pueden faltar condiciones reales de campo, iluminación y fondos variados. |
| ¿Hay variables proxy de atributos protegidos (edad, sexo, origen, discapacidad, ubicación)? | | n/a | | | Las variables del proyecto describen imágenes y clases de enfermedades de tomate; no se utilizan atributos personales protegidos. |
| ¿Se ha medido el rendimiento **por subgrupos** (país, isla, cultivo, ciclo, franja horaria…)? | | ✘ | | | Pendiente: se analizarán métricas por clase y, si existen datos suficientes, por condiciones o procedencia de las fotografías durante la evaluación. |
| ¿Se han aplicado y evaluado medidas de mitigación (reponderar, umbrales, revisión humana)? | | ◐ | | | Ficha: se prevé abstención con aviso «No concluyente» y revisión profesional. La medida y su umbral aún deben validarse con resultados. |

### A4. Transparencia y explicabilidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿El usuario sabe que interactúa con un sistema de IA? (obligatorio en chatbots) | | ✔ | | | Ficha: el demostrador se definirá como herramienta de IA orientativa. Incorporar aviso visible en la interfaz cuando se desarrolle. |
| ¿Se explica qué variables pesan (permutación / SHAP / Grad-CAM) y con qué límites? | | ✘ | | | Pendiente: seleccionar y documentar una técnica de explicación adecuada para imágenes, por ejemplo Grad-CAM, y sus limitaciones. |
| ¿Se muestra la **incertidumbre** (probabilidad, intervalo, «no sé»)? | | ◐ | | | Ficha: está previsto mostrar confianza y «No concluyente» por debajo de un umbral validado. La implementación y validación quedan pendientes. |
| ¿Existe *model card* con usos previstos, límites y métricas? | | ✘ | | | Pendiente de crear y completar cuando se seleccione el candidato en S15. |

### A5. Supervisión humana y robustez
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay una persona que revisa las decisiones importantes y puede corregir? | | ◐ | | | Ficha: el resultado es orientativo y se recomienda revisión de un técnico agrícola; concretar el flujo de revisión en el demostrador. |
| ¿Qué ocurre con entradas fuera de distribución, errores del usuario o eventos atípicos? | | ◐ | | | Ficha: limitar el alcance a hojas de tomate y diez clases; definir validaciones para imágenes no válidas o fuera de alcance durante el desarrollo. |
| ¿Se ha probado con datos reales distintos a los de entrenamiento (generalización)? | | ✘ | | | Pendiente: se reservarán fotografías propias, con permiso, para una prueba externa en S16. |
| ¿Hay riesgo de sobreconfianza del usuario en la salida del modelo? ¿Cómo se avisa? | | ◐ | | | Ficha: evitar presentar la salida como diagnóstico, mostrar confianza y recomendar revisión profesional cuando no sea concluyente. |

### A6. Impacto y sostenibilidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Impacto social, laboral o ambiental (coste de cómputo, energía)? | | ◐ | | | El sistema pretende apoyar la priorización, no sustituir al técnico. Se ha realizado una prueba preliminar de MobileNetV2 de 100 imágenes en GPU Tesla T4 (5,03 s por una época); falta medir el coste de los entrenamientos completos. |
| ¿Se ha elegido el modelo más simple que cumple el objetivo? | | ✘ | | | Aún no se ha seleccionado el candidato; la comparación y decisión se documentarán en el registro de experimentos de S15. |

## Parte B · Clasificación normativa preliminar
| Cuestión | Respuesta y justificación |
|---|---|
| ¿Trata datos personales? ¿De qué tipo? | No se prevé tratar datos personales: el conjunto utilizado contiene imágenes de hojas de tomate y etiquetas de clase. Antes de incorporar fotografías propias se comprobará que no incluyan personas ni metadatos identificativos. |
| Base legal / finalidad (si aplica) | La finalidad es clasificar de forma orientativa hojas de tomate para ayudar a priorizar revisiones agrícolas. Al no preverse datos personales, no se identifica actualmente una base legal RGPD aplicable al conjunto. Si se incorporan datos personales, habrá que determinar la base legal y facilitar la información correspondiente antes de tratarlos. |
| ¿Necesitaría una evaluación de impacto (EIPD)? | En principio no se prevé necesaria, porque el uso definido no implica tratamiento previsto de datos personales ni evaluación de personas. Esta conclusión debe revisarse si cambia el alcance o se incorporan datos personales y antes de cualquier tratamiento de ese tipo. |
| **Nivel de riesgo AI Act:** inaceptable · alto · limitado (obligaciones de transparencia) · mínimo | Preliminarmente, mínimo: herramienta de apoyo agrícola que clasifica imágenes de hojas y no toma decisiones sobre personas ni pertenece, según el uso previsto actual, a los ámbitos de alto riesgo.|
| Obligaciones que se derivan (transparencia, supervisión humana, documentación…) | Documentar finalidad, datos, métricas, limitaciones y riesgos; informar de que el resultado procede de IA y es orientativo; mostrar incertidumbre y facilitar revisión por un técnico. Revisar las obligaciones aplicables según la clasificación normativa definitiva. |
| ¿El sistema toma o apoya **decisiones sobre personas**? (educación, empleo, servicios esenciales…) | No. Apoya la priorización de hojas o plantas para revisión agrícola; no evalúa ni decide sobre el acceso, derechos o servicios de personas. |

*Orientación general (verifica el calendario y el texto vigente con el docente antes de fijar la clasificación): un sistema que solo predice demanda agregada suele ser de riesgo **mínimo**; un chatbot que informa a personas tiene obligaciones de **transparencia** (riesgo limitado); un sistema que evalúe o decida sobre el acceso de personas a la educación, al empleo o a servicios esenciales entra en el ámbito de **alto riesgo**.*

## Parte C · Registro de riesgos
**Probabilidad (P)** y **impacto (I)** de 1 (bajo) a 3 (alto). **Nivel = P × I:** 1-2 bajo · 3-4 medio · 6-9 alto (los altos requieren mitigación evaluada).

| ID | Riesgo (qué puede ir mal y a quién afecta) | Tipo (datos / modelo / uso / legal / técnico) | P | I | Nivel | Medida de mitigación | Responsable | Estado (abierto / mitigado / aceptado) | **Cómo se evaluó la mitigación** (prueba, métrica, resultado) |
|---|---|---|---|---|---|---|---|---|---|
| R-01 | Las imágenes de PlantVillage se tomaron mayoritariamente en condiciones controladas y el modelo puede fallar en fotos de campo; agricultores podrían confiar en una clasificación incorrecta. | datos / modelo | 3 | 3 | 9 | Evaluar fotografías propias autorizadas, con fondos e iluminación variados; comparar resultados externos con el test y comunicar la limitación. | Marisol | abierto | | |
| R-02 | Algunas de las diez clases de tomate pueden estar menos representadas y el modelo podría reconocer peor esas enfermedades; agricultores de esas situaciones recibirían más errores. | datos / modelo | 2 | 3 | 6 | Revisar el número de imágenes por clase en el EDA; informar métricas por clase, especialmente recall y F1, y estudiar medidas de mitigación si se confirma desequilibrio. | Montse | abierto | | |
| R-03 | El modelo puede confundir una enfermedad con otra o con la clase sana; el agricultor podría retrasar una revisión profesional. | modelo / uso | 2 | 3 | 6 | Analizar matriz de confusión y errores por clase; validar un umbral de abstención y mostrar «No concluyente» cuando no exista confianza suficiente. | Elena | abierto | | |
| R-04 | Una imagen de otra planta, una enfermedad no incluida o una fotografía borrosa puede recibir una de las diez clases aunque esté fuera del alcance; el usuario podría interpretar el resultado como válido. | uso / técnico | 3 | 3 | 9 | Limitar explícitamente el uso a hojas de tomate y diez clases; validar formato y calidad de imagen y advertir que las entradas fuera de alcance no se diagnostican. | Cande | abierto | | |
| R-05 | La licencia y las condiciones de atribución de los archivos descargados podrían no permitir una redistribución o reutilización concreta; el equipo podría publicar material sin cumplir las condiciones. | legal | 2 | 3 | 6 | Mantener identificada la fuente y revisión del dataset; verificar licencia, atribución y condiciones de los archivos antes de redistribuir imágenes o derivados. | Marisol | abierto | | |

**Ejemplos de riesgos según el brief (no los copies: adáptalos con vuestras cifras):**
- *Brief 1 / 4 (series):* rotura de la serie por un suceso atípico; uso de la previsión para restringir el acceso o discriminar mercados; errores de sobrepredicción con coste en infraestructura.
- *Brief 2 (cultivos):* fotos de laboratorio con fondo uniforme que no generalizan; sobreconfianza en un diagnóstico que es solo orientativo; sesgo por cultivos o enfermedades infrarrepresentadas.
- *Brief 3 (asistente FP):* alucinaciones y desinformación al alumnado; falta de transparencia sobre el asistente; que se use para tomar decisiones sobre personas; datos personales en las preguntas de los usuarios.
- *Libre:* ______

## Parte D · Cierre (final del Sprint 16)
- ¿Qué riesgos altos quedaron mitigados y con qué evidencia? ______
- ¿Qué riesgos **residuales** aceptamos y se comunican al cliente? ______
- Limitaciones y usos no permitidos (pasan a la *model card* y a la memoria): ______
- Fecha y firmas del responsable de IA responsable y del equipo: ______
