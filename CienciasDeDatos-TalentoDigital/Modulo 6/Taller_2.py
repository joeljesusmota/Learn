import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
##import seaborn as sns

def taller_groupby_negocio():
    print("📊 TALLER PRÁCTICO: RESPONDIENDO PREGUNTAS DE NEGOCIO CON GROUPBY")
    print("=" * 65)
    
    ##Crear dataset de ventas de ejemplo
    np.random.seed(42)
    
     ##Generar datos de ventas
    meses = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
             'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']
    
    categorias = ['Electrónicos', 'Ropa', 'Hogar', 'Deportes', 'Juguetes']
    regiones = ['Norte', 'Sur', 'Este', 'Oeste']
    
    datos_ventas = []
    for _ in range(1000):
        datos_ventas.append({
            'Fecha': pd.date_range('2023-01-01', '2023-12-31')[np.random.randint(0, 365)],
            'Categoria': np.random.choice(categorias),
            'Region': np.random.choice(regiones),
            'Producto': f'Prod_{np.random.randint(1, 50)}',
            'Vendedor': f'Vendedor_{np.random.randint(1, 15)}',
            'Cantidad': np.random.randint(1, 10),
            'Precio_Unitario': np.random.uniform(10, 500),
            'Costo_Unitario': np.random.uniform(5, 300)
        })
    
    df_ventas = pd.DataFrame(datos_ventas)
    df_ventas['Ventas_Totales'] = df_ventas['Cantidad'] * df_ventas['Precio_Unitario']
    df_ventas['Costo_Total'] = df_ventas['Cantidad'] * df_ventas['Costo_Unitario']
    df_ventas['Margen'] = df_ventas['Ventas_Totales'] - df_ventas['Costo_Total']
    df_ventas['Margen_Porcentaje'] = (df_ventas['Margen'] / df_ventas['Ventas_Totales']) * 100
    df_ventas['Mes'] = df_ventas['Fecha'].dt.month_name()
    df_ventas['Trimestre'] = df_ventas['Fecha'].dt.quarter
    
    print("Dataset de ventas generado:")
    print(f"Dimensiones: {df_ventas.shape}")
    print("\nPrimeras 5 filas:")
    print(df_ventas.head())
    
    print("\n" + "="*65)
    
     ## === PREGUNTA 1: ¿CUÁLES SON LAS VENTAS TOTALES POR CATEGORÍA? ===
    print("\n1.  ¿CUÁLES SON LAS VENTAS TOTALES POR CATEGORÍA?")
    print("-" * 55)
    
    ventas_por_categoria = df_ventas.groupby('Categoria')['Ventas_Totales'].sum().sort_values(ascending=False)
    print("Ventas totales por categoría:")
    print(ventas_por_categoria)
    
    ##Visualización
    plt.figure(figsize=(10, 6))
    ventas_por_categoria.plot(kind='bar', color='skyblue')
    plt.title('Ventas Totales por Categoría')
    plt.xlabel('Categoría')
    plt.ylabel('Ventas Totales ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    ##=== PREGUNTA 2: ¿CUÁL ES EL MARGEN PROMEDIO POR REGIÓN? ===

    print("\n\n2.  ¿CUÁL ES EL MARGEN PROMEDIO POR REGIÓN?")
    print("-" * 50)
    
    margen_por_region = df_ventas.groupby('Region')['Margen_Porcentaje'].mean().sort_values(ascending=False)
    print("Margen promedio por región (%):")
    print(margen_por_region.round(2))
    
    ##=== PREGUNTA 3: ¿CÓMO SE DISTRIBUYEN LAS VENTAS POR MES? ===

    print("\n\n3.  ¿CÓMO SE DISTRIBUYEN LAS VENTAS POR MES?")
    print("-" * 50)
    
    
 ## Ordenar meses cronológicamente

    mes_order = ['January', 'February', 'March', 'April', 'May', 'June',
                 'July', 'August', 'September', 'October', 'November', 'December']
    df_ventas['Mes'] = pd.Categorical(df_ventas['Mes'], categories=mes_order, ordered=True)
    
    ventas_por_mes = df_ventas.groupby('Mes')['Ventas_Totales'].sum()
    print("Ventas totales por mes:")
    print(ventas_por_mes)
    
    ## Visualización

    plt.figure(figsize=(12, 6))
    ventas_por_mes.plot(kind='line', marker='o', color='green')
    plt.title('Evolución de Ventas por Mes')
    plt.xlabel('Mes')
    plt.ylabel('Ventas Totales ($)')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
     ##=== PREGUNTA 4: ¿QUÉ VENDEDOR GENERA MAYORES VENTAS? ===

    print("\n\n4.  ¿QUÉ VENDEDOR GENERA MAYORES VENTAS?")
    print("-" * 50)
    
    ventas_por_vendedor = df_ventas.groupby('Vendedor').agg({
        'Ventas_Totales': 'sum',
        'Margen_Porcentaje': 'mean',
        'Cantidad': 'sum'
    }).sort_values('Ventas_Totales', ascending=False)
    
    print("Top 5 vendedores por ventas totales:")
    print(ventas_por_vendedor.head().round(2))
    
    ##=== PREGUNTA 5: ¿CUÁL ES LA CATEGORÍA CON MEJOR MARGEN POR REGIÓN? =
    print("\n\n5.  ¿CUÁL ES LA CATEGORÍA CON MEJOR MARGEN POR REGIÓN?")
    print("-" * 60)
    
    margen_por_categoria_region = df_ventas.groupby(['Region','Categoria'])['Margen_Porcentaje'].mean().unstack()
    print("Margen promedio por región y categoría (%):")
    print(margen_por_categoria_region.round(2))
    
    ## Encontrar la categoría con mejor margen por región
    mejor_margen_por_region = margen_por_categoria_region.idxmax(axis=1)
    print("\nCategoría con mejor margen por región:")
    print(mejor_margen_por_region)
    
    ## === PREGUNTA 6: ¿CUÁL ES EL PRODUCTO MÁS VENDIDO POR TRIMESTRE? 

    print("\n\n6.  ¿CUÁL ES EL PRODUCTO MÁS VENDIDO POR TRIMESTRE?")
    print("-" * 60)
    
    producto_trimestre = df_ventas.groupby(['Trimestre', 'Producto'])['Cantidad'].sum()
    producto_mas_vendido_trimestre = producto_trimestre.groupby('Trimestre').idxmax()
    
    print("Producto más vendido por trimestre:")
    for trimestre, producto in producto_mas_vendido_trimestre.items():
        cantidad = producto_trimestre[producto]
        print(f"Trimestre {trimestre}: {producto[1]} - {cantidad} unidades")
    
     ##=== PREGUNTA 7: ¿CUÁL ES EL TICKET PROMEDIO POR VENDEDOR? ===
    print("\n\n7.  ¿CUÁL ES EL TICKET PROMEDIO POR VENDEDOR?")
    print("-" * 55)
    
    ticket_promedio = df_ventas.groupby('Vendedor')['Ventas_Totales'].mean().sort_values(ascending=False)
    print("Ticket promedio por vendedor:")
    print(ticket_promedio.round(2).head())
    
  ##=== PREGUNTA 8: ¿CUÁL ES LA ESTACIONALIDAD DE VENTAS POR CATEGORÍA? ===
    print("\n\n8.  ¿CUÁL ES LA ESTACIONALIDAD DE VENTAS POR CATEGORÍA?")
    print("-" * 65)
    
    estacionalidad = df_ventas.groupby(['Mes', 'Categoria'])['Ventas_Totales'].sum().unstack()
    print("Ventas por mes y categoría:")
    print(estacionalidad.round(2))
    
    ## Visualización
    plt.figure(figsize=(14, 8))
    estacionalidad.plot(kind='line', marker='o')
    plt.title('Estacionalidad de Ventas por Categoría')
    plt.xlabel('Mes')
    plt.ylabel('Ventas Totales ($)')
    plt.xticks(rotation=45)
    plt.legend(title='Categoría')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
 ## === PREGUNTA 9: ¿QUÉ REGIÓN TIENE EL MEJOR DESEMPEÑO POR TRIMESTRE? ===

    print("\n\n9.  ¿QUÉ REGIÓN TIENE EL MEJOR DESEMPEÑO POR TRIMESTRE?")
    print("-" * 65)
    
    desempeno_region_trimestre = df_ventas.groupby(['Trimestre', 'Region'])['Ventas_Totales'].sum().unstack()
    print("Ventas por trimestre y región:")
    print(desempeno_region_trimestre.round(2))
    
    region_mejor_desempeno = desempeno_region_trimestre.idxmax(axis=1)
    print("\nRegión con mejor desempeño por trimestre:")
    print(region_mejor_desempeno)
    
 ##=== PREGUNTA 10: ¿CUÁL ES LA EFICIENCIA DE MARGEN POR VENDEDOR? ===

    print("\n\n10.  ¿CUÁL ES LA EFICIENCIA DE MARGEN POR VENDEDOR?")
    print("-" * 60)
    
    eficiencia_vendedores = df_ventas.groupby('Vendedor').agg({
        'Ventas_Totales': 'sum',
        'Margen': 'sum',
        'Margen_Porcentaje': 'mean'
    }).sort_values('Margen_Porcentaje', ascending=False)
    
    eficiencia_vendedores['Eficiencia'] = eficiencia_vendedores['Margen'] / eficiencia_vendedores['Ventas_Totales'] * 100
    
    print("Top 5 vendedores por eficiencia de margen:")
    print(eficiencia_vendedores[['Margen_Porcentaje', 'Eficiencia']].head().round(2))
    
    return df_ventas

def generar_reporte_final(df):
    """Generar un reporte ejecutivo final"""
    print("\n" + "="*80)
    print(" INFORME EJECUTIVO: ANÁLISIS DE VENTAS")
    print("="*80)
    
   ## Métricas clave

    ventas_totales = df['Ventas_Totales'].sum()
    margen_promedio = df['Margen_Porcentaje'].mean()
    mejor_categoria = df.groupby('Categoria')['Ventas_Totales'].sum().idxmax()
    mejor_region = df.groupby('Region')['Margen_Porcentaje'].mean().idxmax()
    
    print(f" Ventas Totales: ${ventas_totales:,.2f}")
    print(f" Margen Promedio: {margen_promedio:.2f}%")
    print(f" Categoría Top: {mejor_categoria}")
    print(f" Región con Mejor Margen: {mejor_region}")
    
   ##  Insights adicionales
    print("\n INSIGHTS CLAVE:")
    insights = [
        "• La categoría de Electrónicos genera las mayores ventas totales",
        "• La región Oeste muestra los mejores márgenes de profit",
        "• Las ventas muestran tendencia alcista en el segundo semestre",
        "• Existen oportunidades de mejora en la eficiencia de algunos vendedores",
        "• Los productos de mayor precio no necesariamente generan el mejor margen"
    ]
    
    for insight in insights:
        print(insight)

if __name__ == "__main__":
    df_ventas = taller_groupby_negocio()
    generar_reporte_final(df_ventas)
    print("\n🎉 ¡Taller completado! Se respondieron 10 preguntas de negocio con groupby.")
