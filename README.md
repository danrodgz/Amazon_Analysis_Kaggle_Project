# E-commerce Analysis Project 📊

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![License](https://img.shields.io/badge/License-MIT-green)

## 📝 Descripción

Este proyecto consiste en un análisis exploratorio de datos (EDA) de un conjunto de datos de ventas de Amazon. El objetivo es identificar tendencias de ventas, productos más vendidos y el rendimiento por categorías para apoyar la toma de decisiones basada en datos.

## 🛠️ Tecnologías Usadas

* **Python**: Lenguaje principal de programación.
* **Pandas**: Para la manipulación y limpieza de datos.
* **Matplotlib**: Para la generación de gráficos y visualizaciones.

## 📂 Estructura de Carpetas

``` text
E-commerce_Analysis_Project/
├── data/
│   └── Amazon_Sale_Report.csv  # Dataset original
├── img/
│   ├── ingresos_mensuales.png  # Gráfico de ingresos por mes
│   ├── top_productos.png       # Gráfico de top 10 productos
│   └── ingresos_categoria.png  # Gráfico de ingresos por categoría
├── src/
│   └── amazon_analysis.py      # Script principal de análisis
├── insights.txt                # Resumen de insights generados
└── README.md                   # Documentación del proyecto
```

## 🚀 Instrucciones de Uso

1. **Clonar el repositorio** (si aplica) o descargar los archivos.
2. **Instalar dependencias**:
    Asegúrate de tener Python instalado y ejecuta:

    ```bash
    pip install pandas matplotlib
    ```

3. **Ejecutar el análisis**:
    Desde la raíz del proyecto, corre el siguiente comando:

    ```bash
    python src/amazon_analysis.py
    ```

    Esto generará los gráficos en la carpeta `img/` y mostrará los resultados en consola.

## 📊 Insights y Visualizaciones

### 1. Ingresos Mensuales

Se observa un pico de ingresos en **Abril 2022** con aproximadamente **28.8M**, seguido de un descenso gradual en los meses siguientes.

![Ingresos Mensuales](img/ingresos_mensuales.png)

### 2. Top 10 Productos

El producto con SKU **J0230-SKD-M** lidera las ventas, superando los **500k** en ingresos.

![Top Productos](img/top_productos.png)

### 3. Ingresos por Categoría

Las categorías **Set** y **kurta** dominan significativamente el mercado, representando la mayor parte de los ingresos totales.

![Ingresos por Categoría](img/ingresos_categoria.png)

### 4. Análisis B2B vs B2C

Aunque el comercio B2B está presente, la inmensa mayoría de los ingresos (**~99%**) provienen de ventas directas al consumidor (B2C).

![Distribución B2B](img/distribucion_b2b.png)

## 📈 Métricas Clave

* **Mes con mayores ingresos**: Abril 2022 (~28.8M)
* **Categoría líder**: Set (~39.2M)
* **Producto estrella**: SKU J0230-SKD-M
* **Ticket Promedio**: 652.88

## 📄 Datos del Proyecto

El dataset utilizado es `Amazon Sale Report.csv`, obtenido de **Kaggle**. Contiene información detallada sobre transacciones de ventas, incluyendo fecha, SKU, categoría, cantidad y monto de venta.

🔗 **Fuente de los datos**: [Unlock Profits with E-commerce Sales Data](https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data/data)
