# Error documentado · Las Guerreras · el demostrador no avisa de que la imagen no es una hoja de tomate

Fecha: 13/12/2026 · Repo: `maryelenallanosramirez00/IFCD107-LAS-GUERRERAS` · `main` en `63670c6` (13/12, 17:13 UTC); el visto bueno del mismo día se hizo sobre `4f96002`. El demostrador (`sprint-16/demostrador/`) no ha cambiado desde `8823aad`.
Estado: **error del equipo, sin arreglar a propósito** (decisión del docente: se documenta tal cual). No se ha tocado el repo.
Convención: **[Hecho]** = visto o medido; **[Inferencia]** = deducido, no comprobado.

## 1. Qué se vio
**[Hecho, captura del docente]** Al subir el logo de EDUCAM (fondo crema, no es una hoja) y pulsar «Analizar», la app muestra «Virus del rizado amarillo de la hoja del tomate», «Fiabilidad orientativa: 100,0 %», «Probabilidad máxima del modelo 100,0 %», «Nivel orientativo: Alta», y la barra de esa clase llena. No aparece ningún aviso (el único aviso posible en `app.py` sale de `aviso_incertidumbre`, que está vacío con probabilidad ≥ 0,80 y margen ≥ 0,10). La imagen se rotula «Hoja analizada».

## 2. Reproducción: lo que pude y lo que no
- **[Hecho]** Clon limpio de GitHub, entorno con las versiones fijadas de `requirements.txt` (scikit-learn 1.6.1, torch 2.6.0, torchvision 0.21.0). `pytest -q` desde `sprint-16/demostrador/`: **21 pasan**. Ninguna de esas pruebas usa una imagen que no sea hoja (`grep` de «logo», «fuera», «desconoc» en `tests/`: sin resultados).
- **[Hecho, medido por el docente en su equipo, 13/12 22:51 UTC]** Con el modelo y los pesos reales (`guerreras_reproducir_fuera_dominio.py`, clon limpio en `main`, «Already up to date», entorno `C:\Users\agarc\.ifcd107\guerreras`):

| Imagen | Clase que devuelve | Prob. | Nivel | Aviso |
|---|---|---:|---|---|
| `Educam.png` real (la del docente) | Virus del rizado amarillo | 99,99 % | Alta | ninguno |
| Logo crema sintético (1849×1038) | Virus del rizado amarillo | 100,00 % | Alta | ninguno |
| Verde liso (60,140,50) | Araña roja de dos puntos | 99,92 % | Alta | ninguno |
| Gris liso (128,128,128) | Tizón tardío | 82,76 % | Alta | ninguno |
| Blanco liso | Virus del rizado amarillo | 99,97 % | Alta | ninguno |
| Ruido de color (no vegetal) | Moho de la hoja | 100,00 % | Alta | ninguno |
| Foto del docente `1137510818414511977.jpg` (el docente adjuntó después una imagen que parece ser esta: una hoja de ejercicios «Multiplication Facts»; identidad no confirmada) | Mancha foliar por Septoria | 100,00 % | Alta | ninguno |

  **Siete de siete** entradas, ninguna hoja de tomate, reciben una de las diez enfermedades con nivel «Alta» y sin ningún aviso. La captura original mostraba 100,0 % (redondeo de la app); el script da 99,99 % para el mismo fichero.
  Límite: tabla copiada del terminal del docente, no ejecutada por mí. **[Pendiente]** El docente adjuntó una hoja de ejercicios de multiplicación y es probable que sea la del `.jpg`, pero no lo ha confirmado.
- **[Límite, antes de esa medida]** Yo **no pude reproducir el caso de extremo a extremo (foto → predicción)** en este entorno. `analizar_imagen` descarga los pesos de MobileNetV2 de `download.pytorch.org`, y el proxy de este entorno los bloquea (403). Los pesos de Hugging Face no son los mismos (no son los de torchvision `DEFAULT`) y las características 1.280 serían distintas, así que no los he sustituido. Los resultados con el modelo real son los de la tabla anterior, medidos en el equipo del docente.
- **[Hecho]** Sí medí el clasificador final (`modelo/agrovision_modelo_final.joblib`) sobre sus propias características, sin imágenes:

