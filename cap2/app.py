import streamlit as st
import cv2
import tempfile
import os

st.title("🎥 Capítulo 2 - Procesamiento de Video y Detección de Bordes (Canny)")

st.write("""
Este programa permite:
1. Subir un video  
2. Mostrarlo cuadro a cuadro  
3. Aplicar el filtro de detección de bordes (Canny)
""")

# Subir archivo de video
video_file = st.file_uploader("Selecciona un video", type=["mp4", "avi", "mov"])

if video_file is not None:
    # Guardar temporalmente el archivo subido
    tfile = tempfile.NamedTemporaryFile(delete=False)
    tfile.write(video_file.read())

    # Leer el video
    cap = cv2.VideoCapture(tfile.name)

    stframe = st.empty()  # espacio para los cuadros del video

    st.write("Reproduciendo video procesado...")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Convertir a escala de grises y aplicar Canny
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)

        # Combinar original y bordes
        combined = cv2.hconcat([frame, cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)])

        # Mostrar cuadro actual
        stframe.image(combined, channels="BGR", use_container_width=True)

    cap.release()
    os.remove(tfile.name)
    st.success("✅ Procesamiento finalizado.")
