# Laboratorio de FI-001 · ¿Dónde creció la República Dominicana?

Nivel inicial a intermedio. Usarás Python, listas de diccionarios y gráficos SVG en IPython.

## Empezar

Sigue las [instrucciones de instalación](../../../README.md#ejecutar-fi-001) y abre el [notebook](FI001_explora_los_censos_2010_2022.ipynb) en JupyterLab. Ejecuta las celdas en orden. En GitHub puedes consultar los ejemplos guardados. Para mover los selectores necesitas ejecutar las celdas en Jupyter con ipywidgets.

## Tres experimentos

1. Selecciona Santiago o ejecuta `explorar_provincia("Santiago")`. ¿Por qué baja su participación si aumentó su población?
2. Ejecuta `mostrar_ranking("Crecimiento porcentual", 8)` y compara con el ranking de habitantes adicionales. ¿Qué lugar ocupa La Altagracia en cada uno?
3. En la sección 6 cambia la lista a `["Santiago", "Azua", "La Vega"]`. Ejecuta la celda de selección y compara el resultado con las tres provincias de mayor aumento.

Para experimentar con los datos crea una copia con `prueba = [fila.copy() for fila in filas]`. El ejemplo de pandas de la sección 8 es opcional. Para probarlo instala pandas en el mismo entorno con `python -m pip install pandas`.

## Conservar resultados

El notebook lee los CSV y presenta las tablas y los gráficos en la sesión. Si exportas una figura o tabla, indica la pregunta, el período, la unidad, los parámetros y la [fuente cotejada](../data/PROCEDENCIA.md). Antes de compartir tus resultados distingue el crecimiento acumulado de la tasa anual y los porcentajes de los puntos porcentuales.
