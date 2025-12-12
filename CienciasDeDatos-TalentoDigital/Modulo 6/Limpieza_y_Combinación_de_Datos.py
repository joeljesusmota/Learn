import pandas as pd
import numpy as np

# Eliminar filas/columnas con datos faltantes
print('=' *50)
print("Eliminar filas/columnas con datos faltantes\n")

'''La estrategia de eliminar filas o columnas 
con datos faltantes es una de las formas más sencillas 
de manejar valores ausentes en un conjunto de datos. 
Consiste en identificar aquellas filas (observaciones) 
o columnas (variables) que contienen valores nulos o NaN (Not a Number) y 
descartarlas por completo.'''

data = {
    'A': [1, 2, None, 4],
    'B': [None, 5, 6, 7],
    'C': [8, 9, 10, 11]
}
df = pd.DataFrame(data)

df_sin_filas_faltantes = df.dropna(axis=0)  # axis=0 para filas

df_sin_columnas_faltantes = df.dropna(axis=1)  # axis=1 para columnas

print("DataFrame original:")
print(df)
print("\nDataFrame sin filas faltantes:")
print(df_sin_filas_faltantes)
print("\nDataFrame sin columnas faltantes:")
print(df_sin_columnas_faltantes)

# Estrategia 2: Rellenar datos faltantes con .fillna()
print('=' *50)
print("\nRellenar datos faltantes con .fillna()\n")

'''Esta técnica consiste en imputar (rellenar) los valores faltantes 
en un conjunto de datos utilizando métodos como la media, mediana, 
moda, un valor constante o incluso métodos más avanzados como interpolación. 
A diferencia de eliminar filas o columnas, .fillna() preserva la estructura 
del dataset y evita la pérdida masiva de información. Es especialmente útil 
cuando los datos faltantes son escasos o cuando su eliminación afectaría 
significativamente el análisis. Sin embargo, su principal desventaja es que 
puede introducir ruido o sesgos si el método de reemplazo no es adecuado para 
la naturaleza de los datos.'''

data = {
    'Edad': [25, None, 30, 35, None, 40],
    'Salario': [3000, 3500, None, 4500, 5000, None]
}
df = pd.DataFrame(data)

df['Edad'] = df['Edad'].fillna(df['Edad'].mean())
df['Salario'] = df['Salario'].fillna(df['Salario'].median())

## Rellenar con un valor constante (ej: 0 o "Desconocido"), puedes complementar con el ejemplo anterior
df = df.fillna(0)  # Para todos los NaN en el DataFrame
df = df.fillna("Desconocido")  #Si son datos categóricos

print("DataFrame original:")
print(data)
print("\nDataFrame después de rellenar NaN:")
print(df)

# Identificando filas duplicadas
print('=' *50)
print("\nIdentificando filas duplicadas\n")

data = {
    'ID': [1, 2, 2, 3, 4, 5, 5],
    'Nombre': ['Ana', 'Luis', 'Luis', 'Marta', 'Carlos', 'Ana', 'Ana'],
    'Ventas': [100, 200, 200, 150, 300, 250, 250]
}
df = pd.DataFrame(data)

duplicados = df[df.duplicated(keep=False)]   # keep=False marca todos los duplicados
print("Filas duplicadas:\n", duplicados)

df_sin_duplicados = df.drop_duplicates()
print("\nDataFrame sin duplicados:\n", df_sin_duplicados)

df_sin_duplicados_id = df.drop_duplicates(subset=['ID'])
print("\nDataFrame sin duplicados en 'ID':\n", df_sin_duplicados_id)

# Eliminando filas duplicadas
print('=' *50)
print("\nEliminando filas duplicadas\n")

data = {
    'ID_Cliente': [101, 102, 102, 103, 104, 104, 104],
    'Producto': ['Camisa', 'Pantalón', 'Pantalón', 'Zapatos', 'Gorra', 'Gorra', 'Gorra'],
    'Cantidad': [1, 2, 2, 1, 3, 3, 3]
}
df = pd.DataFrame(data)

print("DataFrame original:")
print(df)

df_sin_duplicados = df.drop_duplicates()
print("\nDataFrame sin duplicados (todas las columnas):")
print(df_sin_duplicados)

df_sin_duplicados_id = df.drop_duplicates(subset=['ID_Cliente'], keep='first')
print("\nDataFrame sin duplicados en 'ID_Cliente':")
print(df_sin_duplicados_id)

df_sin_ningun_duplicado = df.drop_duplicates(keep=False)
print("\nDataFrame sin ningún duplicado (elimina todas las repeticiones):")
print(df_sin_ningun_duplicado)

# Revisando y corrigiendo tipos de datos con .astype()
print('=' *50)
print("\nRevisando y corrigiendo tipos de datos con .astype()\n")

