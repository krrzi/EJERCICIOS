import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("🌀 Capítulo 6 - Transformaciones Geométricas con OpenCV")

st.write("""
Este programa permite:
1. Subir una imagen  
2. Aplicar transformaciones geométricas: rotar, escalar, trasladar y voltear  
3. Visualizar los resultados
""")

uploaded_file = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    img_array = np.array(image)
    st.image(img_array, caption="Imagen original", use_container_width=True)

    rows, cols = img_array.shape[:2]

    # --- Traslación ---
    M_translate = np.float32([[1, 0, 50], [0, 1, 30]])  # mover 50px derecha, 30px abajo
    translated = cv2.warpAffine(img_array, M_translate, (cols, rows))

    # --- Rotación ---
    M_rotate = cv2.getRotationMatrix2D((cols / 2, rows / 2), 45, 1)  # rotar 45°
    rotated = cv2.warpAffine(img_array, M_rotate, (cols, rows))

    # --- Escalado ---
    scaled = cv2.resize(img_array, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_LINEAR)

    # --- Volteo horizontal y vertical ---
    flipped_h = cv2.flip(img_array, 1)
    flipped_v = cv2.flip(img_array, 0)

    st.subheader("🔁 Transformaciones aplicadas:")

    st.image(translated, caption="Traslación (50px derecha, 30px abajo)", use_container_width=True)
    st.image(rotated, caption="Rotación (45°)", use_container_width=True)
    st.image(scaled, caption="Escalado (1.5x)", use_container_width=True)
    st.image(flipped_h, caption="Volteo horizontal", use_container_width=True)
    st.image(flipped_v, caption="Volteo vertical", use_container_width=True)

    # Opción para guardar alguna transformación
    if st.button("Guardar imagen rotada"):
        cv2.imwrite("imagen_rotada_cap6.jpg", cv2.cvtColor(rotated, cv2.COLOR_RGB2BGR))
        st.success("✅ Imagen guardada como imagen_rotada_cap6.jpg")
