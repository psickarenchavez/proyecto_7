
# ==========================================
# 1. IMPORTAR LIBRERÍAS
# ==========================================

import streamlit as st
import pandas as pd
import plotly.graph_objects as go


# ==========================================
# 2. LEER EL CONJUNTO DE DATOS
# ==========================================

car_data = pd.read_csv("data/dataset_vehiculos.csv")


# ==========================================
# 3. CONFIGURACIÓN DE LA APLICACIÓN
# ==========================================

st.set_page_config(
    page_title="Análisis de vehículos",
    page_icon="🚗",
    layout="wide"
)


# ==========================================
# 4. ENCABEZADO
# ==========================================

st.title("🚗 Análisis de vehículos usados")

st.header("📊 Exploración de datos del mercado automotriz")

st.write(
    """
    Esta aplicación permite explorar un conjunto de datos
    de anuncios de venta de vehículos usados.

    Puedes generar gráficos interactivos para analizar
    el kilometraje y los precios de los vehículos.
    """
)


# ==========================================
# 5. INFORMACIÓN GENERAL
# ==========================================

st.subheader("📋 Información del conjunto de datos")

st.write("Cantidad de registros:", len(car_data))

st.write("Columnas disponibles:", list(car_data.columns))


# ==========================================
# 6. BOTÓN PARA CONSTRUIR HISTOGRAMA
# ==========================================

hist_button = st.button("Construir histograma")


if hist_button:

    st.write(
        "📈 Histograma de la distribución del kilometraje "
        "de los vehículos."
    )

    # Crear histograma
    fig = go.Figure(
        data=[
            go.Histogram(
                x=car_data["odometer"],
                nbinsx=40,
                marker_color="#3498DB"
            )
        ]
    )

    # Personalizar gráfico
    fig.update_layout(
        title="Distribución del kilometraje de los vehículos",
        xaxis_title="Kilometraje",
        yaxis_title="Cantidad de vehículos",
        template="plotly_white"
    )

    # Mostrar gráfico
    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================
# 7. BOTÓN PARA CONSTRUIR GRÁFICO DE DISPERSIÓN
# ==========================================

scatter_button = st.button("Construir gráfico de dispersión")


if scatter_button:

    st.write(
        "🔎 Gráfico de dispersión que muestra la relación "
        "entre el precio y el kilometraje de los vehículos."
    )

    # Crear gráfico de dispersión
    fig = go.Figure(
        data=[
            go.Scatter(
                x=car_data["odometer"],
                y=car_data["price"],
                mode="markers",
                marker=dict(
                    color="#E67E22",
                    size=6,
                    opacity=0.5
                )
            )
        ]
    )

    # Personalizar gráfico
    fig.update_layout(
        title="Relación entre precio y kilometraje",
        xaxis_title="Kilometraje",
        yaxis_title="Precio ($)",
        template="plotly_white"
    )

    # Mostrar gráfico
    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================
# 8. PIE DE PÁGINA
# ==========================================

st.divider()

st.write(
    "🚘 Proyecto de análisis de datos desarrollado "
    "con Python, Pandas, Streamlit y Plotly."
)