'''
Revisar los tipos de datos de un DataFrame: 
Enseñar cómo usar .dtypes para inspeccionar la naturaleza de cada columna.
Corregir tipos de datos incorrectos: 
Mostrar cómo usar .astype() y funciones de conversión para transformar columnas a tipos apropiados, como enteros, flotantes o fechas.
Preparar el DataFrame para análisis: 
Explicar cómo garantizar que los datos estén en el formato adecuado para operaciones matemáticas, estadísticas y visualizaciones, asegurando integridad y consistencia en el análisis.
'''
datos = {
    'Edad': ['25', '30', '22', '35', '28'],  # Números como cadenas
    'Salario': [50000, 60000, 45000, 70000, 52000],  # Números correctos
    'Fecha_ingreso': ['2020-01-15', '2019-03-20', '2021-07-10', '2018-05-30', '2020-11-05']  # Fechas como cadenas
}
df = pd.DataFrame(datos)


## Revisar tipos de datos
print("Tipos de datos originales:")
print(df.dtypes)

## Corregir tipos de datos
df['Edad'] = df['Edad'].astype(int)  #Convertir a entero
df['Fecha_ingreso'] = pd.to_datetime(df['Fecha_ingreso'])  #Convertir a datetime

## Revisar tipos de datos después de la conversión
print("\nTipos de datos después de la conversión:")
print(df.dtypes)

## Mostrar el DataFrame corregido
print("\nDataFrame corregido:")
print(df)

# Renombrando columnas con .rename()
print('=' *50)
print("\nRenombrando columnas con .rename()\n")

''' Aprender a renombrar columnas individualmente o en conjunto: 
Enseñar cómo usar .rename() con un diccionario que mapea nombres antiguos a nuevos.
Aplicar cambios directamente en el DataFrame: 
Mostrar cómo usar el parámetro inplace=True para modificar el DataFrame original de manera efectiva.
Mejorar la legibilidad y claridad de los datos: 
Explicar cómo renombrar columnas contribuye a un flujo de trabajo más organizado, 
evitando errores y facilitando operaciones posteriores como filtrado, análisis y visualización.'''

## Crear un DataFrame de ejemplo
datos = {
    'Nom': ['Ana', 'Luis', 'Carlos', 'Marta'],
    'Edad': [25, 30, 22, 28],
    'Sal': [50000, 60000, 45000, 52000]
}
df = pd.DataFrame(datos)

## Mostrar DataFrame original
print("DataFrame original:")
print(df)

## Renombrar columnas
df.rename(columns={'Nom': 'Nombre', 'Sal': 'Salario'}, inplace=True)

## Mostrar DataFrame con columnas renombradas
print("\nDataFrame después de renombrar columnas:")
print(df)

# Introducción a la combinación de DataFrames
print('=' *50)
print("\nIntroducción a la combinación de DataFrames\n")

'''Aprender a combinar DataFrames vertical y horizontalmente: 
Enseñar cómo usar pd.concat() para apilar filas o columnas según sea necesario.
Realizar combinaciones basadas en claves: 
Mostrar cómo usar pd.merge() para unir DataFrames de manera similar a los joins 
en bases de datos, garantizando consistencia y relaciones correctas.
Crear datasets integrales para análisis: 
Explicar cómo combinar múltiples DataFrames de forma eficiente, asegurando que 
los datos estén organizados, completos y listos para operaciones posteriores de análisis y visualización.'''

## Crear DataFrames de ejemplo
df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Nombre': ['Ana', 'Luis', 'Carlos']
})
print("\nDataFrame 1: \n", df1)

df2 = pd.DataFrame({
    'ID': [2, 3, 4],
    'Edad': [30, 22, 28]
})
print("\nDataFrame 2: \n", df2)

df3 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Ciudad': ['Bogotá', 'Medellín', 'Cali']
})
print("\nDataFrame 3: \n", df3)
print('\n')

## Combinar DataFrames verticalmente (concat)
df_concat = pd.concat([df1, df3], axis=0)  # Apilar filas
print("DataFrame combinado con concat (vertical):")
print(df_concat)

## Combinar DataFrames horizontalmente (merge) usando una clave
df_merge = pd.merge(df1, df2, on='ID', how='inner')  # Inner join basado en ID
print("\nDataFrame combinado con merge (inner join):")
print(df_merge)

## Combinar múltiples DataFrames usando merge
df_merge_multiple = df_merge.merge(df3, on='ID', how='left')  # Left join para agregar ciudad
print("\nDataFrame combinado de múltiples DataFrames:")
print(df_merge_multiple)

# Combinando con pd.merge() (similar a un JOIN de SQL)
print('=' *50)
print("\nCombinando con pd.merge() (similar a un JOIN de SQL)\n")

