# 03 · Clasificación supervisada

> **EN:** Three classification case studies — decision trees on tabular medical and game data, and a linear SVM — with a strong focus on choosing the right metric (precision, recall, F1) instead of relying on accuracy alone.

## Proyectos

### `decision-tree-diabetes/` — Predicción de diabetes (árbol ID3)
Clasificación binaria de pacientes a partir de variables clínicas. Se implementa/entrena un **árbol de decisión** y se evalúa con una matriz de confusión y métricas.

| Métrica | Valor |
|---------|-------|
| Accuracy | 0.7468 |
| Precision (VPP) | 0.5974 |
| Recall / Sensibilidad | **0.8519** |
| F1-score | 0.7023 |

**Enfoque:** en un contexto de salud el **recall** es la métrica clave (detectar los casos positivos reales), por lo que se prioriza sobre el accuracy. Notebook: `diabetes_decision_tree.ipynb` · Datos: `diabetes.csv`.

### `decision-tree-tictactoe/` — Ta-Te-Ti (Tic-Tac-Toe)
Clasificación binaria del resultado de partidas a partir de las 9 posiciones del tablero (¿gana "X"?).

| Métrica | Valor |
|---------|-------|
| Accuracy | **92.71 %** |
| Precision | 0.9512 |
| Recall | 0.9360 |
| F1-score | 0.9435 |

Solo 14 errores de 192 casos de testeo. Notebook: `tictactoe_classification.ipynb` · Datos: `ta-te-ti.csv`.

### `svm-iris/` — Iris con SVM lineal
Problema binario *Setosa vs. resto* usando **SVM lineal** con dos pares de variables (sépalos y pétalos). Se visualizan la frontera de decisión, el margen y los vectores de soporte.

| Configuración | Accuracy | F1 |
|---------------|----------|----|
| Sépalos | 0.978 | 0.966 |
| Pétalos | **1.000** | **1.000** |

**Conclusión:** las variables de pétalo dan separabilidad lineal perfecta para la clase Setosa. Notebook: `iris_svm.ipynb`.

**Habilidades:** árboles de decisión, SVM, train/test split, matrices de confusión, precision/recall/F1, visualización de márgenes.
