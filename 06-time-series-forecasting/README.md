# 06 · Series de tiempo — Pronóstico SYM-H

> **EN:** Time-series forecasting of the SYM-H geomagnetic index using an LSTM with a sliding-window setup, scaling, grid search and walk-forward validation.

## Contenido

`sym-h-forecasting.ipynb` — predicción del índice geomagnético **SYM-H** (resolución de 1 minuto, febrero 2013, 40 320 registros).

Pasos:
1. **Análisis exploratorio:** máximo/mínimo, media, mediana, datos faltantes y visualización de la serie (incluyendo días puntuales).
2. **Ventana deslizante (sliding window):** construcción de secuencias de entrada/salida (`input_steps` → `output_steps`).
3. **Modelo LSTM** en Keras: `Input(input_steps, 1)` → `LSTM(unidades)` → `Dense(output_steps)`.
4. **Escalado** con `StandardScaler` (y vuelta a la escala original al predecir).
5. **Grid search** sobre unidades y `learning_rate` monitoreando RMSE de validación.
6. **Validación walk-forward** sobre el conjunto de testeo.

| Métrica (test) | Valor |
|----------------|-------|
| MAE | **0.598** |
| RMSE | **0.793** |

**Habilidades:** LSTM, Keras, sliding window, escalado, grid search, validación temporal, MAE/RMSE.
