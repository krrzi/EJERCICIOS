import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("🧩 Capítulo 5 - Detección de Bordes y Contornos con OpenCV")

st.write("""
Este programa permite:
1. Subir una imagen  
2. Detectar sus bordes con Canny  
3. Encontrar y dibujar contornos detectados
""")

uploaded_file = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_array = np.array(image)

    st.image(img_array, caption="Imagen original", use_container_width=True)

    # Convertir a escala de grises
    gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
    # Aplicar desenfoque para reducir ruido
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    # Detección de bordes (Canny)
    edges = cv2.Canny(blur, 100, 200)

    st.image(edges, caption="Bordes detectados (Canny)", use_container_width=True, channels="GRAY")

    # Detección de contornos
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Dibujar contornos en una copia de la imagen original
    img_contours = img_array.copy()
    cv2.drawContours(img_contours, contours, -1, (0, 255, 0), 2)

    st.image(img_contours, caption=f"Contornos detectados: {len(contours)}", use_container_width=True, channels="BGR")

    # Opción para guardar la imagen procesada
    if st.button("Guardar imagen con contornos"):
        cv2.imwrite("contornos_cap5.jpg", cv2.cvtColor(img_contours, cv2.COLOR_RGB2BGR))
        st.success("✅ Imagen guardada como contornos_cap5.jpg")