| Entrada al clasificador | n | Prob. máxima: mediana | ≥ 0,99 | ≥ 0,9999 |
|---|---:|---:|---:|---:|
| Test real de PlantVillage (`sprint-15/datos/caracteristicas_agrovision.npz`) | 3.634 | 1,0000 | 84,6 % | 67,0 % |
| Sintético: ruido con media y desviación del entrenamiento | 1.000 | 0,76 | 9,9 % | 0,3 % |
| Sintético: ruido con el doble de desviación | 1.000 | 0,96 | 35,8 % | 11,0 % |
| Sintético: columnas barajadas (mismas marginales) | 1.000 | 0,82 | 14,5 % | 1,8 % |

  Lectura: **[Hecho]** una probabilidad de 0,99 o más es lo normal en hojas reales (84,6 %), y también la dan vectores que no corresponden a ninguna hoja. **[Inferencia]** por tanto el número del clasificador no sirve por sí solo para detectar una imagen que no es hoja, y un umbral de «Alta» (≥ 0,80) no lo evitaría. Ojo: los vectores sintéticos no son características de imágenes reales; solo ilustran que el clasificador no se abstiene.
- **[Hecho]** El cuaderno del propio equipo (`sprint-16/notebooks/04_evaluacion.ipynb`) ya muestra errores con confianza de hasta 0,99999996 en la clase equivocada, incluso con hojas reales.
- **Script para reproducir en el equipo del docente:** `guerreras_reproducir_fuera_dominio.py` (en esta misma carpeta). Genera logo crema, verde liso, gris liso, blanco y ruido, y acepta además la ruta de `Educam.png`. Lo ejecutó el docente con pesos reales (tabla anterior); yo solo probé que corre con un extractor sin pesos.

## 3. Causa en el código (leído, `sprint-16/demostrador/`)
- **[Hecho]** `app.py`: tras subir el fichero solo comprueba que no esté vacío, que no pese más de 10 MB, que `PIL` lo abra y que no pase de 25 millones de píxeles. Después llama a `analizar_imagen(imagen)`. No mira si hay una hoja.
- **[Hecho]** `logica.py`: `analizar_imagen` = `abrir_imagen` (formato, tamaño) → `extraer_caracteristicas` (MobileNetV2, 1.280 valores) → `predecir_caracteristicas`. Esta última siempre devuelve la clase de mayor probabilidad de las diez; el único aviso posible es `Baja` (< 0,55), `Media` (< 0,80) o margen entre las dos primeras < 0,10. No hay clase «desconocida», umbral de abstención, comprobación de distancia a los datos de entrenamiento ni detector de «no es una hoja».
- **[Hecho]** El modelo es un `StandardScaler` + `LogisticRegression` de diez clases entrenado solo con PlantVillage (18.160 imágenes de tomate, 10 clases). Una regresión logística softmax reparte siempre 100 % entre las clases que tiene.
- **[Inferencia, no medida]** Que el logo y el blanco caigan en «rizado amarillo» no tiene explicación agronómica: es la clase con más muestras (1.100 de 3.634 en test); que el verde liso dé «araña roja» (clase de hojas amarillentas/moteadas) tampoco. No he comprobado el porqué de cada clase.

## 4. Lo que el equipo ya declaraba
- **[Hecho]** `sprint-16/docs/model_card.md` §2: «Usos fuera de alcance: … clasificación de otros cultivos o especies». §7: «No hay un umbral de abstención ni calibración de confianza validada».
- **[Hecho]** `sprint-16/docs/riesgos_eticos.md`: fila «entradas fuera de distribución» con **✘** («No se ha acreditado un detector de imágenes desconocidas…») y riesgo **R-04** (impacto 9, «alto», estado **abierto**): una imagen de otra planta «puede recibir forzosamente una de las clases conocidas».
- **[Hecho]** `sprint-17/preguntas_tribunal.md` (pregunta 8) y `sprint-17/README.md` (l. 158) lo reconocen: «No tenemos acreditado un detector de imágenes desconocidas».
- **[Hecho]** La app **no** lo dice donde lo ve el usuario: el texto de la página es «Analiza una hoja de tomate» y «Sube una fotografía nítida…»; el aviso de uso responsable solo habla de que los niveles son orientativos. Y el resultado de la captura se rotula «Hoja analizada» con «Nivel orientativo: Alta».
- Es, pues, una limitación **declarada en documentos pero no implementada ni avisada en la interfaz**.

