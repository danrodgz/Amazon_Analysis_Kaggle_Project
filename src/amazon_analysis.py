import pandas as pd 
import matplotlib.pyplot as plt

# Carga Datos
df = pd.read_csv('data/Amazon_Sale_Report.csv')

# Mostrar primeras filas para confirmar la carga del dataframe
print(df.head())

# .info() para ver los Tipo de Dato de cada columna
df.info()

# Eliminamos posibles espacios en el nombre de las columnas
df.columns = df.columns.str.strip()

# Cambiamos a 'Currency' en vez de 'currency'
df.rename(columns = {'currency': 'Currency'}, inplace = True)

# Lista de columnas deseadas
columnas_deseadas = ['Order ID', 'Date', 'Category', 'Qty', 'Amount', 'Currency', 'B2B',
                    'Status', 'Fulfilment', 'SKU']

# Filtrar el DataFrame
df = df[columnas_deseadas]

# Verificar que el filtro se haya aplicado correctamente
df.info()

# Cambiar la columna 'Date' de objeto a fecha
df['Date'] = pd.to_datetime(df['Date'], format = '%m-%d-%y')

# Checamos en que columnas existen valores nulos
print(df.isnull().sum())

# Rellenamos vacíos en Amount
df['Amount'] = df['Amount'].fillna(0)

# Verificamos que ya no tengamos valores nules en 'Amount'
print(df.isnull().sum())

########################### Ingresos por mes ###########################
df['Month'] = df['Date'].dt.to_period('M')

# Agrupar y sumar
monthly_income = df.groupby('Month')['Amount'].sum()

# Mostramos resultados
print('\n--- Ingresos por Mes ---')
print(monthly_income)

########################### Top Productos ###########################
top_products = df.groupby('SKU')['Amount'].sum()

# Agrupar de mayor a menor
top_products = top_products.sort_values(ascending = False)

# Mostramos el Top 10
print('\n--- Top 10 Productos ---')
print(top_products.head(10))

########################### Ingresos por Categoría ###########################
income_category = df.groupby('Category')['Amount'].sum()

# Agrupamos de mayor a menor
income_category = income_category.sort_values(ascending = False)

# Mostramos el Top 10 de ingresos por categoría
print('\n--- Top 10 Ingresos por Categoría ---')
print(income_category.head(10))

########################### Ticket Promedio ###########################
# Agrupamos por Order ID para obtener el total de cada orden
order_totals = df.groupby('Order ID')['Amount'].sum()

# Calculamos el promedio
average_ticket = order_totals.mean()

print('\n--- Ticket Promedio ---')
print(f"El Ticket Promedio es: {average_ticket:.2f}")

########################### Análisis B2B ###########################
# Conteo de ventas B2B vs B2C
b2b_counts = df['B2B'].value_counts()

# Ingresos B2B vs B2C
b2b_income = df.groupby('B2B')['Amount'].sum()

print('\n--- Distribución B2B (Cantidad) ---')
print(b2b_counts)
print('\n--- Distribución B2B (Ingresos) ---')
print(b2b_income)

# Gráfico Distribución B2B (Pie Chart de Ingresos)
plt.figure(figsize=(8, 8))
b2b_income.plot(kind='pie', autopct='%1.1f%%', startangle=140, colors=['skyblue', 'gold'])
plt.title('Distribución de Ingresos: B2B vs B2C')
plt.ylabel('')
plt.savefig('img/distribucion_b2b.png')
# plt.show()

# Gráfico de Ingresos por Mes
plt.figure(figsize = (10, 6))
monthly_income.plot(kind = 'bar', color = 'skyblue')
plt.title('Ingresos Mensuales')
plt.xlabel('Mes')
plt.ylabel('Ingresos')
plt.xticks(rotation = 45)

# Guardar gráfico antes de mostrar
plt.savefig('img/ingresos_mensuales.png')
# plt.show()

# Gráfico top 10 productos
plt.figure(figsize = (10, 6))
top_products.head(10).plot(kind = 'bar', color = 'salmon')
plt.title('Top 10 Productos')
plt.xlabel('SKU')
plt.ylabel('Ingresos')
plt.savefig('img/top_productos.png')
# plt.show()

# Gráfico top 5 ingresos por categoría
plt.figure(figsize = (10, 8))
income_category.head(5).plot(kind = 'pie', autopct = '%1.1f%%', startangle = 140)
plt.title('Top 5 Ingresos por Categoría')
plt.ylabel('') # Quitamos la etiqueta 'Amount' para que sea más estético
plt.savefig('img/ingresos_categoria.png')
# plt.show()

# Guardar insights en un archivo de texto
with open('insights.txt', 'w', encoding='utf-8') as f:
    f.write('--- Ingresos por Mes ---\n')
    f.write(monthly_income.to_string())
    f.write('\n\n--- Top 10 Productos ---\n')
    f.write(top_products.head(10).to_string())
    f.write('\n\n--- Top 10 Ingresos por Categoría ---\n')
    f.write(income_category.head(10).to_string())
    f.write(f'\n\n--- Ticket Promedio ---\n{average_ticket:.2f}')
    f.write('\n\n--- Distribución B2B (Ingresos) ---\n')
    f.write(b2b_income.to_string())
