# Segunda revisión S16 · Las Guerreras (AgroVisión IA) · 11/12/2026

Repo: `maryelenallanosramirez00/IFCD107-LAS-GUERRERAS`, clon limpio nuevo a las 10:20 UTC (hora de Canarias en invierno). Último commit `6a9f2b6` (isalopezm2018-hash, 10:18, «Evaluación»). Solo lectura: nada modificado ni subido. Plazo: hoy a las 14:30, o sea, quedan unas 4 horas.

## Veredicto: sigue OK condicionado, con 6 de los 7 arreglos sin hacer

Desde la revisión de ayer (último commit entonces `d2e640a`) hay 4 commits. Tres son PDF de pruebas objetivas (`sprint-17/` y `sprint-16/`) y el cuarto reescribe `sprint-16/README.md`. **Ni `sprint-16/demostrador/`, ni `docs/`, ni los cuadernos, ni las autoevaluaciones, ni el README raíz ni `requirements.txt` han cambiado** (`git diff d2e640a HEAD` vacío en todos ellos). Por tanto los resultados de ayer siguen valiendo tal cual: 17 pruebas pasan y 1 se salta desde clon limpio, la app arranca pero no puede predecir, y las cifras del modelo coinciden. No he vuelto a instalar el entorno porque el código es byte a byte el mismo.

## Estado de los 7 arreglos

| # | Arreglo pedido | Estado hoy |
|---|---|---|
| 1 | Sacar del zip `modelo/`, `tests/`, `comprobar_entorno.py`, `probar_a_mano.py`, `pruebas_manual/`, README del paquete; quitar `test_logica.py` suelto y el zip | **No hecho.** `demostrador/` en GitHub tiene los mismos 5 ficheros: `app.py`, `logica.py`, `requirements.txt`, `test_logica.py` y `Desmostrador_AgroVision.zip`. Sin `modelo/` la app no da ninguna predicción |
| 2 | Una sola versión de Python y cómo lanzar la demo | **Peor que ayer.** README raíz: 3.11.x y `uv venv --python 3.11.15`; `demostrador/requirements.txt`: 3.11.x; `requirements.txt` raíz: 3.13.x; `sprint-16/README.md` nuevo: 3.13.18; model card: 3.13.16. Cuatro versiones distintas. El README de `sprint-16/` sigue sin el comando `streamlit run app.py` (solo el raíz lo trae) |
| 3 | Aviso de que los pesos de MobileNetV2 se descargan la primera vez | **Hecho a medias.** El README de `sprint-16/` nuevo ya lo dice («es necesaria una conexión a Internet la primera vez»). El README raíz y el del demostrador siguen sin decirlo |
| 4 | Vídeo plan B | **No hecho.** No hay `docs/demo.mp4` ni enlace en ningún README |
| 5 | Etiqueta `v1.0-entrega` | **No existe** (`git ls-remote --tags` vacío). Hay que crearla al final, con todo subido |
| 6 | Cifras viejas de `riesgos_eticos.md` (0,9268 / 0,9286; 27,55 s / 68,86 s) y decidir sobre la regla 0,46 | **No hecho.** La línea sigue idéntica. El README nuevo sigue presentando la regla 0,46 como resultado (recall 0,7488, F1 0,9281), pero `logica.py` no la aplica |
| 7 | Autoevaluaciones rehechas, anexo B fuera del repo | **No hecho.** Las 4 siguen con el anexo B de coevaluación dentro y Elena sigue diciendo «Sí» a pytest/vídeo y a la etiqueta, que no existen |
| — | Sección «Revisión con la rúbrica» y prueba en limpio en el README | **No hecho** |

## Lo que sí mejoró en `sprint-16/README.md`

Ahora explica el reto, la tabla de MobileNetV2, las métricas de TEST (coinciden con las que reproduje: 94,28 %, 92,52 %, 93,03 %, 92,70 %, 99,69 %; 208 errores), el reparto del trabajo, la reproducibilidad y el aviso de la descarga de pesos. Ya no manda abrir cuadernos en Colab sin más.

Pero hay dos fallos nuevos o que siguen:
- Describe el demostrador con `test_logica.py` y el zip, es decir, la estructura incompleta de hoy; no coincide con la que pide la rúbrica (`tests/`, `modelo/`).
- Dice que `03_modelos.ipynb` es «el archivo de Sprint 15» sin ruta; está en `sprint-15/`, no en `sprint-16/`. Convendría enlazarlo.
- Dice que todo se ejecutó en Google Colab, pero el README raíz manda ejecutar en local con Python 3.11. Hay que decidir y decir una cosa.

## Qué debe hacer el equipo antes de las 14:30 (por orden)

1. Subir a `sprint-16/demostrador/` lo que hay dentro del zip (`modelo/` con `.joblib`, `metadatos.json`, `clases.json`; `tests/`; `comprobar_entorno.py`; `probar_a_mano.py`; `pruebas_manual/`; README del paquete) y quitar el zip y `test_logica.py` suelto. Es lo único que hace que la demo funcione desde GitHub. Después, `pytest -q` desde `demostrador/` debe dar 21 pasadas y 0 saltadas.
2. Elegir una versión de Python y ponerla igual en los 4 sitios (3.13.18 ya fue la que se usó y funciona; 3.11 también). Copiar `streamlit run app.py` al README de `sprint-16/`.
3. Grabar el vídeo (guion en el zip) y enlazarlo en el README.
4. Corregir la línea de `riesgos_eticos.md` (0,9257 y 0,9244; tiempos de `registro.csv`) y decir en un solo sitio si la regla 0,46 forma parte del modelo entregado.
5. Rehacer las autoevaluaciones con lo que de verdad hay (sin «Sí» a lo no hecho) y sacar el anexo B del repo.
6. Añadir la sección «Revisión con la rúbrica» con la prueba en limpio hecha por alguien que no escribió el README.
7. Crear la etiqueta `v1.0-entrega` al final.

## Límites

- No he vuelto a ejecutar `pytest` ni Streamlit: no hay ningún cambio de código desde ayer, y los resultados de ayer se basan en el mismo contenido.
- Sigue sin verificarse el paso «foto → 1.280 características», porque el proxy de la nube bloquea `download.pytorch.org` (pesos de MobileNetV2). Es un límite del entorno, no un fallo del equipo. Alguien con red debe lanzar la app una vez con una foto real.
- No he mirado el contenido de los PDF de pruebas objetivas subidos hoy (son del curso, no del demostrador).
- Última lectura del repo: 10:20 UTC. Si suben cambios después, esta revisión no los recoge.
