import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.set_page_config(page_title="AquaFlow Manager", layout="wide")

st.title("🌿 AquaFlow Manager: Gestión de Canales")
st.sidebar.header("Configuración")
modo = st.sidebar.selectbox("Selecciona Función", ["Escáner de Cámara", "Mapa de Riesgo", "Reporte de Limpieza"])

if modo == "Escáner de Cámara":
    st.subheader("📸 Identificación de Especies y Obstrucción")
    img_file = st.camera_input("Apunta a la vegetación del canal")
    if img_file is not None:
        img = Image.open(img_file)
        img_array = np.array(img)
        hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
        mask = cv2.inRange(hsv, np.array([35, 40, 40]), np.array([85, 255, 255]))
        obstruction_pct = (np.count_nonzero(mask) / mask.size) * 100
        st.image(mask, caption="Análisis de cobertura vegetal")
        st.metric("Obstrucción Detectada", f"{obstruction_pct:.1f}%")

elif modo == "Mapa de Riesgo":
    st.subheader("🗺️ Ubicación de Obstrucciones")
    map_data = np.random.randn(5, 2) / [50, 50] + [19.43, -99.13]
    st.map(map_data)

elif modo == "Reporte de Limpieza":
    st.subheader("📊 Generar Orden de Trabajo")
    canal = st.text_input("Nombre del Canal")
    if st.button("Enviar Alerta"):
        st.balloons()
        st.success(f"Orden enviada para {canal}")
