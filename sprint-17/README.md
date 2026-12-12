# Sprint 17 · La defensa de AgroVisión IA

> Documentación de cierre del proyecto del equipo **Las Guerreras**. Este README organiza la entrega del Sprint 17, identifica las evidencias técnicas de referencia y permite comprobar qué está preparado y qué sigue pendiente. No se marcará como realizada ninguna prueba, ensayo o entrega que no tenga evidencia.

## 1. Objetivo del Sprint 17

Presentar AgroVisión IA ante un tribunal no técnico mediante una defensa clara, breve y basada en evidencias.

Al finalizar, el tribunal debe comprender:

- Qué problema aborda el proyecto.
- Qué solución se ha desarrollado y cómo funciona.
- Qué resultados se han obtenido y qué significan.
- Qué recomendamos hacer y cuáles son los límites del sistema.
- Qué riesgos permanecen abiertos y por qué no debe utilizarse como diagnóstico definitivo.

La defensa debe explicar el valor del proyecto sin exagerar sus capacidades ni atribuir al demostrador resultados que solo se obtuvieron en experimentos.

## 2. Requisitos oficiales de la entrega

La ficha de trabajo del docente establece los siguientes elementos:

| Elemento | Requisito |
|---|---|
| Presentación | PDF de un máximo de 12 diapositivas |
| Mensaje principal | Una frase que se entienda en unos 20 segundos; aparece al inicio y se recupera en el cierre |
| Storytelling | Audiencia, mensaje, pirámide, arco narrativo y storyboard cumplimentados |
| Revisión | Apartado «Revisión con la rúbrica» completado en la plantilla |
| Defensa oral | Todas las personas del equipo de defensa intervienen y responden al menos una pregunta |
| Demostración | Aplicación probada antes de la defensa |
| Plan B | Vídeo de respaldo accesible y comprobado |
| Coherencia | Todas las cifras coinciden con la memoria técnica y los resultados de Sprint 16 |
| Nivel estándar | Cuatro términos técnicos explicados en lenguaje sencillo |
| Nivel estándar | Tres acciones priorizadas y tres riesgos con sus medidas |
| Nivel estándar | Diez preguntas probables, con respuesta y persona responsable |
| Nivel estándar | Declaración del uso de IA |
| Ensayo | Ensayo general cronometrado dentro del tiempo asignado |

**Fecha límite:** el PDF debía subirse antes de las 8:30 del 14/12/2026.

La defensa del día 2 se realiza en el turno asignado por el docente, con una duración indicada de entre 13 y 22 minutos según el equipo. No debe confundirse este intervalo con una duración fija de 12 minutos.

Referencias oficiales:

