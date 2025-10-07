import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("📐 Capítulo 8 - Detección de Esquinas con OpenCV")

st.write("""
Este programa permite:
1. Subir una imagen  
2. Detectar esquinas con los métodos **Harris** y **Shi-Tomasi**  
3. Mostrar los resultados visualmente
""")

uploaded_file = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_array = np.array(image)
    st.image(img_array, caption="Imagen original", use_container_width=True)

    gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
    gray = np.float32(gray)

    # --- Método Harris ---
    harris_corners = cv2.cornerHarris(gray, 2, 3, 0.04)
    harris_corners = cv2.dilate(harris_corners, None)
    harris_result = img_array.copy()
    harris_result[harris_corners > 0.01 * harris_corners.max()] = [255, 0, 0]  # puntos azules

    # --- Método Shi-Tomasi ---
    shi_corners = cv2.goodFeaturesToTrack(gray, maxCorners=100, qualityLevel=0.01, minDistance=10)
    shi_corners = np.int0(shi_corners)
    shi_result = img_array.copy()
    for i in shi_corners:
        x, y = i.ravel()
        cv2.circle(shi_result, (x, y), 4, (0, 255, 0), -1)  # puntos verdes

    st.subheader("🔹 Resultados:")
    st.image(harris_result, caption="Detección de esquinas - Método Harris", use_container_width=True, channels="BGR")
    st.image(shi_result, caption="Detección de esquinas - Método Shi-Tomasi", use_container_width=True, channels="BGR")

    if st.button("Guardar resultado de Shi-Tomasi"):
        cv2.imwrite("esquinas_shitomasi_cap8.jpg", cv2.cvtColor(shi_result, cv2.COLOR_RGB2BGR))
        st.success("✅ Imagen guardada como esquinas_shitomasi_cap8.jpg")
