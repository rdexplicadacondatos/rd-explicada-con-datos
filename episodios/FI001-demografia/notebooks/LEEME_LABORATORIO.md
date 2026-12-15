# Laboratorio de datos: ¿Dónde creció la República Dominicana?

**Notebook:** [FI001_explora_los_censos_2010_2022.ipynb](FI001_explora_los_censos_2010_2022.ipynb)  
**Nivel:** inicial–intermedio · Python, Pandas y Matplotlib

En este laboratorio formularás hipótesis, comprobarás la estructura de un conjunto de datos, calcularás indicadores y explorarás cómo cambia una conclusión según la métrica elegida. Los ejercicios están pensados para modificar código y contrastar interpretaciones, no solo observar resultados terminados.

## Empezar

Desde la raíz del repositorio:

```bash
python -m pip install -r requirements.txt
cd episodios/FI001-demografia
jupyter lab
```

Abre el notebook y ejecuta las celdas de arriba hacia abajo. Los selectores de `ipywidgets` funcionan al ejecutar el notebook en Jupyter; GitHub muestra principalmente sus resultados estáticos.

## Datos y cautelas

La tabla de población es una **transcripción estructurada atribuida a una publicación de la ONE**, no una descarga oficial en CSV. **Aún no hay cotejo de cifras fila por fila con la tabla original**, cuyo enlace anterior fue reportado como no disponible. Los controles automatizados comprueban consistencia interna, no autenticidad documental. Lee [PROCEDENCIA.md](../data/PROCEDENCIA.md) antes de citar los resultados.

## Experimenta sin alterar la fuente

Modifica copias de los `DataFrame` dentro de Jupyter. El notebook no sobrescribe los CSV, no exporta archivos automáticamente y permite reiniciar el kernel para volver a los datos iniciales.
