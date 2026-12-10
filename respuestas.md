# Etapa 2. Análisis de datos

## 1. ¿Cuántos registros quedaron después de la limpieza?

Después de realizar la limpieza quedaron 1125 registros de los 1236 originales.

**Método utilizado:** len().

## 2. ¿Cuál es la resistencia promedio a 28 días de cada proveedor?

| Proveedor | Resistencia promedio (MPa) |
|---|---:|
| Concretera Andina | 29.31 |
| Mezclas Del Valle | 27.13 |
| Premezclados Norte | 29.92 |

Premezclados Norte presenta la mayor resistencia promedio a los 28 días.

**Métodos utilizados:** filtrado booleano, groupby(), mean() y round(2).

## 3. ¿Cuál es el porcentaje de cumplimiento de cada proveedor?

| Proveedor | Cumplimiento |
|---|---:|
| Concretera Andina | 74.5 % |
| Mezclas Del Valle | 59.8 % |
| Premezclados Norte | 95.8 % |

Premezclados Norte presenta el mayor porcentaje de cumplimiento.

**Métodos utilizados:** comparación entre columnas, groupby(), mean() y round(1).

## 4. ¿Cuál es el CV del índice de resistencia a 28 días de cada proveedor?

| Proveedor | CV |
|---|---:|
| Concretera Andina | 14.5 % |
| Mezclas Del Valle | 10.9 % |
| Premezclados Norte | 6.3 % |

Premezclados Norte presenta la menor variación en su índice de resistencia.

**Métodos utilizados:** groupby(), mean(), std(), operaciones entre series y round(1).

## 5. ¿Cuál es el porcentaje de cumplimiento de cada proveedor en el primer y segundo semestre?

| Proveedor | Primer semestre | Segundo semestre |
|---|---:|---:|
| Concretera Andina | 74.2 % | 74.8 % |
| Mezclas Del Valle | 79.6 % | 39.6 % |
| Premezclados Norte | 94.9 % | 96.8 % |

El proveedor que tuvo la mayor caída fue Mezclas Del Valle, pasando de un cumplimiento del 79.6 % en el primer semestre al 39.6 % en el segundo semestre, con una disminución de 40.0 puntos porcentuales.

**Métodos utilizados:** pd.to_datetime(), dt.month, np.where(), pivot_table(), idxmax(), max() y round(1).