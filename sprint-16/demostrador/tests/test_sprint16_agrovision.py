"""Tres pruebas propias del Paso 4: imagen válida, vacía y no imagen/corrupta."""
from pathlib import Path

import pytest
from PIL import Image

from logica import abrir_imagen

def test_acepta_imagen_valida_y_la_convierte_a_rgb(tmp_path):
    ruta = tmp_path / "hoja.png"
    Image.new("RGB", (64, 48), (80, 140, 60)).save(ruta)
    imagen = abrir_imagen(ruta)
    assert imagen.size == (64, 48)
    assert imagen.mode == "RGB"

def test_rechaza_archivo_vacio(tmp_path):
    ruta = tmp_path / "vacia.jpg"
    ruta.write_bytes(b"")
    with pytest.raises(ValueError, match="imagen válida"):
        abrir_imagen(ruta)

def test_rechaza_archivo_que_no_es_una_imagen(tmp_path):
    ruta = tmp_path / "documento.txt"
    ruta.write_text("contenido que no es una imagen", encoding="utf-8")
    with pytest.raises(ValueError, match="Formato no admitido"):
        abrir_imagen(ruta)
