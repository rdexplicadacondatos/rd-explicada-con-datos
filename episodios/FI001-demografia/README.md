# FI-001 · Demografía provincial: censos de 2010 y 2022

**Pregunta:** ¿Dónde se concentró el aumento de la población dominicana entre 2010 y 2022?

Esta investigación compara **31 provincias y el Distrito Nacional**. Puedes seguir los cálculos, examinar varios indicadores y realizar tus propias comparaciones con el [laboratorio interactivo](notebooks/FI001_explora_los_censos_2010_2022.ipynb).

## Tres hallazgos

Entre 2010 y 2022 la población pasó de 9,445,281 a 10,773,983 habitantes. El aumento fue de 1,328,702 personas (14.07 %). Las claves E01–E14 remiten a la [matriz de evidencias](investigacion/matriz_trazabilidad.csv).

### 01 · Santiago ganó habitantes y perdió peso nacional

Los 32 territorios crecieron. Diez ganaron participación y 22 la perdieron. Santiago pasó de 963,422 a 1,074,679 habitantes. Sumó 111,257 personas y creció un 11.55 %, por debajo del crecimiento nacional. Su participación bajó del 10.20 % al 9.97 %, una pérdida de 0.23 puntos porcentuales. **Short 2 · E01–E06.**

### 02 · La Altagracia tuvo el mayor crecimiento porcentual

Pasó de 273,210 a 446,060 habitantes. Sumó 172,850 personas y creció un 63.27 %, unas 4.50 veces el crecimiento porcentual nacional. La cifra abarca toda la provincia, incluida Punta Cana. **Short 1 · E04, E07–E08.**

### 03 · Tres provincias frente a los otros 29 territorios

Santo Domingo (+395,218), La Altagracia (+172,850) y San Cristóbal (+118,898) sumaron 686,966 personas, el 51.70 % del aumento nacional neto. Los otros 29 territorios, incluido el Distrito Nacional, sumaron 641,736 personas (48.30 %). **Short 3 · E09–E13.**

## Datos y verificación

El equipo transcribió y cotejó las cifras de los 32 territorios con el [Cuadro 4 del Informe General del X Censo de la ONE, página 66](https://www.one.gob.do/media/xebmyq12/informe-general-xcnpv.pdf#page=66). Consulta la [procedencia](data/PROCEDENCIA.md), la [transcripción](data/raw/poblacion_provincial_rd_2010_2022_ONE.csv) y los [indicadores calculados](data/processed/fi001_indicadores_provinciales_2010_2022.csv).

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
- La comparabilidad censal y los derechos de redistribución requieren revisión adicional. Los datos por sí solos no permiten atribuir los cambios a turismo, empleo o migración.
