import streamlit as st
from core.log_view import render_log_viewer

st.set_page_config(page_title="ReqFlow", page_icon="🧩")
st.title("ReqFlow")
st.write("Proyecto educativo para convertir requisitos en artefactos.")

# Sidebar navigation: keep Logs in its own view and Requisitos in another
page = st.sidebar.selectbox("Selecciona vista", ["Logs", "Requisitos"])

if page == "Logs":
    # Dedicated Logs window: no upload control, auto-scan of local folder
    render_log_viewer()

elif page == "Requisitos":
    st.subheader("Editor de requisitos")
    requirement = st.text_area("Escribe el requisito", height=150)

    if st.button("Analizar requisito"):
        if requirement.strip():
            st.success("Requisito recibido. La lógica del pipeline se implementará en próximos pasos.")
        else:
            st.warning("Por favor, escribe un requisito.")
