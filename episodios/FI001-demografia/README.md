# FI-001 · Demografía provincial: censos de 2010 y 2022

**Pregunta:** ¿Dónde se concentró el aumento de la población dominicana entre 2010 y 2022?

Esta investigación compara **31 provincias y el Distrito Nacional**. Puedes seguir los cálculos, examinar varios indicadores y realizar tus propias comparaciones con el [laboratorio interactivo](notebooks/FI001_explora_los_censos_2010_2022.ipynb).

## Datos utilizados y grado de verificación

Los valores provienen de una **transcripción estructurada de una tabla atribuida al Cuadro 4 del Informe General del X Censo Nacional de Población y Vivienda 2022 (ONE)**. El archivo CSV incluido **no fue descargado de la ONE**. Las cifras cumplen controles de consistencia interna, pero **el cotejo fila por fila con la publicación original sigue pendiente**. El enlace de referencia al PDF fue reportado como no disponible.

Consulta [procedencia, método de transcripción y cautelas](data/PROCEDENCIA.md).

## Resultados descriptivos que puedes reproducir

| Indicador | Resultado calculado a partir de la transcripción |
|---|---:|
| Población 2010 | 9,445,281 |
| Población 2022 | 10,773,983 |
| Aumento nacional | 1,328,702 (14.07 %) |
| Territorios que aumentaron habitantes | 32 de 32 |
| Territorios que perdieron participación nacional | 22 |
| Territorios que aumentaron participación nacional | 10 |
| Crecimiento porcentual de La Altagracia | 63.27 % |
| Participación de Santo Domingo, La Altagracia y San Cristóbal en el aumento nacional neto | 51.70 % |

Los resultados son **descriptivos**. Las cifras no demuestran por sí mismas cuánto aportaron la migración, el turismo, el empleo o las viviendas a los cambios de población.

## Cómo aprender con esta investigación

- **[Laboratorio Jupyter](notebooks/FI001_explora_los_censos_2010_2022.ipynb):** explora provincias, formula hipótesis y cambia las variables de los gráficos.
- **[Guía del laboratorio](notebooks/LEEME_LABORATORIO.md):** instrucciones para empezar.
- **[Matriz de evidencias](investigacion/matriz_trazabilidad.csv):** qué cálculo respalda cada afirmación y qué límites tiene.
- **[Datos de trabajo](data/PROCEDENCIA.md):** archivos utilizados y diferencias entre fuente primaria, transcripción e indicadores derivados.
- **[Script de controles](scripts/verificar_datos.py):** sumas, número de territorios y otras verificaciones internas.

## Ejecutar

Desde la raíz del repositorio (después de instalar las dependencias de `requirements.txt`):

```bash
python episodios/FI001-demografia/scripts/verificar_datos.py
cd episodios/FI001-demografia
jupyter lab
```

Abre el notebook desde `notebooks/`. No se sobrescriben los CSV originales al ejecutarlo.

## Límites de la interpretación

- Los censos son **dos fotografías temporales**, no una serie anual de observaciones.
- **Santo Domingo (provincia)** y **Distrito Nacional** son unidades distintas.
- Las tasas de crecimiento y los cambios de participación responden a preguntas diferentes.
- La concordancia de sumas nacionales no descarta posibles errores compensados entre filas.
- La transcripción, la comparabilidad censal y los derechos específicos de redistribución requieren revisión documental adicional.
