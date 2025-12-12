import pandas as pd
import numpy as np

## Creacion de una serie

### Serie simple con valores numericos
serie = pd.Series([10, 20, 30, 40, 50])
print("Serie simple:\n", serie)
print("Valores de la Serie:", serie.values)
print("Índices de la Serie:", serie.index)
print()

### Serie con índices personalizados
serie_indexada = pd.Series([100, 200, 300], index=['a', 'b', 'c'])
print("Serie con índices personalizados:\n"
      , serie_indexada)
print("Valor asociado al índice 'b':", serie_indexada['b'])
print()

## Creacion de un DataFrame
### DataFrame simple a partir de un diccionario
data = {
    'Nombre': ['Ana', 'Luis', 'Carlos'],
    'Edad': [25, 30, 22],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali']
}

df = pd.DataFrame(data)
print("DataFrame:\n", df)
print()

### Acceder a una columna (devuelve una Serie)
print("Columna 'Edad':\n", df['Edad'])
print()

### Acceder a una fila por indice
print("Fila con índice 1:\n", df.loc[1])
print()

### Filtado de datos
print("Personas mayores de 23 años:\n", df[df['Edad'] > 23])
print()

### Agregar una nueva columna
df['Año de nacimiento'] = 2025 - df['Edad']
print("DataFrame con nueva columna:\n", df)

## Creacion de una serie desde cero

### Serie a partir de una lista
serie_lista = pd.Series([25, 30, 35, 40])
print("Serie desde lista:\n", serie_lista)
print()

### Serie con índices personalizados
serie_indexada = pd.Series([100, 200, 300], index=['a', 'b', 'c'])
print("Serie con índices personalizados:\n", serie_indexada)
print("Valor asociado al índice 'b':", serie_indexada['b'])
print()

### Serie a partir de un diccionario
serie_dic = pd.Series({'Ana': 22, 'Luis': 28, 'Carlos': 25})
print("Serie desde diccionario:\n", serie_dic)
print()

## Creacion de un DataFrame desde cero

### DataFrame a partir de un diccionario de listas
data = {
    'Nombre': ['Ana', 'Luis', 'Carlos'],
    'Edad': [22, 28, 25],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali']
}
df = pd.DataFrame(data)
print("DataFrame desde diccionario:\n", df)
print()

## DataFrame a partir de listas de listas y columnas personalizadas
data_listas = [[1, 'Producto A', 100],
               [2, 'Producto B', 150],
               [3, 'Producto C', 200]]
df2 = pd.DataFrame(data_listas, columns=['ID', 'Producto', 'Precio'])
print("DataFrame desde listas con columnas personalizadas:\n", df2)
print()

## DataFrame a partir de arrays de NumPy
array_np = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
df3 = pd.DataFrame(array_np, columns=['Col1', 'Col2', 'Col3'])
print("DataFrame desde array de NumPy:\n", df3)

## Cargar archivo CSV

"""Supongamos que tenemos un archivo 'datos.csv' en la misma carpeta
Ejemplo de contenido de 'datos.csv':
Nombre,Edad,Ciudad
Ana,25,Bogotá
Luis,30,Medellín
Carlos,22,Cali"""

### Cargar el CSV en un DataFrame
df = pd.read_csv('datos.csv')

### Mostrar las primeras 5 filas
print("Primeras filas del DataFrame:\n", df.head())
print()

### Mostrar las últimas 5 filas
print("Últimas filas del DataFrame:\n", df.tail())
print()

### Información general del DataFrame
print("Información del DataFrame:\n")
df.info()
print()

### Descripción estadística de las columnas numéricas
print("Descripción estadística:\n", df.describe())
print()

### Seleccionar columnas específicas
print("Columna 'Nombre':\n", df['Nombre'])
print()

### Manejar valores faltantes (si existieran)
df_filled = df.fillna('Desconocido')
print("DataFrame con valores faltantes rellenados:\n", df_filled)

