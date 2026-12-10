import pandas as pd
import numpy as np

datos = pd.read_csv("ensayos_limpio.csv")

# Pregunta 1. Cantidad de registros
print("\n1. Registros despues de la limpieza:")
print(len(datos))

# Seleccionar los ensayos a 28 dias
ensayos28 = datos[datos["edad_dias"] == 28].copy()

# Identificar los ensayos que cumplen
ensayos28["cumple"] = (
    ensayos28["resistencia_mpa"] >= ensayos28["fc_diseno_mpa"]
)

# Pregunta 2. Resistencia promedio por proveedor
promedio = ensayos28.groupby("proveedor")["resistencia_mpa"].mean()

print("\n2. Resistencia promedio en MPa:")
print(promedio.round(2))

# Pregunta 3. Porcentaje de cumplimiento
cumplimiento = ensayos28.groupby("proveedor")["cumple"].mean() * 100

print("\n3. Porcentaje de cumplimiento:")
print(cumplimiento.round(1))

# Pregunta 4. Coeficiente de variacion
media = ensayos28.groupby("proveedor")["indice_resistencia"].mean()
desviacion = ensayos28.groupby("proveedor")["indice_resistencia"].std()

cv = desviacion / media * 100

print("\n4. CV del indice de resistencia:")
print(cv.round(1))

# Pregunta 5. Cumplimiento por semestre
ensayos28["fecha_vaciado"] = pd.to_datetime(
    ensayos28["fecha_vaciado"]
)

ensayos28["mes"] = ensayos28["fecha_vaciado"].dt.month

ensayos28["semestre"] = np.where(
    ensayos28["mes"] <= 6,
    "Primer semestre",
    "Segundo semestre"
)

semestres = ensayos28.pivot_table(
    index="proveedor",
    columns="semestre",
    values="cumple",
    aggfunc="mean"
) * 100

print("\n5. Cumplimiento por semestre:")
print(semestres.round(1))

# Calcular la caida entre semestres
semestres["caida"] = (
    semestres["Primer semestre"] -
    semestres["Segundo semestre"]
)

print("\nCaida en puntos porcentuales:")
print(semestres["caida"].round(1))

print("\nProveedor con mayor caida:")
print(semestres["caida"].idxmax())

print("\nValor de la mayor caida:")
print(round(semestres["caida"].max(), 1))