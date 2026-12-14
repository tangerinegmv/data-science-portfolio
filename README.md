# Introducción a la Ciencia de Datos — Portafolio

> **EN:** Hands-on data science portfolio built during my *Introduction to Data Science* course. It covers the full workflow — exploratory analysis, PCA, regression, supervised classification (decision trees, SVM), clustering, neural networks, time-series forecasting and big data with Spark. Each numbered folder is a self-contained project with its notebook, data and a short write-up.

**Gimenez Maria Victoria** — Data Science · Machine Learning · Analytics

---

## Habilidades demostradas

| Área | Técnicas y herramientas |
|------|-------------------------|
| **Análisis de datos / EDA** | `pandas`, `NumPy`, agrupaciones, rankings, estadística descriptiva, detección de outliers, z-scores, análisis de correlación (Pearson) |
| **Preprocesamiento** | Limpieza de datos, tratamiento de nulos, remuestreo de series temporales, interpolación (`ffill`/`interpolate`), estandarización (`StandardScaler`) |
| **Reducción de dimensionalidad** | PCA, varianza explicada (≥95 %), comparación con/sin reducción |
| **Regresión** | Regresión lineal, métricas MSE / R², train/test split |
| **Clasificación** | Árboles de decisión (ID3), SVM lineal, MLP con Keras, métricas precision / recall / F1, matrices de confusión, balanceo de clases |
| **Clustering** | K-Means, codo/elbow, silueta, segmentación de clientes, purity y Adjusted Rand Index |
| **Series de tiempo** | Análisis exploratorio, ventana deslizante (sliding window), LSTM, validación *walk-forward*, MAE / RMSE |
| **Big Data** | `PySpark` / Databricks DataFrames, joins y agregaciones, Hadoop MapReduce (mapper/reducer) |
| **Visualización** | `Matplotlib`, `Seaborn`, `Plotly` (2D y 3D), curvas de pérdida |

**Lenguaje:** Python · **Entorno:** Jupyter Notebook / Databricks

---

## Proyectos por tema

| # | Tema | Proyecto | Técnicas clave | Resultado destacado |
|---|------|----------|----------------|---------------------|
| 01 | Análisis de datos y preprocesamiento | [Medallas olímpicas](01-data-analysis-and-preprocessing/olympic-medals-eda) | EDA, `groupby`, z-scores, rankings | Detección de ediciones con liderazgo dominante |
| 01 | Análisis de datos y preprocesamiento | [Preprocesamiento de series de tiempo](01-data-analysis-and-preprocessing/time-series-preprocessing) | Nulos, remuestreo, interpolación | Serie regularizada a resolución fija |
| 02 | Reducción de dimensionalidad | [Fundamentos de PCA](02-dimensionality-reduction-pca) | PCA, correlación, estandarización | Base teórica + práctica |
| 02 | Reducción de dimensionalidad | [PCA vs. regresión lineal (California Housing)](02-dimensionality-reduction-pca) | PCA, regresión, MSE/R² | R² 0.58 sin PCA vs. 0.49 con 6 PCs |
| 03 | Clasificación | [Diabetes — árbol de decisión](03-classification/decision-tree-diabetes) | ID3, recall en salud | Accuracy 0.75 · Recall 0.85 · F1 0.70 |
| 03 | Clasificación | [Tic-Tac-Toe](03-classification/decision-tree-tictactoe) | Clasificación binaria | Accuracy 92.7 % · F1 0.94 |
| 03 | Clasificación | [Iris — SVM lineal](03-classification/svm-iris) | SVM, margen, vectores de soporte | Accuracy y F1 = 1.00 con pétalos |
| 04 | Clustering | [Mall Customers — K-Means](04-clustering) | K-Means, segmentación | Identificación de segmentos de clientes |
| 05 | Redes neuronales | [Ionosphere — ANN](05-neural-networks) | MLP Keras, balanceo, F1 | Clasificación de retornos de radar |
| 06 | Series de tiempo | [Pronóstico SYM-H](06-time-series-forecasting) | LSTM, sliding window, grid search | MAE 0.60 · RMSE 0.79 |
| 07 | Big Data | [Airlines — Spark/Databricks + MapReduce](07-big-data-spark) | PySpark, joins, agregaciones | Pipeline de vuelos + WordCount |

---

## Estructura del repositorio

```
.
├── 01-data-analysis-and-preprocessing/
│   ├── olympic-medals-eda/
│   └── time-series-preprocessing/
├── 02-dimensionality-reduction-pca/
├── 03-classification/
│   ├── decision-tree-diabetes/
│   ├── decision-tree-tictactoe/
│   └── svm-iris/
├── 04-clustering/
├── 05-neural-networks/
├── 06-time-series-forecasting/
├── 07-big-data-spark/
│   ├── wordcount/          # Hadoop MapReduce
│   ├── reference/          # enunciado del TP
│   └── data/               # datos (pesados excluidos, ver nota)
├── requirements.txt
└── README.md
```

---

## Cómo ejecutar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Los notebooks están guardados con sus salidas, por lo que pueden leerse directamente en GitHub sin ejecutarlos.

## Nota sobre los datos

- El entorno virtual (`.venv/`) **no** se versiona (ver `.gitignore`).
- Los datos crudos de vuelos del proyecto de Big Data (`airlines_a.csv` ≈ 100 MB y `airlines.parquet` ≈ 37 MB) **se excluyen** para respetar los límites de GitHub. Ver [`07-big-data-spark/README.md`](07-big-data-spark/README.md) para instrucciones de reproducción.
- El resto de los datasets es de tamaño reducido y se incluye en cada proyecto.
