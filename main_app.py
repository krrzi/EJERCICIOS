import streamlit as st
import os
import runpy

st.set_page_config(page_title="Ejercicios OpenCV - Capítulos 1 al 11", layout="wide")

st.title("📚 Ejercicios del Libro *OpenCV 3.x with Python by Example*")
st.write("Selecciona un capítulo para ejecutar el ejercicio correspondiente:")

# Lista de capítulos disponibles
capitulos = {
    "Capítulo 1 - Fundamentos de imágenes": "cap1/app.py",
    "Capítulo 2 - Espacios de color y filtros": "cap2/app.py",
    "Capítulo 3 - Operaciones con píxeles": "cap3/app.py",
    "Capítulo 4 - Detección facial con accesorios": "cap4/app.py",
    "Capítulo 5 - Detección de bordes y contornos": "cap5/app.py",
    "Capítulo 6 - Transformaciones geométricas": "cap6/app.py",
    "Capítulo 7 - Operaciones morfológicas": "cap7/app.py",
    "Capítulo 8 - Detección de esquinas": "cap8/app.py",
    "Capítulo 9 - Detección de características ORB": "cap9/app.py",
    "Capítulo 10 - Seguimiento de objetos": "cap10/app.py",
    "Capítulo 11 - Detección de rostros en video": "cap11/app.py"
}

opcion = st.sidebar.selectbox("📖 Selecciona un capítulo", list(capitulos.keys()))

# Mostrar ruta seleccionada
ruta = capitulos[opcion]

st.info(f"Ejecutando: {opcion}")

# Ejecutar el script del capítulo elegido
if os.path.exists(ruta):
    try:
        runpy.run_path(ruta)
    except Exception as e:
        st.error(f"Ocurrió un error al ejecutar {opcion}: {e}")
else:
    st.warning(f"No se encontró el archivo {ruta}. Verifica la estructura del proyecto.")
