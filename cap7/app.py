import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("⚙️ Capítulo 7 - Operaciones Morfológicas con OpenCV")

st.write("""
Este programa permite:
1. Subir una imagen  
2. Convertirla a escala de grises y binarizarla  
3. Aplicar transformaciones morfológicas: erosión, dilatación, apertura y cierre
""")

uploaded_file = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_array = np.array(image)

    st.image(img_array, caption="Imagen original", use_container_width=True)

    # Convertir a gris
    gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)

    # Binarizar (umbral)
    _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    st.image(thresh, caption="Imagen binarizada", use_container_width=True, channels="GRAY")

    # Crear kernel
    kernel = np.ones((5, 5), np.uint8)

    # --- Erosión ---
    erosion = cv2.erode(thresh, kernel, iterations=1)
    # --- Dilatación ---
    dilation = cv2.dilate(thresh, kernel, iterations=1)
    # --- Apertura (erosión + dilatación) ---
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
    # --- Cierre (dilatación + erosión) ---
    closing = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

    st.subheader("🔧 Resultados de transformaciones morfológicas")

    st.image(erosion, caption="Erosión", use_container_width=True, channels="GRAY")
    st.image(dilation, caption="Dilatación", use_container_width=True, channels="GRAY")
    st.image(opening, caption="Apertura", use_container_width=True, channels="GRAY")
    st.image(closing, caption="Cierre", use_container_width=True, channels="GRAY")

    # Guardar ejemplo de salida
    if st.button("Guardar resultado de cierre"):
        cv2.imwrite("morfologia_cierre_cap7.jpg", closing)
        st.success("✅ Imagen guardada como morfologia_cierre_cap7.jpg")
