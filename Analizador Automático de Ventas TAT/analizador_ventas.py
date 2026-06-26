import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.widgets import Button

# 1. Cargar y procesar datos
archivo = 'ventas_tat.xlsx'
xls = pd.ExcelFile(archivo)
df = pd.concat([pd.read_excel(archivo, sheet_name=s) for s in xls.sheet_names], ignore_index=True)
df['Total_Venta'] = df['Cantidad'] * df['Precio_Unitario']

# Cálculos
top_clientes = df.groupby('Cliente')['Total_Venta'].sum().nlargest(5)
top_productos = df.groupby('Producto')['Cantidad'].sum().nlargest(5)

# 2. Función de Gráfica de Clientes
def graficar_clientes(event=None):
    ax.clear()
    top_clientes.plot(kind='bar', ax=ax, color='#2c3e50')
    ax.set_title('Top 5 Clientes por Facturación')
    ax.set_ylabel('Venta Total (COP $)') # Unidad añadida
    ax.set_xlabel('Nombre del Cliente')
    plt.draw()

# 3. Función de Gráfica de Productos
def graficar_productos(event=None):
    ax.clear()
    top_productos.plot(kind='bar', ax=ax, color='#27ae60')
    ax.set_title('Top 5 Productos más Vendidos')
    ax.set_ylabel('Cantidad (Unidades)') # Unidad añadida
    ax.set_xlabel('Producto')
    plt.draw()

# Configuración inicial
fig, ax = plt.subplots(figsize=(10, 6))
plt.subplots_adjust(bottom=0.2)
graficar_clientes()

# Botones
ax_btn_c = plt.axes([0.4, 0.05, 0.2, 0.075])
ax_btn_p = plt.axes([0.65, 0.05, 0.2, 0.075])
btn_c = Button(ax_btn_c, 'Clientes ($)')
btn_p = Button(ax_btn_p, 'Productos (Un)')
btn_c.on_clicked(graficar_clientes)
btn_p.on_clicked(graficar_productos)

plt.show()