# Procedencia y estado de verificación de FI-001

## Fuente y cotejo

Oficina Nacional de Estadística de la República Dominicana (ONE). [Informe General del X Censo Nacional de Población y Vivienda 2022](https://www.one.gob.do/media/xebmyq12/informe-general-xcnpv.pdf#page=66), Cuadro 4, página 66 de la edición enlazada.

El 17 de diciembre de 2026 se comparó la transcripción del equipo con la tabla de esa edición, por territorio y sin distinguir mayúsculas. Coincidieron las 64 poblaciones y las 32 tasas medias anuales. Se conservó la grafía «La Vega» para «La vega». El cuadro registra 64,614 habitantes en Elías Piña en 2022.

La referencia anterior apuntaba a otra dirección del PDF y a la página 33. La página 66 corresponde a la edición consultada para este cotejo. Se conservaron los valores originales del CSV.

## Qué contienen los archivos

- `raw/poblacion_provincial_rd_2010_2022_ONE.csv`: **transcripción estructurada**, no CSV oficial de la ONE. El sufijo `ONE` identifica la institución a la que corresponde la tabla, no el origen directo del archivo digital.
- `processed/fi001_indicadores_provinciales_2010_2022.csv`: indicadores calculados a partir de la transcripción.

**Unidad de análisis:** 31 provincias y Distrito Nacional (32 registros). Los datos de origen contienen poblaciones de 2010 y 2022 y la tasa media anual publicada por la ONE. Esa tasa no debe confundirse con el crecimiento acumulado entre censos.

## Cómo se comprueba la coherencia interna

Se verifican el número y la unicidad de las unidades territoriales, la ausencia de aumentos negativos en la transcripción, los totales nacionales (**9,445,281** y **10,773,983**) y los principales indicadores derivados.

En el archivo procesado:

- `variacion_absoluta` = población 2022 − población 2010;
- `variacion_pct` = variación absoluta / población 2010 × 100;
- `participacion_2010_pct` y `participacion_2022_pct` = población territorial / población nacional del respectivo censo × 100;
- `cambio_participacion_pp` = participación 2022 − participación 2010, expresado en puntos porcentuales;
- `aporte_al_cambio_nacional_pct` = variación territorial / variación nacional × 100.

El archivo procesado incluye también una tasa anual aproximada calculada suponiendo **12 años exactos** entre fechas. Se mantiene únicamente como comparación matemática: no es una estimación oficial equivalente a la tasa media anual de la ONE.

## Reproducir y verificar

Desde la raíz ejecuta `python episodios/FI001-demografia/scripts/verificar_datos.py`. Solo requiere Python 3.10 o posterior. El script comprueba la huella SHA-256 de la transcripción cotejada tras normalizar los saltos de línea y omitir la marca BOM. Si cambia la tabla o el orden de sus filas, revisa la fuente antes de actualizar la huella. Para obtener los indicadores recalculados en un archivo nuevo añade `--exportar ../indicadores.csv` y elige una ruta fuera del repositorio. El script rechaza destinos existentes.

La tasa aproximada es `100 × ((población 2022 / población 2010) ** (1 / 12) − 1)`. La última columna resta la tasa publicada a la aproximada, en puntos porcentuales. Se calculan los indicadores antes de redondear a dos decimales para el lector. La comprobación admite diferencias absolutas de hasta 10⁻⁹ en los indicadores decimales.

## Alcance

El cotejo cubre el Cuadro 4. La comparabilidad metodológica integral entre los censos y las condiciones de redistribución requieren revisión independiente. Consulta la [política de fuentes](../../../docs/licencias-y-fuentes.md).
