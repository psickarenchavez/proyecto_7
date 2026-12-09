
# ==========================================
# 1. IMPORTAR LIBRERÍAS
# ==========================================

import streamlit as st
import pandas as pd
import plotly.graph_objects as go


# ==========================================
# 2. LEER EL CONJUNTO DE DATOS
# ==========================================


import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Leer el archivo detectando automáticamente el separador
car_data = pd.read_csv(
    "data/dataset_vehiculos.csv",
    sep=None,
    engine="python"
)

# Limpiar nombres de columnas
car_data.columns = car_data.columns.str.strip()

# Convertir las columnas numéricas
columnas_numericas = [
    "price",
    "model_year",
    "cylinders",
    "odometer",
    "days_listed"
]

for columna in columnas_numericas:
    car_data[columna] = pd.to_numeric(
        car_data[columna],
        errors="coerce"
    )

# Eliminar registros sin precio o kilometraje
car_data = car_data.dropna(
    subset=["price", "odometer"]
)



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

    st.write("Distribución del kilometraje de los vehículos")

    fig = go.Figure(
        data=[
            go.Histogram(
                x=car_data["odometer"],
                nbinsx=40
            )
        ]
    )

    fig.update_layout(
        title="Distribución del kilometraje",
        xaxis_title="Kilometraje",
        yaxis_title="Cantidad de vehículos",
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)


# ==========================================
# 7. BOTÓN PARA CONSTRUIR GRÁFICO DE DISPERSIÓN
# ==========================================


# BOTÓN PARA CONSTRUIR GRÁFICO DE DISPERSIÓN

scatter_button = st.button("Construir gráfico de dispersión")

if scatter_button:

    st.write(
        "Relación entre el precio y el kilometraje "
        "de los vehículos"
    )

    fig = go.Figure(
        data=[
            go.Scatter(
                x=car_data["odometer"],
                y=car_data["price"],
                mode="markers",
                marker=dict(
                    color="#3498DB",
                    size=6,
                    opacity=0.5
                )
            )
        ]
    )

    fig.update_layout(
        title="Relación entre precio y kilometraje",
        xaxis_title="Kilometraje",
        yaxis_title="Precio ($)",
        template="plotly_white"
    )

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