## Cargar un archivo Excel
"""Supongamos que tenemos un archivo 'datos.xlsx' en la misma carpeta
con una hoja llamada 'Hoja1' que contiene:
Nombre | Edad | Ciudad
Ana    | 25   | Bogotá
Luis   | 30   | Medellín
Carlos | 22   | Cali
"""

### Cargar la hoja 'Hoja1' del archivo Excel en un DataFrame
df = pd.read_excel('datos.xlsx', sheet_name='Hoja1')

### Mostrar las primeras 5 filas
print("Primeras filas del DataFrame:\n", df.head())
print()

### Mostrar las últimas 5 filas
print("Últimas filas del DataFrame:\n", df.tail())
print()

### Información general del DataFrame
print("Información del DataFrame:\n")
df.info()
print()

### Descripción estadística de las columnas numéricas
print("Descripción estadística:\n", df.describe())
print()

### Seleccionar columnas específicas
print("Columna 'Nombre':\n", df['Nombre'])
print()

### Manejar valores faltantes (si existieran)
df_filled = df.fillna('Desconocido')
print("DataFrame con valores faltantes rellenados:\n", df_filled)

## Crear un DataFrame de ejemplo

data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan', 'Sofía', 'Pedro'],
    'Edad': [25, 30, 22, 28, 35, 27, 31],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena', 'Pereira', 'Bucaramanga']
}

df = pd.DataFrame(data)

## Exploracion inicial

### Mostrar las primeras 5 filas
print("Primeras filas del DataFrame:\n", df.head())
print()

### Mostrar las últimas 5 filas
print("Últimas filas del DataFrame:\n", df.tail())
print()

### Mostrar la dimensión del DataFrame (filas, columnas)
print("Dimensión del DataFrame:", df.shape)
print()

### Mostrar las primeras 3 filas (opcional)
print("Primeras 3 filas del DataFrame:\n", df.head(3))
print()

### Mostrar las últimas 2 filas (opcional)
print("Últimas 2 filas del DataFrame:\n", df.tail(2))

## Exploracion de tipos de datos con .info()

### Crear un DataFrame de ejemplo
data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Edad': [25, 30, 22, 28, 35],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena'],
    'Salario': [2500.50, 3000.00, 2200.75, 2800.60, 3500.00]
}

df = pd.DataFrame(data)

### Exploración de tipos de datos con .info()

### Mostrar información general del DataFrame
print("Información del DataFrame:\n")
df.info()

### Ejemplo adicional: inspeccionar algunas filas
print("\nPrimeras filas del DataFrame:\n", df.head())

## Resumen estadistico con .describe()

### Crear un DataFrame de ejemplo
data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Edad': [25, 30, 22, 28, 35],
    'Salario': [2500.50, 3000.00, 2200.75, 2800.60, 3500.00],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena']
}

df = pd.DataFrame(data)

### Resumen estadístico de columnas numéricas
print("Resumen estadístico de columnas numéricas:\n", df.describe())
print()

### Resumen estadístico incluyendo columnas de tipo objeto
print("Resumen estadístico completo (incluir objetos):\n", df.describe(include='all'))
print()

### Resumen de una columna específica
print("Resumen estadístico de la columna 'Edad':\n", df['Edad'].describe())

## Seleccion de una sola columna

### Crear un DataFrame de ejemplo
data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Edad': [25, 30, 22, 28, 35],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena']
}

df = pd.DataFrame(data)

### Seleccionar la columna 'Nombre'
columna_nombre = df['Nombre']
print("Columna 'Nombre':\n", columna_nombre)
print()

### Seleccionar la columna 'Edad'
columna_edad = df['Edad']
print("Columna 'Edad':\n", columna_edad)
print()

### Ejemplo de operación sobre una columna: calcular la edad promedio
edad_promedio = df['Edad'].mean()
print("Edad promedio:", edad_promedio)

## Seleccion de multiples columnas

data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Edad': [25, 30, 22, 28, 35],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena'],
    'Salario': [2500.50, 3000.00, 2200.75, 2800.60, 3500.00]
}

df = pd.DataFrame(data)