- [Reto Sprint 17 · Una página](https://github.com/cCoolBoox/IFCD107-alumnado/blob/main/sprints/S17/3_Reto/1_Trabajar/Reto_Sprint_17_una_pagina.md)
- [Carpeta oficial del Sprint 17](https://github.com/cCoolBoox/IFCD107-alumnado/tree/main/sprints/S17)

## 3. Entregables de esta carpeta

La ficha resumida del docente indica que los archivos principales deben estar dentro de `sprint-17/`.

| Archivo | Función |
|---|---|
| `presentacion_defensa.pdf` | Presentación final, máximo 12 diapositivas |
| `plantilla_storytelling.md` | Relato, pirámide, arco, storyboard y revisión con rúbrica |
| `autoevaluacion_cande.md` | Autoevaluación individual |
| `autoevaluacion_elena.md` | Autoevaluación individual |
| `autoevaluacion_marisol.md` | Autoevaluación individual |

La entrega mínima descrita por el docente es el PDF, la plantilla de storytelling y una autoevaluación por persona.

Para completar el nivel estándar se prepararán también:

- `guion_defensa.md`: orden, tiempos, intervenciones y transiciones.
- `preguntas_tribunal.md`: diez preguntas probables, respuestas y responsable.
- `plan_demo_y_plan_b.md`: procedimiento de demostración, comprobaciones y vídeo de respaldo.
- `revision_final_entrega.md`: control final de requisitos y evidencias.

Estos documentos de apoyo no sustituyen los entregables expresamente solicitados por el docente.

## 4. Proyecto y resultados técnicos de referencia

AgroVisión IA es un prototipo académico que clasifica imágenes de hojas de tomate en diez clases.

El flujo utilizado es:

1. **MobileNetV2** extrae características visuales de cada imagen.
2. La extracción produce un vector de **1.280 características** por imagen.
3. Un Pipeline de **StandardScaler + Regresión Logística** realiza la clasificación multiclase.

### Datos utilizados

| Conjunto | Imágenes |
|---|---:|
| Entrenamiento | 11.612 |
| Validación | 2.914 |
| Test | 3.634 |
| **Total** | **18.160** |

### Evaluación final del conjunto TEST

Los siguientes valores proceden de la evaluación del modelo candidato guardado en Sprint 16:

| Métrica | Resultado |
|---|---:|
| Accuracy | 94,28 % |
| Precisión macro | 92,52 % |
| Recall macro | 93,03 % |
| F1 macro | 92,70 % |
| ROC-AUC macro OvR | 99,69 % |
| Imágenes evaluadas | 3.634 |
| Predicciones correctas | 3.426 |
| Predicciones incorrectas | 208 |

**Cómo comunicar estos resultados:**

El 94,28 % de accuracy representa la proporción total de imágenes correctamente clasificadas en TEST.

El F1 macro (92,70 %) resume el equilibrio entre precisión y recall dando el mismo peso a cada clase.

El ROC-AUC macro OvR (99,69 %) mide la capacidad de separación por clase en el esquema uno contra el resto; no es la confianza de una predicción individual.

### Comparación de modelos y selección

En la validación cruzada agrupada de cinco particiones, el registro de Sprint 15 muestra:

| Modelo | F1 macro medio | Tiempo registrado |
|---|---:|---:|
| Regresión Logística | 0,9257 | 33,15 s |
| MLPClassifier | 0,9243 | 105,36 s |
| SVM | 0,9064 | 443,78 s |
| Random Forest | 0,7441 | 258,68 s |

Se seleccionó Regresión Logística por su F1 macro medio ligeramente superior al de MLPClassifier y por el menor tiempo registrado.

Los tiempos corresponden a esa ejecución experimental y no deben presentarse como tiempos universales.

### Precaución sobre el ajuste experimental de umbral

En Sprint 16 se estudió experimentalmente un umbral de 0,46 para la clase Early blight usando predicciones OOF del conjunto de entrenamiento.

Ese experimento obtuvo recall 74,88 % para dicha clase y F1 macro 92,81 %.

**El ajuste no está integrado en el demostrador entregado.** La aplicación utiliza las predicciones del Pipeline de Regresión Logística sin aplicar ese umbral.

Por tanto, las métricas principales de TEST que deben comunicarse como resultado del modelo evaluado son las de la tabla anterior, no las del experimento de umbral.

## 5. Límites y uso responsable

AgroVisión IA es una herramienta experimental de clasificación orientativa. No es un sistema de diagnóstico agronómico validado para uso profesional.

- Solo contempla las diez clases del conjunto de datos utilizado.
- No se ha acreditado generalización con fotografías externas de explotaciones o condiciones reales de campo.
- El conjunto PlantVillage contiene imágenes que no representan necesariamente la variedad de fondos, cámaras, iluminación, cultivos y condiciones de captura reales.
- No se ha validado un detector de imágenes desconocidas ni un mecanismo de abstención fiable. Una imagen ajena a las diez clases podría recibir una de las etiquetas conocidas.
- Las probabilidades del clasificador no están demostradas como calibradas. Los niveles visuales de confianza del demostrador son orientativos, no garantías de acierto.
- Early blight (tizón temprano) presentó el recall más bajo en TEST: 74,42 % antes del ajuste experimental no integrado.
- No se ha medido una reducción real del tiempo de detección, ahorro económico, impacto laboral ni consumo energético.
- No debe utilizarse para emitir diagnósticos definitivos, prescribir tratamientos ni sustituir la valoración de personal agronómico cualificado.

### Riesgos que deben comunicarse

| Riesgo | Situación documentada | Medida |
|---|---|---|
| Falta de generalización a fotografías de campo | No hay evaluación externa acreditada | Limitar el uso a demostración y evaluación experimental |
| Diferencias de rendimiento entre clases | Early blight es la clase más débil | Mostrar métricas por clase |
| Confusión entre enfermedades o estados | Hay 208 errores en TEST | Exigir revisión humana |
| Entradas desconocidas o fuera de alcance | No se ha acreditado detector de desconocidos | Advertir que solo se contemplan diez clases |
| Trazabilidad de licencia y atribución | La referencia exacta de la fuente queda pendiente de contraste | Completar la referencia y comprobar las condiciones aplicables |

Los riesgos del proyecto no deben marcarse como mitigados o cerrados sin una prueba que demuestre la eficacia de la medida.

En la documentación de Sprint 16, los cinco riesgos principales permanecen abiertos.

## 6. Demostrador y reproducibilidad

El código del demostrador y sus instrucciones se encuentran en `sprint-16/demostrador/`.

La guía específica es `README_demostrador.md`.

La aplicación se ejecuta con Streamlit. El procedimiento documentado para un entorno autorizado es:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Antes de ejecutar, hay que situarse en la carpeta del demostrador y utilizar un intérprete compatible con las dependencias fijadas.

La guía del demostrador indica Python 3.11.x y `scikit-learn==1.6.1`; no se debe asumir que cualquier instalación de Python sirve.

En equipos administrados, no instalar paquetes ni modificar políticas sin autorización.

La primera carga de MobileNetV2 DEFAULT puede requerir conexión a Internet si los pesos no están en caché.

**Estado de la demostración:** las instrucciones de ejecución no equivalen a una prueba realizada.

Antes de la defensa se debe registrar la ejecución real, las versiones del entorno, el resultado de las pruebas automáticas y la comprobación de una imagen válida.

También debe abrirse y comprobarse el vídeo de respaldo en el equipo que se utilizará para exponer.

[Ver vídeo de AgroVisión IA](https://drive.google.com/file/d/1xqIx0ZZXjnj0vfSwjlglQhks_Py41dlY/view)

## 7. Equipo y defensa oral

El proyecto se desarrolló como trabajo colaborativo de **Las Guerreras**.

La documentación técnica de Sprint 16 registra la participación de Montse, Cande, Marisol y Elena en el desarrollo del proyecto y la comparación de modelos.

Para la defensa oral se ha previsto la participación de **Cande, Marisol y Elena**.

El guion definitivo debe indicar qué diapositivas presenta cada una, quién realiza la demostración, quién responde cada pregunta y cómo se cubre el requisito del docente de que todas las personas que integran el equipo de defensa intervengan y respondan al menos una pregunta.

No se atribuirán intervenciones, ensayos ni tareas individuales sin confirmación de las participantes.

Las autoevaluaciones deben describir contribuciones propias y aportar evidencias concretas.

## 8. Declaración del uso de IA

El proyecto utiliza técnicas de inteligencia artificial como parte de su propio desarrollo: MobileNetV2 para extracción de características y Regresión Logística para clasificación.

Además, si se han utilizado herramientas de IA generativa para preparar textos, revisar documentación, organizar la presentación o ensayar respuestas, debe declararse de forma transparente en la plantilla y/o guion, indicando para qué se utilizaron y qué contenidos fueron revisados por el equipo.

No se debe afirmar que se utilizó o no se utilizó una herramienta concreta sin comprobarlo con las integrantes.

## 9. Fuentes internas de referencia

La documentación de defensa debe mantener coherencia con las evidencias técnicas de los sprints anteriores:

- `sprint-15/registro.csv`
- `sprint-15/resultados_test_final.csv`
- `sprint-16/README.md`
- `sprint-16/notebooks/04_evaluacion.ipynb`
- `sprint-16/docs/model_card.md`
- `sprint-16/docs/riesgos_eticos.md`
- `sprint-16/demostrador/README_demostrador.md`

Si hay discrepancias entre borradores antiguos de Sprint 17 y las evidencias técnicas finales, prevalecen los resultados contrastados de Sprint 15 y Sprint 16.

Cualquier cambio posterior debe quedar justificado y respaldado por una nueva evidencia.

## 10. Control final antes de cerrar la entrega

- [ ] PDF definitivo guardado como `presentacion_defensa.pdf`.
- [ ] PDF con 12 diapositivas o menos.
- [ ] Títulos-conclusión y una idea principal por diapositiva.
- [ ] Mensaje único en la apertura y en el cierre.
- [ ] Cifras verificadas contra la evaluación final y la memoria técnica.
- [ ] Pirámide, arco narrativo y storyboard completados.
- [ ] Revisión con la rúbrica completada en la plantilla.
- [ ] Una autoevaluación por persona, con evidencias y sin afirmaciones no verificadas.
- [ ] Cuatro términos técnicos explicados en lenguaje sencillo.
- [ ] Tres acciones priorizadas y tres riesgos con medidas comunicadas.
- [ ] Diez preguntas con respuesta y responsable.
- [ ] Uso de IA declarado de forma fiel.
- [ ] Demostrador probado en el entorno de la defensa.
- [ ] Vídeo de respaldo abierto y comprobado.
- [ ] Ensayo general cronometrado y mejoras registradas.
- [ ] Todos los archivos principales subidos dentro de `sprint-17/`.
