import pandas as pd
import numpy as np

# Leer el archivo original
datos = pd.read_csv("dataset (1).csv")

print("Registros originales:", len(datos))

# 1. Cambiar los nombres de las columnas
datos.columns = [
    "id_ensayo", "proyecto", "elemento", "proveedor",
    "fc_diseno_mpa", "fecha_vaciado", "edad_dias",
    "diametro_mm", "carga_kn", "asentamiento_cm",
    "temperatura_c", "laboratorista"
]

# 2. Organizar los textos
datos["proyecto"] = datos["proyecto"].str.strip().str.title()
datos["elemento"] = datos["elemento"].str.strip().str.title()
datos["proveedor"] = datos["proveedor"].str.strip().str.title()
datos["laboratorista"] = datos["laboratorista"].str.strip().str.title()

# 3. Reemplazar datos ausentes
datos = datos.replace(["-", "sin dato", "N/A", ""], np.nan)

# 4. Eliminar ensayos duplicados
datos = datos.drop_duplicates(subset="id_ensayo", keep="first")

# 5. Convertir la resistencia de diseño a MPa
datos["fc_diseno_mpa"] = datos["fc_diseno_mpa"].replace({
    "3000 psi": "21",
    "4000 psi": "28",
    "5000 psi": "35",
    "21 MPa": "21",
    "28 MPa": "28",
    "35 MPa": "35"
})

datos["fc_diseno_mpa"] = pd.to_numeric(datos["fc_diseno_mpa"], errors="coerce")

datos["edad_dias"] = pd.to_numeric(datos["edad_dias"], errors="coerce")
datos["diametro_mm"] = pd.to_numeric(datos["diametro_mm"], errors="coerce")

datos["carga_kn"] = pd.to_numeric(
    datos["carga_kn"].str.replace(",", ".", regex=False),
    errors="coerce"
)

datos["asentamiento_cm"] = pd.to_numeric(
    datos["asentamiento_cm"].str.replace(",", ".", regex=False),
    errors="coerce"
)

datos["temperatura_c"] = pd.to_numeric(
    datos["temperatura_c"].str.replace(",", ".", regex=False),
    errors="coerce"
)

# 6. Organizar las fechas
fechas = datos["fecha_vaciado"]

datos["fecha_vaciado"] = pd.to_datetime(
    fechas, format="%Y-%m-%d", errors="coerce"
).fillna(
    pd.to_datetime(fechas, format="%d/%m/%Y", errors="coerce")
)

# 7. Corregir los diametros
datos["diametro_mm"] = datos["diametro_mm"].replace({
    10: 100,
    15: 150
})

# 8. Conservar las edades validas
datos = datos[datos["edad_dias"].isin([7, 14, 28])]

# 9. Eliminar cargas faltantes, negativas o iguales a cero
datos = datos[datos["carga_kn"].notna()]
datos = datos[datos["carga_kn"] > 0]

# 10. Calcular la resistencia a la compresion
datos["resistencia_mpa"] = (
    datos["carga_kn"] * 1000 /
    (np.pi * (datos["diametro_mm"] / 2) ** 2)
)

datos = datos[datos["resistencia_mpa"] <= 80]

# 11. Validar la temperatura
datos["temperatura_c"] = datos["temperatura_c"].where(
    datos["temperatura_c"].between(5, 40),
    np.nan
)

# 12 y 13. Validar el asentamiento sin rellenar datos
datos["asentamiento_cm"] = datos["asentamiento_cm"].where(
    datos["asentamiento_cm"].between(0, 25),
    np.nan
)

# 14. Calcular el indice de resistencia
datos["indice_resistencia"] = (
    datos["resistencia_mpa"] / datos["fc_diseno_mpa"]
)

# Guardar el archivo limpio
datos.to_csv("ensayos_limpio.csv", index=False)

# Verificar los resultados
print("Registros limpios:", len(datos))
print("Duplicados:", datos["id_ensayo"].duplicated().sum())
print("Diametros:", datos["diametro_mm"].unique())
print("Edades:", datos["edad_dias"].unique())
print("Resistencia maxima:", datos["resistencia_mpa"].max())
print("Fechas faltantes:", datos["fecha_vaciado"].isna().sum())
print("Vaciados en domingo:", (datos["fecha_vaciado"].dt.day_of_week == 6).sum())
print("Fecha minima:", datos["fecha_vaciado"].min())
print("Fecha maxima:", datos["fecha_vaciado"].max())
print(datos.isna().sum())
print("Archivo limpio generado correctamente")