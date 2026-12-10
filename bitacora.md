Bitácora de uso de IA

Materia: Fundamentos de Programación
Parcial: 2
Versión: A

Etapa 1. Limpieza de datos

## Entrada 1

Hora: [Hora real de inicio]

Herramienta de IA: ChatGPT

Prompt (copiado textualmente): [Copiar el mensaje inicial donde envié las instrucciones del parcial].

Qué respondió la IA: Me orientó sobre cómo explorar el archivo utilizando pandas e identificar los errores antes de realizar la limpieza.

Decisión: Aceptado.

Por qué: Los métodos utilizados estaban permitidos por el profesor y me ayudaron a conocer los datos originales.

Cómo verifiqué que el resultado era correcto: Ejecuté el código en la terminal y obtuve 1236 registros, 12 columnas y 36 identificadores duplicados.

## Entrada 2

Hora: [Hora real]

Herramienta de IA: ChatGPT

Prompt (copiado textualmente): [Copiar los resultados de la exploración que envié a ChatGPT].

Qué respondió la IA: Generó un código para realizar las 14 condiciones de limpieza utilizando pandas y numpy.

Decisión: Modificado.

Por qué: El código funcionó, pero algunas fechas quedaron fuera del rango permitido y aparecieron 39 vaciados en domingo.

Cómo verifiqué que el resultado era correcto: Ejecuté limpieza.py y revisé los resultados que aparecieron en la terminal, identificando el problema de las fechas.

## Entrada 3

Hora: [Hora real de la corrección]

Herramienta de IA: ChatGPT

Prompt (copiado textualmente): [Copiar el mensaje con los resultados de limpieza donde aparecieron los 39 vaciados en domingo].

Qué respondió la IA: Propuso corregir las fechas utilizando dos formatos específicos con pd.to_datetime() y fillna().

Decisión: Aceptado.

Por qué: Permitió corregir las fechas sin eliminar registros válidos.

Cómo verifiqué que el resultado era correcto: Ejecuté nuevamente el código y obtuve 1125 registros, cero duplicados, cero fechas faltantes y cero vaciados en domingo. Las fechas quedaron entre el 2 de febrero y el 30 de noviembre de 2026.

## Entrada 4

Hora: [Hora real]

Herramienta de IA: ChatGPT

Prompt (copiado textualmente): chat pero no se me crea nada que diga ensayos_limpios.csv no lo veo

Qué respondió la IA: Me indicó utilizar el comando dir para comprobar si el archivo se había generado.

Decisión: Aceptado.

Por qué: Me permitió comprobar la existencia del archivo sin modificarlo.

Cómo verifiqué que el resultado era correcto: Revisé la terminal y el explorador de archivos, donde confirmé que ensayos_limpio.csv se había generado correctamente.el problema de las fechas.