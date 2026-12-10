from __future__ import annotations

import hashlib
import io

import streamlit as st
from PIL import Image, UnidentifiedImageError

from logica import (
    AgroVisionError,
    MAX_BYTES_IMAGEN,
    analizar_imagen,
    validar_imagen_pil,
)

st.set_page_config(
    page_title="AgroVisión IA",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@600;700;800&display=swap');
    :root {
      --agro-green: #147a3d;
      --agro-deep: #064b2b;
      --agro-leaf: #66b84b;
      --agro-pale: #edf7e9;
      --agro-ink: #173b2a;
      --agro-muted: #60766a;
    }
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp {
      background:
        radial-gradient(ellipse at 5% 0%, rgba(196,230,177,.32), transparent 34%),
        linear-gradient(180deg, #f7fbf5 0%, #f2f7f0 100%);
      color: var(--agro-ink);
    }
    [data-testid="stHeader"] { background: rgba(247,251,245,.86); }
    [data-testid="stSidebar"] {
      background: linear-gradient(180deg, #0b6035 0%, #064526 100%);
    }
    [data-testid="stSidebar"] * { color: #f5fff3 !important; }
    [data-testid="stSidebar"] [data-testid="stMetricValue"] { color: white !important; }
    .block-container { max-width: 1240px; padding-top: 1.6rem; padding-bottom: 3rem; }
    .hero {
      position: relative; overflow: hidden; border-radius: 26px;
      padding: 30px 34px; margin: 0 0 24px 0;
      color: white;
      background: linear-gradient(112deg, #064526 0%, #0c713b 58%, #48a83f 100%);
      box-shadow: 0 14px 34px rgba(11,83,43,.18);
    }
    .hero:after {
      content: "🌿"; position: absolute; right: 4%; top: -28px;
      font-size: 150px; opacity: .14; transform: rotate(-18deg);
    }
    .hero-kicker { text-transform: uppercase; letter-spacing: 2.4px; font-size: 11px; font-weight: 800; opacity: .82; }
    .hero h1 {
      font-family: 'Manrope', sans-serif; color: white; font-size: clamp(30px,4vw,46px);
      line-height: 1.08; margin: 7px 0 8px; font-weight: 800;
    }
    .hero p { color: #e8f7e7; font-size: 15px; margin: 0; max-width: 700px; }
    .hero-tags { margin-top: 19px; display:flex; flex-wrap:wrap; gap:9px; }
    .hero-tag {
      border: 1px solid rgba(255,255,255,.32); background: rgba(255,255,255,.12);
      border-radius: 99px; padding: 6px 12px; font-size: 12px; font-weight: 700;
    }
    .section-heading { color:#145b34; font-family:'Manrope',sans-serif; font-size:22px; font-weight:800; margin: 8px 0 4px; }
    .section-sub { color:var(--agro-muted); font-size:14px; margin:0 0 16px; }
    div[data-testid="stFileUploader"] {
      background:#fff; border:1.5px dashed #8bc77b; border-radius:18px; padding:14px;
    }
    div[data-testid="stFileUploader"] section { background:transparent; }
    .soft-card {
      background:white; border:1px solid #e4eee0; border-radius:20px;
      padding:20px 22px; box-shadow:0 8px 24px rgba(30,83,45,.06);
      margin-bottom:16px;
    }
    .result-banner {
      background:linear-gradient(110deg,#e9f7e6,#f8fcf6);
      border:1px solid #cfe8c8; border-radius:18px; padding:18px 20px;
      color:#145b34; margin:8px 0 14px;
    }
    .result-label { color:#64806c; text-transform:uppercase; letter-spacing:1.3px; font-size:10px; font-weight:800; }
    .result-name { font-family:'Manrope',sans-serif; color:#0d6636; font-size:24px; font-weight:800; margin-top:3px; }
    .tip {
      background:#eff8e9; border-left:4px solid #65ad4c; border-radius:10px;
      padding:12px 15px; color:#31583c; font-size:13px; margin:12px 0;
    }
    .small-note { color:#6b7e70; font-size:12px; }
    .stButton > button[kind="primary"] {
      background:linear-gradient(100deg,#08753b,#36a34a); border:0; border-radius:13px;
      min-height:48px; font-weight:800; box-shadow:0 6px 14px rgba(18,119,57,.2);
    }
    .stButton > button[kind="primary"]:hover { background:linear-gradient(100deg,#075e31,#258c3d); border:0; }
    div[data-testid="stMetric"] {
      background:#f6fbf3; border:1px solid #e0efda; border-radius:16px; padding:14px 16px;
    }
    div[data-testid="stExpander"] { border:1px solid #e0ecdc; border-radius:14px; background:white; }
    hr { border-color:#dce9d7; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <div class="hero-kicker">Inteligencia artificial aplicada al cultivo</div>
      <h1>🌱 AGROVISIÓN IA</h1>
      <p>Tu aliado inteligente para observar la salud de las hojas de tomate.
      Analiza, detecta y cuida con una clasificación orientativa.</p>
      <div class="hero-tags">
        <span class="hero-tag">🍃 10 clases</span>
        <span class="hero-tag">🧠 MobileNetV2</span>
        <span class="hero-tag">🔬 Regresión Logística</span>
        <span class="hero-tag">🌿 Sprint 16</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## 🌿 Sobre el modelo")
    st.markdown(
        """
        **Extractor**  
        MobileNetV2 DEFAULT

        **Características**  
        1.280

        **Clasificador**  
        Regresión Logística

        **Clases**  
        10

        **Semilla**  
        42
        """
    )
    st.divider()
    st.markdown("### Uso responsable")
    st.caption(
        "Los niveles de confianza son orientativos. Las probabilidades del "
        "clasificador no se han demostrado calibradas."
    )
    st.caption("Demostrador académico · Equipo Las Guerreras")

st.markdown('<div class="section-heading">Analiza una hoja de tomate</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Sube una fotografía nítida y con buena iluminación para obtener una predicción del modelo.</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="tip">💡 <b>Consejo:</b> procura que la hoja ocupe buena parte de la imagen, esté enfocada y no tenga sombras intensas.</div>',
    unsafe_allow_html=True,
)

archivo = st.file_uploader(
    "Selecciona o arrastra una fotografía",
    type=["jpg", "jpeg", "png", "webp", "bmp"],
    help="Formatos admitidos: JPG, JPEG, PNG, WEBP y BMP. Tamaño máximo: 10 MB.",
)

if archivo is not None:
    contenido = archivo.getvalue()
    huella = hashlib.sha256(contenido).hexdigest()
    if st.session_state.get("huella_archivo") != huella:
        st.session_state["ultimo_resultado"] = None
        st.session_state["huella_archivo"] = huella

    if len(contenido) == 0:
        st.error("El archivo está vacío. Selecciona otra imagen.")
        st.stop()
    if len(contenido) > MAX_BYTES_IMAGEN:
        st.error("La imagen supera el límite permitido de 10 MB.")
        st.stop()

    try:
        with Image.open(io.BytesIO(contenido)) as imagen_abierta:
            imagen_abierta.verify()
        with Image.open(io.BytesIO(contenido)) as imagen_abierta:
            if imagen_abierta.width * imagen_abierta.height > 25_000_000:
                raise ValueError("La imagen supera el límite de 25 millones de píxeles.")
            imagen = validar_imagen_pil(imagen_abierta)
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        st.error(
            "No se puede leer el archivo como imagen válida. "
            "Comprueba el formato o prueba con otra fotografía."
        )
        st.stop()

    col_img, col_res = st.columns([1.05, 1], gap="large")
    with col_img:
        st.markdown('<div class="section-heading">📷 Fotografía seleccionada</div>', unsafe_allow_html=True)
        st.image(imagen, use_container_width=True)
        st.markdown(
            f'<p class="small-note">Tamaño de imagen: {imagen.width} × {imagen.height} píxeles</p>',
            unsafe_allow_html=True,
        )
    with col_res:
        st.markdown('<div class="section-heading">🔎 Análisis inteligente</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="soft-card"><b>Preparado para analizar</b><br><span class="small-note">La imagen se procesa en este equipo mediante el modelo del proyecto.</span></div>',
            unsafe_allow_html=True,
        )
        ejecutar = st.button("🌿  Analizar imagen", type="primary", use_container_width=True)
        if ejecutar:
            with st.spinner(
                "Analizando la imagen. La primera ejecución puede tardar mientras "
                "se descargan los pesos de MobileNetV2..."
            ):
                try:
                    resultado = analizar_imagen(imagen)
                    st.session_state["ultimo_resultado"] = resultado
                except FileNotFoundError as exc:
                    st.error(str(exc))
                except (ValueError, TypeError, AgroVisionError) as exc:
                    st.error(f"No se ha podido analizar la imagen: {exc}")
                except Exception as exc:
                    st.error(
                        "Se ha producido un error inesperado durante el análisis. "
                        "Consulta la terminal para revisar el detalle."
                    )
                    st.exception(exc)

    resultado = st.session_state.get("ultimo_resultado")
    if resultado:
        st.divider()
        st.markdown('<div class="section-heading">🌿 Resultado del análisis</div>', unsafe_allow_html=True)
        res_img, res_info = st.columns([0.85, 1.15], gap="large")
        with res_img:
            st.image(imagen, caption="Hoja analizada", use_container_width=True)
        with res_info:
            st.markdown(
                f"""
                <div class="result-banner">
                  <div class="result-label">Clasificación detectada</div>
                  <div class="result-name">{resultado['nombre']}</div>
                  <div style="font-size:14px;color:#42634a;margin-top:5px">
                    Fiabilidad orientativa: <b>{resultado['porcentaje']:.1f} %</b>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.metric(
                "Probabilidad máxima del modelo",
                f"{resultado['porcentaje']:.1f} %",
                help=(
                    "Valor predict_proba del clasificador. "
                    "No debe interpretarse como probabilidad clínica calibrada."
                ),
            )
            st.write(f"**Nivel orientativo:** {resultado['nivel_confianza']}")
            if resultado["aviso_incertidumbre"]:
                st.warning(resultado["aviso_incertidumbre"])

        st.markdown("#### 📊 Probabilidades por clase")
        datos_grafico = {
            item["nombre"]: round(item["porcentaje"], 2)
            for item in resultado["probabilidades"]
        }
        st.bar_chart(datos_grafico, horizontal=True)

        with st.expander("Ver información técnica del modelo"):
            st.write(f"Código de clase: `{resultado['codigo']}`")
            st.write(f"Etiqueta original: `{resultado['clase_original']}`")
            st.write(f"Características extraídas: `{resultado['caracteristicas_generadas']}`")
            st.write(f"Extractor: {resultado['extractor']}")
            st.write(f"Clasificador: {resultado['modelo']}")

else:
    st.markdown(
        """
        <div class="soft-card">
          <div style="font-size:34px">🍅 🍃</div>
          <b>Tu cultivo empieza con una buena observación</b>
          <p class="small-note">Cuando selecciones una fotografía, aparecerá aquí la vista previa y podrás iniciar el análisis.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.divider()
st.markdown('<div class="section-heading">🌱 Limitaciones y uso responsable</div>', unsafe_allow_html=True)
st.warning(
    """
    **Este demostrador es una herramienta académica de apoyo, no un sistema
    de diagnóstico fitosanitario.** No sustituye la evaluación de una persona
    especialista. El rendimiento puede cambiar con fotografías de campo,
    iluminación, fondos, variedades, dispositivos o enfermedades que no estén
    representadas en los datos de entrenamiento. Si el resultado es incierto,
    no tomes decisiones de tratamiento basándote únicamente en él.
    """
)
st.caption(
    "AgroVisión IA · Equipo Las Guerreras · Sprint 16. "
    "No se guardan las fotografías en un servidor externo desde esta aplicación."
)