### Seleccionar las columnas 'Nombre' y 'Edad'
sub_df = df[['Nombre', 'Edad']]
print("Sub-DataFrame con columnas 'Nombre' y 'Edad':\n", sub_df)
print()

### Seleccionar las columnas 'Ciudad' y 'Salario'
sub_df2 = df[['Ciudad', 'Salario']]
print("Sub-DataFrame con columnas 'Ciudad' y 'Salario':\n", sub_df2)
print()

### Ejemplo de operación sobre las columnas seleccionadas: calcular edad promedio
edad_promedio = df[['Edad']].mean()
print("Edad promedio (usando selección de columna múltiple):\n", edad_promedio)

## Seleccion de filas por indice con .loc (basado en etiquetas)

data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Edad': [25, 30, 22, 28, 35],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena']
}

### Asignar etiquetas personalizadas a las filas
df = pd.DataFrame(data, index=['a', 'b', 'c', 'd', 'e'])

### Seleccionar una fila por su etiqueta
fila_b = df.loc['b']
print("Fila con etiqueta 'b':\n", fila_b)
print()

### Seleccionar varias filas por sus etiquetas
filas_bd = df.loc[['b', 'd']]
print("Filas con etiquetas 'b' y 'd':\n", filas_bd)
print()

### Seleccionar un rango de filas por etiquetas
rango_bd = df.loc['b':'d']
print("Rango de filas de 'b' a 'd':\n", rango_bd)
print()

### Seleccionar filas y columnas específicas
fila_b_nombre = df.loc['b', 'Nombre']
print("Valor específico (fila 'b', columna 'Nombre'):", fila_b_nombre)
print()

### Selección con condición lógica
mayores_30 = df.loc[df['Edad'] > 30]
print("Filas con Edad mayor a 30:\n", mayores_30)

## Seleccion de filas con .iloc (basado en posiciones numericas)

data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Edad': [25, 30, 22, 28, 35],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena']
}

df = pd.DataFrame(data)

### seleccionar la primera fila (posicion 0)
fila_0 = df.iloc[0]
print("Fila en la posición 0:\n", fila_0)
print()

### Seleccionar varias filas usando un rango de posiciones
filas_1_3 = df.iloc[1:4]  # filas en posiciones 1, 2 y 3
print("Filas en posiciones 1 a 3:\n", filas_1_3)
print()

### Seleccionar filas específicas por posición
filas_0_2 = df.iloc[[0, 2]]
print("Filas en posiciones 0 y 2:\n", filas_0_2)
print()

### Seleccionar filas y columnas específicas
fila_0_nombre = df.iloc[0, 0]  # fila 0, columna 0
print("Valor específico (fila 0, columna 0):", fila_0_nombre)
print()

### Selección con operaciones más avanzadas: últimas dos filas
ultimas_2 = df.iloc[-2:]
print("Últimas dos filas del DataFrame:\n", ultimas_2)

## Filtrado de datos con una sola condicion

data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Edad': [25, 30, 22, 28, 35],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Bogotá', 'Cartagena'],
    'Salario': [2500.50, 3000.00, 2200.75, 2800.60, 3500.00]
}

df = pd.DataFrame(data)

### Filtrar filas donde la Edad sea mayor a 28
mayores_28 = df[df['Edad'] > 28]
print("Filas con Edad mayor a 28:\n", mayores_28)
print()

### Filtrar filas donde la Ciudad sea 'Bogotá'
ciudad_bogota = df[df['Ciudad'] == 'Bogotá']
print("Filas donde la Ciudad es Bogotá:\n", ciudad_bogota)
print()

### Filtrar filas donde el Salario sea mayor o igual a 3000
salario_alto = df[df['Salario'] >= 3000]
print("Filas con Salario mayor o igual a 3000:\n", salario_alto)
print()