## 5. Lo que pedía el curso (`cCoolBoox/IFCD107-alumnado`, leído hoy)
- **[Hecho]** `sprints/S16/3_Reto/1_Trabajar/plantillas/demostrador/README_demostrador.md` (l. 25): para imágenes, `st.file_uploader` y «mostrar clase, confianza y **aviso “fuera de distribución”**».
- **[Hecho]** `sprints/S16/.../plantilla_model_card.md` (l. 53): «Cuándo no fiarse del modelo (casos fuera de distribución…)».
- **[Hecho]** `sprints/S14/.../plantilla_registro_riesgos_eticos.md` (l. 49): «¿Qué ocurre con entradas fuera de distribución…?». `sprints/S17/.../guion_defensa.md` (l. 38): «Entrada errónea o fuera de distribución — el sistema lo detecta y avisa».
- **[Hecho]** `proyecto-final/briefs_y_rubrica.md` (l. 68) pone la **detección de fuera de distribución (rechazar imágenes que no son hojas)** en el **nivel avanzado**, no en el básico.
- No he encontrado un test de ejemplo ni un criterio de la rúbrica que lo exija como obligatorio. La app de Las Guerreras sí cumple «mostrar clase y confianza»; **incumple el aviso «fuera de distribución» de la plantilla**.

## 6. Lo que decía la revisión del 13/12
- **[Hecho]** `Visto_bueno_Guerreras_2026-12-13.md` y el `Mensaje_S16_Guerreras_2026-12-13.md` del repo dan VISTO BUENO con 3 detalles menores y una lista de pendientes. **Ninguno trata este problema.** Esa revisión escribe expresamente que **no se verificó el paso foto → características** (pesos bloqueados) y que convenía que el docente lanzara la app con una foto real. Es decir, el visto bueno no lo consideró bloqueante: simplemente no lo probó.
- **[Hecho]** El caso de «una imagen verde lisa daba “araña roja” con 99,99 %» **no consta en ningún fichero que he podido leer** (revisiones de Las Guerreras del 10, 11 y 13/12, repo, informe de 5 Green). **Hoy sí se ha medido**: el verde liso (60,140,50) da «Araña roja de dos puntos» con **99,92 %** (no 99,99 %) y nivel Alta (tabla de §2). La clase coincide con lo recordado; la cifra de 99,99 % no se puede documentar como previa.
- Corrección de cómo se lee el visto bueno: la ausencia de este fallo en esa revisión se debe a un límite de la prueba, no a que se hubiera comprobado que la app lo evitaba.

## 7. Segundo problema: error al cargar la app (mensaje del docente, 22:44)
- **[Hecho, log del docente]** Tras arrancar Streamlit en `http://127.0.0.1:8512` aparece el aviso `Examining the path of torch.classes raised … RuntimeError: Tried to instantiate class '__path__._path', but it does not exist!`, generado por `streamlit\watcher\local_sources_watcher.py` al recorrer `torch.classes`.
- **[Hecho]** Es el conocido choque entre el vigilante de ficheros de Streamlit y `torch` (la app fija `streamlit==1.45.1`, `torch==2.6.0`). El traceback sale del vigilante, no de `logica.py`.
- **[Límite / Inferencia]** No lo he reproducido (no tengo la sesión de navegador con una imagen analizada, y `torch` solo se importa al pulsar «Analizar»). Habitualmente es un mensaje en consola que no impide usar la página; **no sé si en el equipo del docente impide la carga**: falta saber si la página abre y qué muestra. Mitigación habitual, **no probada**: arrancar con `streamlit run app.py --server.fileWatcherType none` (o `.streamlit/config.toml` con `[server] fileWatcherType = "none"`). El repo no tiene `.streamlit/`.
- La app que ejecuta el docente corre con el entorno `C:\Users\agarc\.ifcd107\guerreras` (no necesariamente Python 3.11.15 ni las versiones fijadas); no lo he comprobado.

## 8. Cómo se arreglaría (no aplicado)
1. Mostrar en la pantalla de resultado un aviso permanente: «Solo para hojas de tomate de las diez clases; no es un diagnóstico».
2. Comprobar que la imagen se parece a lo visto en entrenamiento (p. ej. fracción de píxeles de color planta, o distancia de las 1.280 características al conjunto de entrenamiento) y, si no, no mostrar clase ni porcentaje: «La imagen no parece una hoja de tomate».
3. Medir con tests: un logo, un verde liso, un gris, una foto no vegetal y cuántas hojas reales se rechazan por error (tests actuales: 0 casos así).
4. Aun así, una hoja de otra planta pasaría: el color y las características genéricas no distinguen cultivos.
