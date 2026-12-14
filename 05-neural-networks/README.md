# 05 · Redes neuronales

> **EN:** Feed-forward neural networks (MLP) with Keras/TensorFlow for radar-return classification, including class-imbalance handling and a comparison against unsupervised K-Means.

## Contenido

`ann-ionosphere.ipynb` — clasificación de retornos de radar de la ionósfera como `good` / `bad` a partir de 34 mediciones (parte real e imaginaria de 17 señales).

### Problema 1 — Clasificador supervisado (MLP)
- Dataset desbalanceado (225 `good` / 126 `bad`, ≈ 1.8:1).
- Pipeline correcto: **split train/test → ajustar `StandardScaler` con train → balancear solo el train → entrenar** (evita fuga de datos).
- Diseño de la red: capas ocultas `Dense`, activaciones `ReLU`/`tanh`, salida `sigmoid`, `binary_crossentropy` + Adam.
- Evaluación honesta con **precision, recall, F1 y matriz de confusión** (no solo accuracy).

### Problema 2 — Análisis no supervisado (K-Means)
- K-Means con `k=2` sobre las mismas features (estandarizadas).
- Comparación con las etiquetas reales: **purity ≈ 0.71**, **Adjusted Rand Index ≈ 0.17**.
- **Conclusión:** los clusters no reproducen las clases de los expertos; un buen accuracy supervisado no implica grupos naturales bien separados.

Incluye un cuestionario teórico razonado (balanceo, activaciones, learning rate, softmax).

`reference/guia_tp4.ipynb` — guía de la cátedra usada como material de apoyo (no es de autoría propia).

**Habilidades:** Keras/TensorFlow, MLP, balanceo de clases, `StandardScaler`, métricas de clasificación, K-Means, ARI/purity.
