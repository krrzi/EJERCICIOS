import streamlit as st
import cv2
import numpy as np
import tempfile
from PIL import Image

st.title("🎯 Capítulo 10 - Seguimiento de Objetos con Optical Flow (Lucas-Kanade)")

st.write("""
Este programa permite:
1. Subir un video  
2. Detectar puntos de interés  
3. Seguir el movimiento usando el método **Lucas-Kanade Optical Flow**
""")

uploaded_file = st.file_uploader("Selecciona un video", type=["mp4", "avi", "mov", "mkv"])

if uploaded_file is not None:
    # Guardar temporalmente el video
    temp_video = tempfile.NamedTemporaryFile(delete=False)
    temp_video.write(uploaded_file.read())

    cap = cv2.VideoCapture(temp_video.name)

    # Parámetros para detección de esquinas (Shi-Tomasi)
    feature_params = dict(maxCorners=100, qualityLevel=0.3, minDistance=7, blockSize=7)

    # Parámetros para Optical Flow (Lucas-Kanade)
    lk_params = dict(winSize=(15, 15), maxLevel=2,
                     criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 0.03))

    # Leer primer frame
    ret, old_frame = cap.read()
    if not ret:
        st.error("No se pudo leer el video.")
    else:
        old_gray = cv2.cvtColor(old_frame, cv2.COLOR_BGR2GRAY)
        p0 = cv2.goodFeaturesToTrack(old_gray, mask=None, **feature_params)
        mask = np.zeros_like(old_frame)

        stframe = st.empty()

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            # Calcular el flujo óptico
            p1, st_, err = cv2.calcOpticalFlowPyrLK(old_gray, frame_gray, p0, None, **lk_params)

            if p1 is not None and p0 is not None:
                good_new = p1[st_ == 1]
                good_old = p0[st_ == 1]

                # Dibujar trayectorias
                for i, (new, old) in enumerate(zip(good_new, good_old)):
                    a, b = new.ravel()
                    c, d = old.ravel()
                    mask = cv2.line(mask, (int(a), int(b)), (int(c), int(d)), (0, 255, 0), 2)
                    frame = cv2.circle(frame, (int(a), int(b)), 4, (0, 0, 255), -1)

                img = cv2.add(frame, mask)
                stframe.image(img, channels="BGR", use_container_width=True)

                # Actualizar
                old_gray = frame_gray.copy()
                p0 = good_new.reshape(-1, 1, 2)

        cap.release()
        st.success("✅ Procesamiento del video completado.")
