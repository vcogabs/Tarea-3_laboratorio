import streamlit as st
import mysql.connector

def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host="bmxnekkyji02wr8r20te-mysql.services.clever-cloud.com",
            user="u4s5lykfmkfalmoz",
            password="uarnJjFCJuwMuaUwsWUH",
            database="bmxnekkyji02wr8r20te",
            port=3306
        )
        return conexion
    except mysql.connector.Error as e:
        st.error(f"❌ Error al conectar a la base de datos: {e}")
        return None

st.title("🔐 Inicio de Sesión - Streamlit + MySQL")

usuario = st.text_input("👤 Usuario:")
contrasena = st.text_input("🔒 Contraseña:", type="password")

if st.button("Iniciar sesión"):
    conexion = obtener_conexion()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE usuario=%s AND contrasena=%s", (usuario, contrasena))
        resultado = cursor.fetchone()
        conexion.close()

        if resultado:
            st.success(f"✅ Bienvenido, {usuario}!")
        else:
            st.error("❌ Usuario o contraseña incorrectos.")
