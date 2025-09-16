import pandas as pd
import numpy as np

productos = {
    'Id_p': [101, 102, 103, 104,105],
    'Nombre': ['Laptop', 'Mouse', 'Teclado', 'Monitor','Webcam'],
    'categoria': ['Computadores', 'Accesorios', 'Accesorios', 'Computadores','Accesorios'],
    'PrecioUSD': [1200, 25, 75, 300,50],
    'En_Stock': [15, 50, 30, 10,25],
}
#creacion del dataframe
Df_productos = pd.DataFrame(productos)
print('Creación del DataFrame')
print(Df_productos)

#Filtrar datos
print('Primeras 3 filas del DataFrame:')
print(Df_productos.head(3))

#Informacion general del DataFrame
print('Información general del DataFrame:')
print(Df_productos.info())

#Calcular y mostar las estadisticas descriptivas numericas
print('Estadísticas descriptivas numéricas:')
print(Df_productos.describe())

#Punto 2=====

#Filtrar y mostrar solo productos que tienen precio mayor a 100
productos_caros = Df_productos[Df_productos['PrecioUSD'] > 100]
print('Productos con precio mayor a 100 USD:')
print(productos_caros)


#Selecciona y muestra el "Nombre del Producto" y la "Categoría" de todos los productos que no están
#en la categoría 'Accesorios'
productos_no_accesorios = Df_productos[Df_productos['categoria'] != 'Accesorios'][['Nombre', 'categoria']]
print('Productos que no están en la categoría "Accesorios":')
print(productos_no_accesorios)

#Encuentra y muestra todos los productos que tienen un precio 
# entre $50 y $150 (inclusive).
productos_aproximados =Df_productos['PrecioUSD'].between(50, 150)
print('Productos con precio entre $50 y $150:')
print(Df_productos[productos_aproximados])

##Punto 3====

#Calcula el precio promedio de los productos por cada "Categoría".
precio_promedio_categoria = Df_productos.groupby('categoria')['PrecioUSD'].mean()
print('Precio promedio por categoría:')
print(precio_promedio_categoria)

#Determina el número total de productos disponibles ("En Stock") por cada "Categoría"
stock_por_categoria = Df_productos.groupby('categoria')['En_Stock'].sum()
print('Número total de productos en stock por categoría:')
print(stock_por_categoria)

#Encuentra el precio máximo y mínimo de los productos en la categoría 'Computadoras'
computadores_precios = Df_productos[Df_productos['categoria'] == 'Computadores']['PrecioUSD']
precio_maximo = computadores_precios.max()  
precio_minimo = computadores_precios.min()
print('Precio máximo de productos en la categoría "Computadores":', precio_maximo)
print('Precio mínimo de productos en la categoría "Computadores":', precio_minimo)

#Punto 4
#Crea un segundo DataFrame con los datos de ventas.
Datos_Ventas = {
    'Id_producto': [101, 102, 103, 104,105],
    'Ventas_Totales': [50, 75, 120, 40,10],
}
#Combina ambos DataFrames en uno solo, usando la columna "ID del Producto" como clave de fusión.
#Asegúrate de que el resultado contenga todas las columnas de ambos DataFrames.
Df_ventas = pd.DataFrame(Datos_Ventas)
Df_combinado = pd.merge(Df_productos, Df_ventas, left_on='Id_p', right_on='Id_producto', how='inner')
print('DataFrame combinado:')
print(Df_combinado)
#Filtra y muestra los productos cuya "Ventas Totales" superan a la cantidad "En Stock".
productos_faltantes = Df_combinado[Df_combinado['Ventas_Totales'] > Df_combinado['En_Stock']]
print('Productos con ventas totales que superan el stock disponible:')
print(productos_faltantes)

import pandas as pd
#Punto 5=====
# Tienes un DataFrame de clientes con algunos datos faltantes:
#Crea este DataFrame.


Datos_faltantes = {
    'id_cliente': ['C001', 'C002', 'C003', 'C004', 'C005'],
    'Nombre': ['Ana', 'Luis', 'Sofia', 'Pedro', 'Marta'],
    'Ciudad': ['Bogota', 'Medellin', 'Bogota', np.nan, 'Medellin'],
    'Edad': [34, np.nan, 28, 45, 31],
    'Grupo_edad': ['Adulto', np.nan, 'Joven', 'Adulto', 'Adulto']
}
Df_clientes = pd.DataFrame(Datos_faltantes)
print('DataFrame de clientes con datos faltantes:')
print(Df_clientes)
#b. Reemplaza los valores NaN en la columna 'Ciudad' por la cadena 'Desconocida'.
Df_clientes['Ciudad'].fillna('Desconocida', inplace=True)
print('DataFrame de clientes después de reemplazar valores NaN en Ciudad:')
print(Df_clientes)
#c. Reemplaza los valores NaN en la columna 'Edad' por la edad promedio de los clientes.
edad_promedio = Df_clientes['Edad'].mean()
Df_clientes['Edad'].fillna(edad_promedio, inplace=True)
print('DataFrame de clientes después de reemplazar valores NaN en Edad:')
print(Df_clientes)
#d. Crea una nueva columna llamada Grupo de Edad que categorice a los clientes: 'Joven' (si la edad es
#menor de 30) y 'Adulto' (si la edad es 30 o más).
Grupo_edad = []
for edad in Df_clientes['Edad']:    
    if edad < 30:
        Grupo_edad.append('Joven')
    else:
        Grupo_edad.append('Adulto')
Df_clientes['Grupo_edad'] = Grupo_edad
print('DataFrame de clientes después de agregar la columna Grupo_edad:')        
print(Df_clientes)