## Filtrado de datos con multiples condiciones
data = {
    'nombre': ['Ana', 'Carlos', 'María', 'Pedro', 'Laura', 'Juan', 'Sofía', 'Diego'],
    'edad': [25, 32, 28, 45, 29, 38, 22, 51],
    'ciudad': ['Madrid', 'Barcelona', 'Madrid', 'Valencia', 'Barcelona', 'Madrid', 'Sevilla', 'Valencia'],
    'salario': [35000, 42000, 38000, 55000, 32000, 48000, 29000, 60000],
    'departamento': ['Ventas', 'TI', 'Ventas', 'RH', 'TI', 'Ventas', 'Marketing', 'RH']
}

df = pd.DataFrame(data)
print("DataFrame original:")
print(df)
print("\n" + "="*60)

### FILTRADO CON CONDICIONES AND (&)

print("\n1. FILTRADO CON CONDICIÓN AND (&)")
print("-" * 40)

### Condición 1: Personas de Madrid Y mayores de 25 años
condicion_madrid = df['ciudad'] == 'Madrid'
condicion_edad = df['edad'] > 25

filtro_and = df[condicion_madrid & condicion_edad]
print("Personas de Madrid Y mayores de 25 años:")
print(filtro_and)

### Condición 2: Salario mayor a 40000 Y departamento de Ventas
condicion_salario = df['salario'] > 40000
condicion_depto = df['departamento'] == 'Ventas'

filtro_and2 = df[condicion_salario & condicion_depto]
print("\nPersonas con salario > 40000 Y en departamento Ventas:")
print(filtro_and2)

### FILTRADO CON CONDICIONES OR (|)

print("\n\n2. FILTRADO CON CONDICIÓN OR (|)")
print("-" * 40)

### Condición 1: Personas de Barcelona O Valencia
condicion_barcelona = df['ciudad'] == 'Barcelona'
condicion_valencia = df['ciudad'] == 'Valencia'

filtro_or = df[condicion_barcelona | condicion_valencia]
print("Personas de Barcelona O Valencia:")
print(filtro_or)

### Condición 2: Edad menor a 30 O salario mayor a 50000
condicion_edad_joven = df['edad'] < 30
condicion_salario_alto = df['salario'] > 50000

filtro_or2 = df[condicion_edad_joven | condicion_salario_alto]
print("\nPersonas con edad < 30 O salario > 50000:")
print(filtro_or2)

### COMBINACIÓN DE CONDICIONES AND & OR

print("\n\n3. COMBINACIÓN DE CONDICIONES AND & OR")
print("-" * 40)

### Condición: (Departamento TI OR Ventas) AND salario > 35000

condicion_depto_ti = df['departamento'] == 'TI'
condicion_depto_ventas = df['departamento'] == 'Ventas'
condicion_salario_medio = df['salario'] > 35000

### Es importante usar paréntesis para agrupar condiciones

filtro_combinado = df[(condicion_depto_ti | condicion_depto_ventas) & condicion_salario_medio]
print("Personas en TI O Ventas Y con salario > 35000:")
print(filtro_combinado)

### Condición compleja: (Edad entre 25-40 AND Madrid) OR (Salario > 45000)

condicion_edad_rango = (df['edad'] >= 25) & (df['edad'] <= 40)
condicion_madrid_2 = df['ciudad'] == 'Madrid'
condicion_salario_alto_2 = df['salario'] > 45000

filtro_complejo = df[(condicion_edad_rango & condicion_madrid_2) | condicion_salario_alto_2]
print("\nPersonas (edad 25-40 Y Madrid) O salario > 45000:")
print(filtro_complejo)

### FILTRADO CON MÚLTIPLES CONDICIONES EN UNA MISMA COLUMNA

print("\n\n4. FILTRADO CON MÚLTIPLES VALORES EN UNA COLUMNA")
print("-" * 40)

### Usando isin() para múltiples valores

ciudades_filtro = ['Madrid', 'Barcelona']
filtro_isin = df[df['ciudad'].isin(ciudades_filtro)]
print("Personas en Madrid O Barcelona (usando isin()):")
print(filtro_isin)

### Condición negativa con ~ (NOT)
filtro_not = df[~df['ciudad'].isin(['Sevilla', 'Valencia'])]
print("\nPersonas NO en Sevilla O Valencia:")
print(filtro_not)

