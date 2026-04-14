import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dashboard Viviendas", layout="wide")
st.title("Visualización de Datos de Viviendas 🏠")

# Cargar los datos del CSV original
@st.cache_data
def load_data():
    return pd.read_csv("viviendas.csv")

df = load_data()

# Sidebar para filtros
barrio = st.sidebar.multiselect("Selecciona Barrios", options=df["Neighborhood"].unique())

if barrio:
    df = df[df["Neighborhood"].isin(barrio)]

# KPIs principales
col1, col2 = st.columns(2)
col1.metric("Precio Promedio", f"${df['SalePrice'].mean():,.2f}")
col2.metric("Total de Registros", len(df))

# Gráfico
st.subheader("Distribución de Precios")
st.bar_chart(df.groupby("Neighborhood")["SalePrice"].mean())