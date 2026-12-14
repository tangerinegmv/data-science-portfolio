# 04 · Clustering (aprendizaje no supervisado)

> **EN:** Customer segmentation with K-Means on the Mall Customers dataset, with 2D/3D visualization and a discussion of outliers and feature scaling.

## Contenido

`kmeans-mall-customers.ipynb` — segmentación de clientes de un centro comercial a partir de `Age`, `Annual Income (k$)` y `Spending Score (1-100)`.

Preguntas de negocio abordadas:
- ¿Los clientes con mayor ingreso anual son los que más gastan?
- ¿Los clientes de mayor edad y mayor ingreso son los que menos gastan?
- ¿Existen grupos naturales de clientes con comportamientos diferenciados?

Aspectos técnicos:
- Eliminación de variables no numéricas (K-Means usa distancia euclídea).
- Selección del número de clusters y visualización **2D y 3D**.
- Discusión del impacto de los **outliers** en los centroides y de la **escala** de las variables (por qué estandarizar).

**Conclusión:** los clientes de mayor edad tienden a gastar menos, independientemente de su ingreso; existe un segmento de altos ingresos que gasta mucho y otro que no.

**Habilidades:** K-Means, `scikit-learn`, segmentación, análisis de outliers y escalado, visualización 3D.
