import streamlit as st
import cv2
import numpy as np
import tempfile
from PIL import Image

st.title("🙂 Capítulo 11 - Detección de Rostros en Video con Haar Cascade")

st.write("""
Este programa permite:
1. Subir un video o una imagen  
2. Detectar rostros usando el clasificador Haar Cascade de OpenCV  
3. Mostrar el resultado procesado en tiempo real o como imagen
""")

uploaded_file = st.file_uploader("Selecciona un video o imagen", type=["mp4", "avi", "mov", "mkv", "jpg", "jpeg", "png"])

# Cargar clasificador Haar
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

if uploaded_file is not None:
    file_type = uploaded_file.name.split('.')[-1].lower()

    # Si es imagen
    if file_type in ["jpg", "jpeg", "png"]:
        image = Image.open(uploaded_file)
        img_array = np.array(image)
        gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(img_array, (x, y), (x + w, y + h), (0, 255, 0), 2)

        st.image(img_array, caption=f"Se detectaron {len(faces)} rostro(s)", use_container_width=True, channels="BGR")

    # Si es video
    else:
        temp_video = tempfile.NamedTemporaryFile(delete=False)
        temp_video.write(uploaded_file.read())
        cap = cv2.VideoCapture(temp_video.name)

        stframe = st.empty()
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            stframe.image(frame, channels="BGR", use_container_width=True)

        cap.release()
        st.success("✅ Video procesado correctamente.")
