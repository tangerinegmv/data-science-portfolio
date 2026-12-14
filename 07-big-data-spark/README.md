# 07 · Big Data — Spark / Databricks + MapReduce

> **EN:** A data-engineering pipeline on flight data using PySpark DataFrames in Databricks (ETL, joins, aggregations) plus a classic Hadoop MapReduce WordCount implementation.

## Contenido

### `databricks-airlines.ipynb` — Pipeline de vuelos (PySpark / Databricks)
Trabajo sobre datos de vuelos y aerolíneas:

- Copia de respaldo del archivo original y lectura de los CSV en DataFrames.
- Análisis de columnas, cantidad de registros y tipos de datos.
- Selección de columnas relevantes (`OP_CARRIER`, `ORIGIN`, `DEST`, `DEP_TIME`, `DEP_DELAY`, `ARR_TIME`, `ARR_DELAY`, `DISTANCE`, `FL_DATE`).
- **Join** de vuelos con el catálogo de aerolíneas para agregar descripciones.
- **Agregaciones**: cantidad de vuelos por empresa, entre otras.

### `wordcount/` — Hadoop MapReduce
Implementación clásica **mapper / reducer** para contar palabras:

- `mapper.py` — emite `(palabra, 1)`.
- `reducer.py` — suma las apariciones por palabra.
- `libro3.txt` — texto de entrada.

```bash
cat libro3.txt | python mapper.py | sort | python reducer.py
```

### Datos
- `data/L_UNIQUE_CARRIERS.csv` — catálogo de aerolíneas (incluido).
- `data/airlines_a.csv` (~100 MB) y `data/airlines.parquet` (~37 MB) — **excluidos del repositorio** por los límites de tamaño de GitHub.

**Cómo reproducir:** descargá los datos de vuelos (BTS *Airline On-Time Performance*) y colocá `airlines_a.csv`, `airlines.parquet` y `L_UNIQUE_CARRIERS.csv` en `data/`. El notebook original apunta a rutas de Databricks (`/Volumes/workspace/default/datos-tp5/`), ajustá las rutas a `data/` para ejecutarlo localmente.

`reference/tp5_consigna.pdf` — enunciado del trabajo práctico.

**Habilidades:** PySpark, DataFrames, joins, agregaciones, ETL, Databricks, Hadoop MapReduce.
