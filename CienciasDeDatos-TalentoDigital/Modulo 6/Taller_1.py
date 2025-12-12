import pandas as pd
import numpy as np
from datetime import datetime
import re

## Objetivo

''' El objetivo de este taller es desarrollar habilidades prácticas en la identificación 
y corrección de problemas comunes en datasets reales. Los participantes aprenderán a manejar val
ores missing, estandarizar formatos, eliminar duplicados, tratar con outliers y reorganizar datos 
para convertirlos en un formato estructurado y analizable. '''


def taller_limpieza_datos():
    print("TALLER PRÁCTICO: LIMPIEZA DE DATASET DESORDENADO")
    print("=" * 60)
    
     ## Crear dataset desordenado de ejemplo
    np.random.seed(42)     ####################### EXPLICACION
    print('EXPLICACION DE => np.random.seed(42)')


    
    datos_desordenados = {
        'ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
        'Nombre': ['Juan Pérez', 'MARIA GARCIA', 'carlos lopez', 'Ana Martínez', 
                  'LUIS Rodriguez', None, 'Sofia Hernandez', 'pedro gomez', 
                  'Laura Díaz', 'Marta Fernández', 'Javier Sánchez', 'Elena Torres'],
        'Edad': ['25', '32', '28', '45', '29', '38', '22', '51', '33', '27', '41', '999'],
        'Email': ['juan@email.com', 'maria@email.com', 'carlos@email.com', 'ana@email.com',
                 'luis@email.com', 'jose@email.com', 'sofia@email.com', 'pedro@email.com',
                 'laura@email.com', 'marta@email.com', 'javier@email.com', 'elena@email.com'],
        'Salario': ['35000', '42000', '38000', '55000', '32000', '48000', 
                   '29000', '60000', '45000', '51000', '72000', '1000000'],
        'Fecha_Contratacion': ['2022-01-15', '15/03/2021', '2020-12-01', '2023-02-28',
                              '2021-07-15', '2022-11-30', '2023-03-15', '2020-05-20',
                              '2022-06-10', '2021-09-05', '2020-08-12', '2023-01-20'],
        'Departamento': ['Ventas', 'TI', 'ventas', 'RH', 'TI', 'Marketing', 
                        'VENTAS', 'RH', 'TI', 'Marketing', 'Ventas', 'CEO'],
        'Telefono': ['+34 912 345 678', '912345679', '912-345-680', '912345681',
                    '+34 912 345 682', '912345683', '912-345-684', '912345685',
                    '+34 912 345 686', '912345687', '912-345-688', '912345689'],
        'Activo': ['Sí', 'SI', 'si', 'No', 'SI', 'si', 'NO', 'Si', 'si', 'No', 'SI', 'si']
    }
    
    df = pd.DataFrame(datos_desordenados)
    print("Dataset original desordenado:")
    print(df)
    print("\n" + "="*60)
    
    ## === 1. MANEJO DE VALORES FALTANTES ===
    print("\n1.  MANEJO DE VALORES FALTANTES")
    print("-" * 40)
    
    print("Valores faltantes por columna:")
    print(df.isnull().sum())
    
    # Eliminar filas con valores faltantes en columnas críticas
    df_clean = df.dropna(subset=['Nombre'])
    print(f"\nFilas después de eliminar NaN en Nombre: {len(df_clean)}")
    
     ## === 2. NORMALIZACIÓN DE TEXTO ===
    print("\n\n2.  NORMALIZACIÓN DE TEXTO")
    print("-" * 40)
    
    ## Normalizar nombres (title case)
    df_clean['Nombre'] = df_clean['Nombre'].str.title()
    print("Nombres normalizados:")
    print(df_clean['Nombre'].head())
    
    ## Normalizar departamentos (uppercase)
    df_clean['Departamento'] = df_clean['Departamento'].str.upper()
    print("\nDepartamentos normalizados:")
    print(df_clean['Departamento'].value_counts())
    
    ## === 3. LIMPIEZA DE DATOS NUMÉRICOS ===
    print("\n\n3.  LIMPIEZA DE DATOS NUMÉRICOS")
    print("-" * 40)
    
    ## Convertir edad a numérico y manejar outliers
    df_clean['Edad'] = pd.to_numeric(df_clean['Edad'], errors='coerce')
    ## Identificar y corregir outlier en edad (999)
    edad_median = df_clean['Edad'].median()
    df_clean['Edad'] = df_clean['Edad'].apply(lambda x: edad_median if x > 100 else x)
    print("Edades limpiadas:")
    print(df_clean['Edad'].describe())
    
    ## Limpiar y convertir salario
    df_clean['Salario'] = pd.to_numeric(df_clean['Salario'], errors='coerce')
    ## Identificar y manejar outlier en salario (1,000,000)
    ####################### PROFUNDISAR ESTE TEMA
    print('PROFUNDISAR ESTE TEMA', "!" * 50)
    salario_q3 = df_clean['Salario'].quantile(0.75)
    salario_iqr = df_clean['Salario'].quantile(0.75) - df_clean['Salario'].quantile(0.25)
    limite_superior = salario_q3 + 1.5 * salario_iqr
    df_clean['Salario'] = df_clean['Salario'].apply(
        lambda x: salario_q3 if x > limite_superior else x
    )
    print("\nSalarios limpiados:")
    print(df_clean['Salario'].describe())
    
    ## === 4. NORMALIZACIÓN DE FECHAS ===
    ####################### PROFUNDISAR ESTE TEMA
    print('PROFUNDISAR ESTE TEMA', "!" * 50)
    print("\n\n4. 📅 NORMALIZACIÓN DE FECHAS")
    print("-" * 40)
    
    def normalizar_fecha(fecha_str):
        try:
             ## Intentar formato YYYY-MM-DD
            if re.match(r'\d{4}-\d{2}-\d{2}', str(fecha_str)):
                return pd.to_datetime(fecha_str)
            ## Intentar formato DD/MM/YYYY
            elif re.match(r'\d{2}/\d{2}/\d{4}', str(fecha_str)):
                return pd.to_datetime(fecha_str, format='%d/%m/%Y')
            else:
                return pd.NaT
        except:
            return pd.NaT
    
    df_clean['Fecha_Contratacion'] = df_clean['Fecha_Contratacion'].apply(normalizar_fecha)
    print("Fechas normalizadas:")
    print(df_clean['Fecha_Contratacion'].head())
    
    ## === 5. ESTANDARIZACIÓN DE TELÉFONOS ===
    ####################### PROFUNDISAR ESTE TEMA
    print('PROFUNDISAR ESTE TEMA', "!" * 50)
    print("\n\n5. 📞 ESTANDARIZACIÓN DE TELÉFONOS")
    print("-" * 40)
    
    def normalizar_telefono(telefono):
        ## Eliminar caracteres no numéricos
        numeros = re.sub(r'\D', '', str(telefono))
         ## Asegurar 9 dígitos
        if len(numeros) == 9:
            return f"+34 {numeros[:3]} {numeros[3:6]} {numeros[6:]}"
        else:
            return np.nan
    
    df_clean['Telefono'] = df_clean['Telefono'].apply(normalizar_telefono)
    print("Teléfonos normalizados:")
    print(df_clean['Telefono'].head())
    
     ## === 6. NORMALIZACIÓN DE VALORES BOOLEANOS ===
     ####################### PROFUNDISAR ESTE TEMA
    print('PROFUNDISAR ESTE TEMA', "!" * 50)
    print("\n\n6.  NORMALIZACIÓN DE VALORES BOOLEANOS")
    print("-" * 40)
    
    def normalizar_activo(valor):
        if pd.isna(valor):
            return False
        valor_str = str(valor).lower().strip()
        if valor_str in ['sí', 'si', 's', 'yes', 'y', 'true', 't', '1']:
            return True
        else:
            return False
    
    df_clean['Activo'] = df_clean['Activo'].apply(normalizar_activo)
    print("Valores Activo normalizados:")
    print(df_clean['Activo'].value_counts())
    
    ## === 7. ELIMINACIÓN DE DUPLICADOS ===
    print("\n\n7.  ELIMINACIÓN DE DUPLICADOS")
    print("-" * 40)
    
    ## Verificar duplicados basados en email
    duplicados = df_clean.duplicated(subset=['Email'], keep=False)
    print(f"Registros duplicados por email: {duplicados.sum()}")
    
    ## Eliminar duplicados, manteniendo el primero
    df_clean = df_clean.drop_duplicates(subset=['Email'], keep='first')
    print(f"Filas después de eliminar duplicados: {len(df_clean)}")
    
    ## === 8. VERIFICACIÓN FINAL Y EXPORTACIÓN ===
    print("\n\n8. 🎯 VERIFICACIÓN FINAL")
    print("-" * 40)
    
    print("Dataset limpio - Información general:")
    print(df_clean.info())
    
    print("\nValores faltantes después de la limpieza:")
    print(df_clean.isnull().sum())
    
    print("\nEstadísticas descriptivas:")
    print(df_clean[['Edad', 'Salario']].describe())
    
    print("\nPrimeras filas del dataset limpio:")
    print(df_clean.head())
    
    ## Exportar dataset limpio
    df_clean.to_csv('dataset_limpio.csv', index=False, encoding='utf-8')
    print("\n✅ Dataset limpio exportado como 'dataset_limpio.csv'")
    
    return df_clean

def resumen_tecnicas_aplicadas():
    print("\n" + "=" * 70)
    print("📋 RESUMEN DE TÉCNICAS DE LIMPIEZA APLICADAS")
    print("=" * 70)
    
    tecnicas = [
        " Detección y manejo de valores faltantes",
        " Normalización de texto (capitalización consistente)",
        " Conversión de tipos de datos numéricos",
        " Detección y corrección de outliers",
        " Estandarización de formatos de fecha",
        " Normalización de formatos de teléfono",
        " Uniformización de valores booleanos",
        " Eliminación de registros duplicados",
        " Validación de integridad de datos",
        " Exportación de datos limpios"
    ]
    
    for tecnica in tecnicas:
        print(tecnica)

if __name__ == "__main__":
    dataset_limpio = taller_limpieza_datos()
    resumen_tecnicas_aplicadas()
    print("\n ¡Taller completado! Dataset limpio y listo para análisis.")