'''Aprender a unir DataFrames mediante claves comunes: Enseñar cómo utilizar pd.merge() para combinar información de varias tablas de forma precisa.
Conocer y aplicar distintos tipos de joins: Explicar el funcionamiento de inner, left, right y outer joins, y cómo seleccionar el más adecuado según la situación.
Generar DataFrames integrales y consistentes: Demostrar cómo crear datasets completos, manteniendo la coherencia y la integridad de los datos para análisis, visualización y modelado predictivo.'''

#Crear DataFrames de ejemplo
df_empleados = pd.DataFrame({
    'ID': [1, 2, 3, 4],
    'Nombre': ['Ana', 'Luis', 'Carlos', 'Marta']
})

df_salarios = pd.DataFrame({
    'ID': [2, 3, 4, 5],
    'Salario': [60000, 45000, 70000, 52000]
})

## Inner Join (solo coincidencias)
df_inner = pd.merge(df_empleados, df_salarios, on='ID', how='inner')
print("Inner Join (solo coincidencias):")
print(df_inner)

## Left Join (todos de la izquierda)
df_left = pd.merge(df_empleados, df_salarios, on='ID', how='left')
print("\nLeft Join (todos de la izquierda):")
print(df_left)

## Right Join (todos de la derecha)
df_right = pd.merge(df_empleados, df_salarios, on='ID', how='right')
print("\nRight Join (todos de la derecha):")
print(df_right)

## Outer Join (todos de ambos DataFrames)
df_outer = pd.merge(df_empleados, df_salarios, on='ID', how='outer')
print("\nOuter Join (todos de ambos DataFrames):")
print(df_outer)

# El concepto de groupby (Agrupar-Aplicar-Combinar)
print('=' *50)
print("\nEl concepto de groupby (Agrupar-Aplicar-Combinar)\n")

''' Aprender a agrupar datos por categorías: 
Enseñar cómo usar groupby() para segmentar un DataFrame según columnas específicas,
facilitando el análisis por subgrupos.
Aplicar funciones de agregación a cada grupo: 
Mostrar cómo calcular métricas como promedio, máximo, mínimo o sumas de manera 
independiente para cada grupo.
Combinar y presentar resultados resumidos: Explicar cómo reconstruir los resultados
en un DataFrame o Serie final, proporcionando una visión organizada y lista para
visualización, análisis o reporte. '''

## Crear un DataFrame de ejemplo
datos = {
    'Departamento': ['Ventas', 'Ventas', 'Marketing', 'Marketing', 'IT', 'IT'],
    'Empleado': ['Ana', 'Luis', 'Carlos', 'Marta', 'Juan', 'Sofía'],
    'Salario': [50000, 60000, 45000, 48000, 70000, 72000],
    'Años_experiencia': [2, 5, 3, 4, 6, 7]
}
df = pd.DataFrame(datos)
print("DataFrame original: \n", df , '\n')

## Agrupar por Departamento y calcular el salario promedio

grupo_salario = df.groupby('Departamento')['Salario'].mean()
print("Salario promedio por departamento:")
print(grupo_salario)

## Agrupar por Departamento y aplicar múltiples funciones
grupo_multiple = df.groupby('Departamento').agg({
    'Salario': ['mean', 'max', 'min'],
    'Años_experiencia': 'mean'
})
print("\nResumen múltiple por departamento:")
print(grupo_multiple)

## Combinar resultados en un DataFrame
grupo_combinado = df.groupby('Departamento').sum(numeric_only=True)
print("\nSuma total de salarios y años de experiencia por departamento:")
print(grupo_combinado)

# groupby Parte 1: Agrupando y aplicando una función (.sum())
print('=' *50)
print("\ngroupby Parte 1: Agrupando y aplicando una función (.sum())\n")

''' Aprender a agrupar datos por categorías: Enseñar cómo usar groupby() para segmentar un DataFrame según una columna específica, organizando la información por subgrupos.
Aplicar la función .sum() a cada grupo: Mostrar cómo calcular la suma de valores numéricos dentro de cada grupo, facilitando el análisis de métricas acumulativas como ventas, ingresos o bonos.
Generar resúmenes claros y útiles: Explicar cómo combinar los resultados en un DataFrame final, proporcionando información organizada y lista para visualización, reportes y análisis estadístico.
'''

## Ejemplo 1
print("Ejemplo 1:\n")

data = {
    'Categoria': ['A', 'A', 'B', 'B', 'A', 'B'],
    'Ventas': [100, 150, 200, 250, 300, 350],
    'Gastos': [50, 75, 100, 125, 150, 175]
}
df = pd.DataFrame(data)
print("DataFrame original: \n", df, '\n')
resultado = df.groupby('Categoria').sum()
print(resultado)

## Ejemplo 2
print("\nEjemplo 2:\n")

