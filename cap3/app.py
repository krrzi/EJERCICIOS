import streamlit as st
import cv2
import numpy as np

st.title("🎨 Capítulo 3 - Dibujo de Figuras y Texto con OpenCV")

st.write("""
Este programa permite:
1. Crear una imagen desde cero  
2. Dibujar figuras geométricas (línea, rectángulo, círculo)  
3. Agregar texto a la imagen
""")

# Crear imagen negra de 500x500 píxeles
img = np.zeros((500, 500, 3), dtype=np.uint8)

# Colores (BGR)
azul = (255, 0, 0)
verde = (0, 255, 0)
rojo = (0, 0, 255)
blanco = (255, 255, 255)

# Dibujar figuras
cv2.line(img, (50, 50), (450, 50), azul, 5)
cv2.rectangle(img, (50, 100), (200, 250), verde, -1)
cv2.circle(img, (350, 180), 70, rojo, -1)

# Agregar texto
cv2.putText(img, "OpenCV - Cap 3", (120, 400), cv2.FONT_HERSHEY_SIMPLEX, 1, blanco, 2, cv2.LINE_AA)

# Mostrar resultado
st.image(img, channels="BGR", caption="Figuras dibujadas con OpenCV", use_container_width=True)

# Opción para guardar imagen
if st.button("Guardar imagen"):
    cv2.imwrite("figuras_cap3.jpg", img)
    st.success("✅ Imagen guardada como figuras_cap3.jpg")
