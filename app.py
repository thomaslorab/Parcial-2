import pandas as pd
import numpy as np
import streamlit as st

st.set_page_config(page_title="Control de calidad del concreto", layout="wide")

st.title("Control de calidad del concreto")
st.write("Análisis del cumplimiento de los proveedores a 28 días")

# Cargar los datos limpios
datos = pd.read_csv("ensayos_limpio.csv")
datos = datos[datos["edad_dias"] == 28].copy()

datos["fecha_vaciado"] = pd.to_datetime(datos["fecha_vaciado"])
datos["mes"] = datos["fecha_vaciado"].dt.strftime("%Y-%m")

# Identificar cumplimiento y ensayos criticos
datos["cumple"] = datos["resistencia_mpa"] >= datos["fc_diseno_mpa"]

datos["critico"] = datos["resistencia_mpa"] < datos["fc_diseno_mpa"] - 3.5

# Filtros
st.sidebar.header("Filtros de selección")

proyectos = sorted(datos["proyecto"].unique())

proyectos_elegidos = st.sidebar.multiselect(
    "Proyecto", proyectos, default=proyectos
)

filtrado = datos[datos["proyecto"].isin(proyectos_elegidos)]

# Filtro de proveedores
proveedores = sorted(filtrado["proveedor"].unique())

proveedores_elegidos = st.sidebar.multiselect(
    "Proveedor", proveedores, default=proveedores
)

filtrado = filtrado[filtrado["proveedor"].isin(proveedores_elegidos)]

# Filtro de meses
meses = sorted(filtrado["mes"].unique())

if len(meses) > 1:
    inicio, fin = st.sidebar.select_slider(
        "Rango de meses de vaciado",
        options=meses,
        value=(meses[0], meses[-1])
    )

    filtrado = filtrado[filtrado["mes"].between(inicio, fin)]

elif len(meses) == 1:
    st.sidebar.write("Mes disponible:", meses[0])

# Validar cantidad de ensayos
cantidad = len(filtrado)

if cantidad < 15:
    st.warning(f"Solo quedaron {cantidad} ensayos. No hay suficientes datos para realizar una comparación.")

else:
    # Metricas principales
    st.subheader("Indicadores generales")

    porcentaje = filtrado["cumple"].mean() * 100
    criticos = filtrado["critico"].sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Número de ensayos", cantidad)
    col2.metric("Cumplimiento", f"{porcentaje:.1f}%")
    col3.metric("Ensayos críticos", int(criticos))

    # Grafico de lineas
    st.subheader("Cumplimiento mensual por proveedor")

    mensual = filtrado.pivot_table(
        index="mes",
        columns="proveedor",
        values="cumple",
        aggfunc="mean"
    ) * 100

    st.line_chart(mensual)

    # Grafico de barras
    st.subheader("Cumplimiento por proveedor (%)")

    cumplimiento = filtrado.groupby("proveedor")["cumple"].mean() * 100

    st.bar_chart(cumplimiento)

    # Tabla resumen
    st.subheader("Resumen de proveedores")

    resumen = pd.DataFrame()

    resumen["Número de ensayos"] = filtrado.groupby("proveedor").size()

    resumen["Cumplimiento (%)"] = cumplimiento

    resumen["Índice promedio"] = filtrado.groupby("proveedor")["indice_resistencia"].mean()

    desviacion = filtrado.groupby("proveedor")["indice_resistencia"].std()

    resumen["CV (%)"] = desviacion / resumen["Índice promedio"] * 100

    resumen = resumen.round({
        "Cumplimiento (%)": 1,
        "Índice promedio": 2,
        "CV (%)": 1
    })

    st.dataframe(resumen)