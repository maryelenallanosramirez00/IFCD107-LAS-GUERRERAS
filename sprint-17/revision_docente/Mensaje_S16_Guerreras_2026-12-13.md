# Mensaje del docente · S16 · Las Guerreras (AgroVisión IA) · 13/12/2026

**Veredicto: VISTO BUENO** a la entrega de S16.

## Qué se comprobó (clon nuevo de GitHub, commit `4f96002`, Linux, Python 3.13.18)
- `comprobar_entorno.py`: todas las dependencias disponibles.
- `pytest -q` desde `sprint-16/demostrador/`: 21 pruebas superadas, 0 saltadas.
- `streamlit run app.py`: arranca sin errores.
- La etiqueta `v1.0-entrega` existe y es anterior al plazo del 11/12 a las 14:30.
- No se probó en esa revisión la predicción desde una foto ni se abrió el vídeo.

## Pendiente antes de la defensa (no bloquea el visto bueno)
1. **Prueba en limpio con Python 3.11.15**, hecha por una persona del equipo que no escribió el README. Anotad en el `README.md`, sección «Revisión con la rúbrica», quién la hizo y si algo falló.
2. **Vídeo plan B:** abrid el enlace de `sprint-16/README.md` en una ventana de incógnito y comprobad que se ve.
3. **Una foto real de hoja de tomate:** probadla en la app, ya que la primera predicción descarga los pesos de MobileNetV2 y necesita internet.
