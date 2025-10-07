import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("📸 Capítulo 1 - Lectura y Procesamiento de Imágenes con OpenCV")

st.write("""
Este programa permite:
1. Subir una imagen  
2. Mostrarla en color  
3. Convertirla a escala de grises  
4. Guardar la versión en gris
""")

# Subir imagen
uploaded_file = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Leer la imagen
    image = Image.open(uploaded_file)
    img_array = np.array(image)
    
    # Mostrar imagen original
    st.image(img_array, caption="Imagen original", use_container_width=True)
    
    # Convertir a escala de grises
    gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
    
    # Mostrar imagen en gris
    st.image(gray, caption="Imagen en escala de grises", use_container_width=True, channels="GRAY")

    # Botón para guardar imagen en gris
    if st.button("Guardar versión en gris"):
        cv2.imwrite("imagen_gris.jpg", gray)
        st.success("✅ Imagen guardada como imagen_gris.jpg en el directorio actual.")
