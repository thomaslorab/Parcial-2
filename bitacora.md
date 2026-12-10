Bitácora de uso de IA

Materia: Fundamentos de Programación
Parcial: 2
Versión: A

Etapa 1. Limpieza de datos

## Entrada 1

Prompt (copiado textualmente): [Copiar el mensaje inicial donde envié las instrucciones del parcial].

Qué respondió la IA: Me orientó sobre cómo explorar el archivo utilizando pandas e identificar los errores antes de realizar la limpieza.

Decisión: Aceptado.

Por qué: Los métodos utilizados estaban permitidos por el profesor y me ayudaron a conocer los datos originales.

Cómo verifiqué que el resultado era correcto: Ejecuté el código en la terminal y obtuve 1236 registros, 12 columnas y 36 identificadores duplicados.

## Entrada 2

Prompt (copiado textualmente): [Copiar los resultados de la exploración que envié a ChatGPT].

Qué respondió la IA: Generó un código para realizar las 14 condiciones de limpieza utilizando pandas y numpy.

Decisión: Modificado.

Por qué: El código funcionó, pero algunas fechas quedaron fuera del rango permitido y aparecieron 39 vaciados en domingo.

Cómo verifiqué que el resultado era correcto: Ejecuté limpieza.py y revisé los resultados que aparecieron en la terminal, identificando el problema de las fechas.

## Entrada 3

Prompt (copiado textualmente): [Copiar el mensaje con los resultados de limpieza donde aparecieron los 39 vaciados en domingo].

Qué respondió la IA: Propuso corregir las fechas utilizando dos formatos específicos con pd.to_datetime() y fillna().

Decisión: Aceptado.

Por qué: Permitió corregir las fechas sin eliminar registros válidos.

Cómo verifiqué que el resultado era correcto: Ejecuté nuevamente el código y obtuve 1125 registros, cero duplicados, cero fechas faltantes y cero vaciados en domingo. Las fechas quedaron entre el 2 de febrero y el 30 de noviembre de 2026.

## Entrada 4

Prompt (copiado textualmente): chat pero no se me crea nada que diga ensayos_limpios.csv no lo veo

Qué respondió la IA: Me indicó utilizar el comando dir para comprobar si el archivo se había generado.

Decisión: Aceptado.

Por qué: Me permitió comprobar la existencia del archivo sin modificarlo.

Cómo verifiqué que el resultado era correcto: Revisé la terminal y el explorador de archivos, donde confirmé que ensayos_limpio.csv se había generado correctamente.el problema de las fechas.


# Etapa 2. Análisis

## Entrada 5

Prompt (copiado textualmente): [Copiar el mensaje completo donde envié las instrucciones de las etapas 2 y 3 para guiarame en mi trabajo].

Qué respondió la IA: Me proporcionó un código para responder las cinco preguntas del análisis utilizando pandas y numpy.

Decisión: Aceptado.

Por qué: El código utiliza los métodos permitidos por el profesor y trabaja con el archivo limpio y los ensayos a 28 días para las comparaciones entre proveedores.

Cómo verifiqué que el resultado era correcto: Ejecuté analisis.py en la terminal y obtuve los resultados de las cinco preguntas. Confirmé que quedaron 1125 registros y que Mezclas Del Valle presentó la mayor caída de cumplimiento, con 40.0 puntos porcentuales.

## Entrada 6

Prompt (copiado textualmente): [Copiar los resultados completos de analisis.py enviados a ChatGPT].

Qué respondió la IA: Organizó las respuestas del análisis junto con los métodos utilizados para obtener cada resultado.

Decisión: Aceptado.

Por qué: Las respuestas corresponden a los resultados obtenidos al ejecutar el código.

Cómo verifiqué que el resultado era correcto: [Completar después de comparar los valores de respuestas.md con los resultados de la terminal].

# Etapa 3. Dashboard

## Entrada 7


Prompt (copiado textualmente): listo chat guiame con la ultima etapa para finalizar mi parcial2

Qué respondió la IA: Generó el código de una aplicación en Streamlit con filtros encadenados, métricas, gráficos y una tabla resumen por proveedor.

Decisión: Aceptado.

Por qué: El código utiliza los métodos permitidos y cumple con los requisitos solicitados para el dashboard.

Cómo verifiqué que el resultado era correcto: Cómo verifiqué que el resultado era correcto: Ejecuté la aplicación con streamlit run app.py. Comprobé que aparecieran las métricas, los gráficos y la tabla resumen. Probé el filtro de Hospital Itagüí y observé que los proveedores y los resultados cambiaron correctamente, mostrando 40 ensayos y un cumplimiento del 90.0 %.