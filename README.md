# RD explicada con datos

**Datos públicos para entender la República Dominicana.**

Este repositorio acompaña al canal **RD explicada con datos**, un proyecto independiente que divulga investigaciones sobre la República Dominicana y ofrece recursos para aprender a trabajar con datos. Aquí encontrarás preguntas de investigación, conjuntos de trabajo, notebooks educativos, métodos de cálculo y controles de calidad.

## Explora una investigación

| Investigación | Pregunta | Materiales |
|---|---|---|
| [FI-001 · Demografía](episodios/FI001-demografia/README.md) | ¿Dónde se concentró el aumento de la población entre los censos de 2010 y 2022? | [Laboratorio interactivo](episodios/FI001-demografia/notebooks/FI001_explora_los_censos_2010_2022.ipynb) · [Procedencia](episodios/FI001-demografia/data/PROCEDENCIA.md) · [Evidencias](episodios/FI001-demografia/investigacion/matriz_trazabilidad.csv) |

> **Importante sobre FI-001.** Los datos provinciales se ofrecen como **una transcripción estructurada de una tabla atribuida a la Oficina Nacional de Estadística (ONE)**, no como un CSV oficial descargado de la ONE. La transcripción supera controles de coherencia interna, pero **no se ha cotejado todavía fila por fila con la publicación original**. El enlace de referencia al PDF fue reportado como no disponible. Consulta la [ficha de procedencia](episodios/FI001-demografia/data/PROCEDENCIA.md) antes de citar o reutilizar las cifras.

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
