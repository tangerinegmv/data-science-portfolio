# 01 · Análisis de datos y preprocesamiento

> **EN:** Exploratory data analysis and data cleaning: multi-file EDA on Olympic medals and preprocessing/regularization of a time series with missing values and irregular resolution.

## Contenido

### `olympic-medals-eda/`
Análisis exploratorio de medallas olímpicas (15 ediciones, de Lillehammer 1994 a París 2024).

- Carga y unión de múltiples archivos CSV con `glob` + `pandas`.
- Preguntas respondidas: máximos/mínimos de medallas por edición, existencia de empates, ranking de países y análisis de liderazgo.
- **Detección de ediciones con dominio extremo** usando diferencia relativa 1.º vs. 2.º y **z-score** por edición (identifica outliers sistémicos).
- Notebook: `olympic-medals-eda/olympic_medals_eda.ipynb` · Datos: `olympic-medals-eda/data_juegos_olimpicos/`

**Habilidades:** `pandas`, `groupby`, merge de fuentes, estadística descriptiva, z-scores, visualización.

### `time-series-preprocessing/`
Preparación de una serie temporal con resolución variable y datos faltantes.

- Estadística descriptiva de la serie (máx/mín, media, mediana, moda, desvío).
- Análisis de resolución y de la cantidad teórica de muestras diarias.
- Cálculo del porcentaje de filas faltantes y de `NULL`s.
- Algoritmo de completado de la serie (elección de resolución, `interpolate`/`ffill`) y discusión de *upsampling* vs. *downsampling*.
- Notebook: `time-series-preprocessing/time_series_preprocessing.ipynb` · Datos: `data_to_analyze.txt`

**Habilidades:** limpieza de datos, manejo de nulos, remuestreo temporal, interpolación.
