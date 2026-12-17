# RD explicada con datos

**Datos públicos para entender la República Dominicana.**

Este repositorio acompaña al canal **RD explicada con datos**, un proyecto independiente que divulga investigaciones sobre la República Dominicana y ofrece recursos para aprender a trabajar con datos. Aquí encontrarás preguntas de investigación, conjuntos de trabajo, notebooks educativos, métodos de cálculo y controles de calidad.

## Explora una investigación

| Investigación | Pregunta | Materiales |
|---|---|---|
| [FI-001 · Demografía](episodios/FI001-demografia/README.md) | ¿Dónde se concentró el aumento de la población entre los censos de 2010 y 2022? | [Laboratorio interactivo](episodios/FI001-demografia/notebooks/FI001_explora_los_censos_2010_2022.ipynb) · [Procedencia](episodios/FI001-demografia/data/PROCEDENCIA.md) · [Evidencias](episodios/FI001-demografia/investigacion/matriz_trazabilidad.csv) |

## Tres hallazgos de FI-001

Santiago ganó habitantes y perdió peso nacional. La Altagracia registró el mayor crecimiento porcentual. Tres provincias concentraron el 51.70 % del aumento nacional. [Consulta los cálculos de cada hallazgo](episodios/FI001-demografia/README.md#tres-hallazgos).

El equipo transcribió los datos y cotejó los 32 territorios con el [Cuadro 4 del Informe General del X Censo de la ONE, página 66](https://www.one.gob.do/media/xebmyq12/informe-general-xcnpv.pdf#page=66). La [ficha de procedencia](episodios/FI001-demografia/data/PROCEDENCIA.md) detalla el alcance del cotejo y las condiciones que quedan por revisar.

## Aprende investigando

El [laboratorio de FI-001](episodios/FI001-demografia/notebooks/FI001_explora_los_censos_2010_2022.ipynb) propone un recorrido práctico: formula hipótesis, revisa datos, calcula indicadores, cambia selecciones y explica con evidencia por qué el crecimiento absoluto, el porcentual y la participación nacional cuentan historias diferentes.

**No necesitas experiencia avanzada.** Se recomienda familiaridad básica con Python. Los resultados que aparecen en GitHub son una vista previa; los controles interactivos funcionan al ejecutar el notebook en Jupyter.

## Ejecutar FI-001

Requisitos: Python 3.10 o posterior. Desde la raíz del repositorio:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS / Linux
python -m pip install -r requirements.txt
python episodios/FI001-demografia/scripts/verificar_datos.py
cd episodios/FI001-demografia
jupyter lab
```

Abre `notebooks/FI001_explora_los_censos_2010_2022.ipynb` y ejecuta sus celdas en orden. El notebook **no modifica ni sobrescribe automáticamente los archivos CSV**.

## Cómo trabajamos

Los análisis distinguen los datos observados de las interpretaciones y explican sus limitaciones. Consulta la [metodología](docs/metodologia.md), los [principios editoriales](docs/principios-editoriales.md) y la [política de licencias y atribución](docs/licencias-y-fuentes.md).

**Independencia:** el canal no representa a la ONE ni a las instituciones citadas como fuentes.

## Errores, preguntas y propuestas

Para informar de un posible error, compartir una fuente o proponer una investigación, utiliza las *Issues* del repositorio y revisa [cómo colaborar](CONTRIBUTING.md). Una comprobación matemática no debe confundirse con una verificación documental de la fuente.