## Crear un DataFrame de ejemplo
datos = {
    'Departamento': ['Ventas', 'Ventas', 'Marketing', 'Marketing', 'IT', 'IT'],
    'Empleado': ['Ana', 'Luis', 'Carlos', 'Marta', 'Juan', 'Sofía'],
    'Ventas': [2000, 3500, 4000, 3000, 0, 0],
    'Bonos': [200, 300, 150, 100, 0, 0]
}
df = pd.DataFrame(datos)
print("DataFrame original: \n", df , '\n')

## Agrupar por Departamento y calcular la suma de Ventas y Bonos
suma_departamento = df.groupby('Departamento').sum(numeric_only=True)
print("Suma total por Departamento:")
print(suma_departamento)

# groupby Parte 2: Múltiples agregaciones con .agg()
print('=' *50)
print("\ngroupby Parte 2: Múltiples agregaciones con .agg()\n")

''' Aprender a agrupar datos por categorías: Enseñar cómo usar groupby() para segmentar un DataFrame según columnas específicas.
Aplicar múltiples funciones de agregación a cada grupo: Mostrar cómo calcular distintas métricas, como sumas, promedios y máximos, usando .agg() para un análisis más completo.
Generar resúmenes detallados y claros: Explicar cómo combinar los resultados de múltiples agregaciones en un DataFrame organizado, listo para análisis, reportes y visualización de datos.'''

## ejemplo 1
print("Ejemplo 1:\n")
df = pd.DataFrame({
    'categoria': ['A', 'A', 'B', 'B', 'C', 'C'],
    'valor1': [10, 15, 20, 25, 30, 35],
    'valor2': [100, 150, 200, 250, 300, 350]
})
print("DataFrame original:\n", df , '\n')

resultado1 = df[['valor1', 'valor2']].agg(['mean', 'std', 'min', 'max'])
print("Múltiples agregaciones sin agrupar:\n", resultado1 , '\n')

resultado2 = df.agg({'valor1': ['mean', 'sum'], 'valor2': ['std', 'count']})
print("Múltiples agregaciones sin agrupar con diferentes funciones por columna:\n", resultado2 , '\n')

resultado3 = df.groupby('categoria').agg({
    'valor1': ['mean', 'std'],
    'valor2': ['sum', 'count']
})
print("Múltiples agregaciones agrupando por 'categoria':\n", resultado3 , '\n')

## ejemplo 2
print("Ejemplo 2:\n")

datos = {
    'Departamento': ['Ventas', 'Ventas', 'Marketing', 'Marketing', 'IT', 'IT'],
    'Empleado': ['Ana', 'Luis', 'Carlos', 'Marta', 'Juan', 'Sofía'],
    'Ventas': [2000, 3500, 4000, 3000, 0, 0],
    'Bonos': [200, 300, 150, 100, 0, 0],
    'Horas_trabajadas': [40, 45, 38, 42, 50, 48]
}
df = pd.DataFrame(datos)
print("DataFrame original: \n", df , '\n')

## Agrupar por Departamento y aplicar múltiples funciones con .agg()
resumen = df.groupby('Departamento').agg({
    'Ventas': ['sum', 'mean', 'max'],
    'Bonos': 'mean',
    'Horas_trabajadas': 'max'
})

print("Resumen múltiple por Departamento:")
print(resumen)

# Introducción a las Tablas Dinámicas (pivot_table)
print('=' *50)
print("\nIntroducción a las Tablas Dinámicas (pivot_table)\n")

''' Aprender a crear tablas dinámicas con Pandas: 
Enseñar cómo usar pivot_table() para reorganizar y resumir datos de manera flexible.
Aplicar funciones de agregación a los datos: 
Mostrar cómo calcular sumas, promedios u otras métricas dentro de los grupos definidos 
por filas y columnas.
Generar resúmenes claros y estructurados: 
Explicar cómo manejar valores faltantes y presentar resultados en un formato fácil de 
interpretar, útil para análisis, reportes y visualizaciones.
'''

## Crear un DataFrame de ejemplo
datos = {
    'Departamento': ['Ventas', 'Ventas', 'Marketing', 'Marketing', 'IT', 'IT'],
    'Empleado': ['Ana', 'Luis', 'Carlos', 'Marta', 'Juan', 'Sofía'],
    'Ventas': [2000, 3500, 4000, 3000, 0, 0],
    'Bonos': [200, 300, 150, 100, 0, 0]
}
df = pd.DataFrame(datos)
print("DataFrame original: \n", df , '\n')

## Crear una tabla dinámica
tabla_dinamica = pd.pivot_table(
    df,
    values='Ventas',          # Columna a resumir
    index='Departamento',     # Filas de la tabla dinámica
    columns='Empleado',       # Columnas de la tabla dinámica
    aggfunc='sum',            # Función de agregación
    fill_value=0              # Rellenar valores faltantes con 0
)

print("Tabla dinámica de Ventas por Departamento y Empleado:")
print(tabla_dinamica)




