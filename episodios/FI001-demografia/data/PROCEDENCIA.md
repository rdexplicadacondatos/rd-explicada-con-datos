# Procedencia y estado de verificación de FI-001

## Referencia bibliográfica identificada

**Institución:** Oficina Nacional de Estadística de la República Dominicana (ONE).  
**Publicación atribuida:** *Informe General del X Censo Nacional de Población y Vivienda 2022*.  
**Tabla de referencia:** Cuadro 4, página impresa 33, según los apuntes conservados de la investigación. **La localización exacta no ha podido cotejarse de nuevo** con el PDF original.

**Enlace anterior de referencia (reportado como roto):**  
`https://www.one.gob.do/media/vw4cxetq/informe-general-xcnpv-version-digital.pdf`

El enlace se conserva únicamente para identificar la referencia utilizada. **No se afirma que esté operativo ni que se haya descargado un documento de él durante esta revisión.** Para localizar otra copia, consulta el [sitio de la ONE](https://www.one.gob.do/) o su catálogo de publicaciones.

## Qué contienen los archivos

- `raw/poblacion_provincial_rd_2010_2022_ONE.csv`: **transcripción estructurada**, no CSV oficial de la ONE. El sufijo `ONE` identifica la institución a la que se atribuye la tabla, no el origen directo del archivo digital.
- `processed/fi001_indicadores_provinciales_2010_2022.csv`: indicadores calculados a partir de la transcripción.

**Unidad de análisis:** 31 provincias y Distrito Nacional (32 registros). Los datos de origen contienen poblaciones de 2010 y 2022 y una tasa anual atribuida a la tabla de la ONE. Esa tasa no debe confundirse con el crecimiento acumulado entre censos.

## Cómo se comprueba la coherencia interna

Se verifican el número y la unicidad de las unidades territoriales, la ausencia de aumentos negativos en la transcripción, los totales nacionales (**9,445,281** y **10,773,983**) y los principales indicadores derivados.

En el archivo procesado:

- `variacion_absoluta` = población 2022 − población 2010;
- `variacion_pct` = variación absoluta / población 2010 × 100;
- `participacion_2010_pct` y `participacion_2022_pct` = población territorial / población nacional del respectivo censo × 100;
- `cambio_participacion_pp` = participación 2022 − participación 2010, expresado en puntos porcentuales;
- `aporte_al_cambio_nacional_pct` = variación territorial / variación nacional × 100.

El archivo procesado incluye también una tasa anual aproximada calculada suponiendo **12 años exactos** entre fechas. Se mantiene únicamente como comparación matemática: no es una estimación oficial equivalente a la tasa media anual de la ONE.

## Qué no ha sido posible verificar

**No se realizó un cotejo independiente de cada fila con el documento original.** Los controles anteriores validan operaciones y sumas, pero no acreditan la exactitud de una transcripción, su representatividad, la comparabilidad integral de ambos censos ni su licencia de redistribución.

El valor de **Elías Piña para 2022 (64,614)** figura en la transcripción. Al no disponer de una copia accesible y cotejada de la tabla original, debe recibir la misma cautela que las restantes cifras; no se atribuye una discrepancia a ninguna fuente secundaria no identificada.

No se incorporan archivos cartográficos de terceros en este repositorio sin examinar sus condiciones de uso.
