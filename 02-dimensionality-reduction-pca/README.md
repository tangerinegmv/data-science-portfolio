# 02 · Reducción de dimensionalidad (PCA)

> **EN:** Principal Component Analysis from the ground up, plus a real comparison of linear regression on the original features versus PCA-reduced features (California Housing).

## Contenido

### `pca-fundamentals.ipynb`
Construcción del PCA paso a paso sobre un set de datos propio.

- Análisis de correlación entre variables (coeficiente de Pearson).
- Diferencia entre **varianza** y **desviación estándar**.
- Por qué es imprescindible **estandarizar** antes de aplicar PCA (las escalas dominan la varianza).
- Interpretación de componentes principales.

### `pca-vs-linear-regression-california-housing.ipynb`
Comparación cuantitativa de una regresión lineal:

- **(i)** con las 8 variables originales de *California Housing*, y
- **(ii)** con los componentes de PCA que explican ≥ 95 % de la varianza (6 componentes).

| Modelo | Variables | MSE test | R² test |
|--------|-----------|----------|---------|
| Original | 8 features | 0.556 | **0.576** |
| PCA (95 %) | 6 componentes | 0.671 | 0.488 |

**Conclusión:** reducir la dimensión de 8 a 6 empeoró el MSE de test ≈ 21 %; los componentes descartados contenían información predictiva relevante. Muestra que PCA no siempre mejora un modelo supervisado.

**Habilidades:** PCA, `scikit-learn`, regresión lineal, MSE/R², comparación de modelos.
