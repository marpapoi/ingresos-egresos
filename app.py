"""Mis Finanzas · Ingresos y Egresos — envoltura para Streamlit.

La aplicación completa vive en index.html (HTML + JavaScript). Streamlit solo la
sirve a pantalla completa. Los datos se guardan en el navegador de cada persona
(localStorage), no en el servidor.
"""

from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Mis Finanzas · Ingresos y Egresos",
    page_icon="💗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta la interfaz de Streamlit y deja que la app ocupe toda la pantalla.
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], #MainMenu, footer,
      [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] {
        display: none !important;
      }
      .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #fff0f6; }
      .block-container, [data-testid="stMainBlockContainer"] {
        padding: 0 !important;
        max-width: 100% !important;
      }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      [data-testid="stElementContainer"]:has(iframe) {
        height: auto !important;
        min-height: 0 !important;
        flex: 0 0 auto !important;
      }
      [data-testid="stMain"] { overflow: hidden; }
      iframe {
        display: block;
        width: 100%;
        height: 100vh !important;
        height: 100dvh !important;
        border: 0;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

# Altura fija (igual a la pantalla, vía el CSS de arriba) para que la app tenga
# su propio scroll y sus avisos y ventanas flotantes queden siempre a la vista.
st.iframe(Path(__file__).parent / "index.html", height=900)
