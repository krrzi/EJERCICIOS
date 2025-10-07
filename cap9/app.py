import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("🔍 Capítulo 9 - Detección de Características con ORB (OpenCV)")

st.write("""
Este programa permite:
1. Subir una imagen  
2. Detectar puntos clave (keypoints) con el algoritmo ORB  
3. Visualizarlos sobre la imagen
""")

uploaded_file = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_array = np.array(image)
    st.image(img_array, caption="Imagen original", use_container_width=True)

    # Convertir a escala de grises
    gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)

    # Crear detector ORB
    orb = cv2.ORB_create(nfeatures=500)

    # Detectar keypoints y descriptores
    keypoints, descriptors = orb.detectAndCompute(gray, None)

    # Dibujar los puntos detectados
    orb_image = cv2.drawKeypoints(img_array, keypoints, None, color=(0, 255, 0), flags=0)

    st.image(orb_image, caption=f"Características detectadas: {len(keypoints)}", use_container_width=True, channels="BGR")

    if st.button("Guardar imagen con características"):
        cv2.imwrite("orb_caracteristicas_cap9.jpg", cv2.cvtColor(orb_image, cv2.COLOR_RGB2BGR))
        st.success("✅ Imagen guardada como orb_caracteristicas_cap9.jpg")