### EJEMPLOS PRÁCTICOS DEL MUNDO REAL

print("\n\n5. EJEMPLOS PRÁCTICOS DEL MUNDO REAL")
print("-" * 40)

### Ejemplo 1: Búsqueda de candidatos para un puesto
print("Candidatos para puesto senior:")
candidatos_senior = df[(df['edad'] > 30) & (df['salario'] > 40000) & (df['departamento'].isin(['TI', 'Ventas']))]
print(candidatos_senior)

### Ejemplo 2: Filtrado para aumento salarial
print("\nEmpleados para aumento salarial (edad < 35 Y salario < 40000):")
aumento_salarial = df[(df['edad'] < 35) & (df['salario'] < 40000)]
print(aumento_salarial)

### CONSEJOS Y BUENAS PRÁCTICAS

print("\n\n6. CONSEJOS Y BUENAS PRÁCTICAS")
print("-" * 40)
print("• Usar paréntesis para agrupar condiciones complejas")
print("• & representa AND, | representa OR")
print("• ~ representa NOT (negación)")
print("• isin() es útil para múltiples valores en una columna")
print("• Guardar condiciones en variables para mejor legibilidad")
print("• Usar query() para sintaxis más limpia con strings")

### Ejemplo con query()
print("\nEjemplo con query():")
filtro_query = df.query("(edad > 25 & ciudad == 'Madrid') | salario > 50000")
print(filtro_query)

### RESUMEN ESTADÍSTICO DE LOS FILTROS APLICADOS

print("\n\n7. RESUMEN ESTADÍSTICO DE LOS FILTROS")
print("-" * 40)
print(f"Total registros originales: {len(df)}")
print(f"Registros filtro AND (Madrid & >25 años): {len(filtro_and)}")
print(f"Registros filtro OR (Barcelona | Valencia): {len(filtro_or)}")
print(f"Registros filtro combinado: {len(filtro_combinado)}")

## Creando nuevas columnas a partir de las existentes

data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Apellido': ['Pérez', 'Gómez', 'Rodríguez', 'López', 'Martínez'],
    'Edad': [25, 30, 22, 28, 35],
    'SalarioMensual': [2500.50, 3000.00, 2200.75, 2800.60, 3500.00]
}

df = pd.DataFrame(data)

### Crear columna SalarioAnual multiplicando SalarioMensual por 12
df['SalarioAnual'] = df['SalarioMensual'] * 12
print("DataFrame con SalarioAnual:\n", df)
print()

### Crear columna NombreCompleto concatenando Nombre y Apellido
df['NombreCompleto'] = df['Nombre'] + ' ' + df['Apellido']
print("DataFrame con NombreCompleto:\n", df)
print()

### Crear columna CategoriaEdad según la edad
df['CategoriaEdad'] = df['Edad'].apply(lambda x: 'Joven' if x < 30 else 'Adulto')
print("DataFrame con CategoriaEdad:\n", df)

## Eliminando columnas con .drop()

data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'María', 'Juan'],
    'Apellido': ['Pérez', 'Gómez', 'Rodríguez', 'López', 'Martínez'],
    'Edad': [25, 30, 22, 28, 35],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali', 'Bogotá', 'Cartagena'],
    'Salario': [2500.50, 3000.00, 2200.75, 2800.60, 3500.00]
}

df = pd.DataFrame(data)

### Eliminar una columna (por ejemplo 'Apellido') sin modificar el DataFrame original

df_sin_apellido = df.drop('Apellido', axis=1)
print("DataFrame sin la columna 'Apellido':\n", df_sin_apellido)
print()

### Eliminar múltiples columnas (por ejemplo 'Edad' y 'Ciudad')
df_sin_varias = df.drop(['Edad', 'Ciudad'], axis=1)
print("DataFrame sin las columnas 'Edad' y 'Ciudad':\n", df_sin_varias)
print()

### Eliminar columnas permanentemente usando inplace=True
df.drop('Salario', axis=1, inplace=True)
print("DataFrame después de eliminar 'Salario' permanentemente:\n", df)