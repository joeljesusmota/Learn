import pandas as pd
import numpy as np

## Taller Práctico: Exploración y filtrado de un dataset de películas

def taller_exploracion_peliculas():
    print(" TALLER PRÁCTICO: EXPLORACIÓN Y FILTRADO DE DATOS DE PELÍCULAS")
    print("=" * 65)

### Crear dataset de películas de ejemplo
np.random.seed(42)  # Para reproducibilidad

datos_peliculas = {
    'titulo': ['El Padrino', 'Pulp Fiction', 'El Señor de los Anillos', 'Matrix', 'Titanic',
                'Interestelar', 'El Caballero Oscuro', 'Forrest Gump', 'Origen', 'Gladiador',
                'El Silencio de los Corderos', 'Parásitos', 'Avatar', 'Jurassic Park', 'Star Wars',
                'Volver al Futuro', 'Toy Story', 'Buscando a Nemo', 'Los Vengadores', 'Harry Potter'],
    'anio': [1972, 1994, 2001, 1999, 1997, 2014, 2008, 1994, 2010, 2000,
            1991, 2019, 2009, 1993, 1977, 1985, 1995, 2003, 2012, 2001],
    'genero': ['Drama', 'Crimen', 'Fantasía', 'Ciencia Ficción', 'Romance',
                'Ciencia Ficción', 'Acción', 'Drama', 'Ciencia Ficción', 'Acción',
                'Thriller', 'Drama', 'Ciencia Ficción', 'Aventura', 'Ciencia Ficción',
                'Ciencia Ficción', 'Animación', 'Animación', 'Acción', 'Fantasía'],
    'duracion_minutos': [175, 154, 178, 136, 194, 169, 152, 142, 148, 155,
                        118, 132, 162, 127, 121, 116, 81, 100, 143, 152],
    'director': ['Francis Ford Coppola', 'Quentin Tarantino', 'Peter Jackson', 'Hermanas Wachowski', 'James Cameron',
                'Christopher Nolan', 'Christopher Nolan', 'Robert Zemeckis', 'Christopher Nolan', 'Ridley Scott',
                'Jonathan Demme', 'Bong Joon-ho', 'James Cameron', 'Steven Spielberg', 'George Lucas',
                'Robert Zemeckis', 'John Lasseter', 'Andrew Stanton', 'Joss Whedon', 'Chris Columbus'],
    'calificacion': [9.2, 8.9, 8.9, 8.7, 7.9, 8.6, 9.0, 8.8, 8.8, 8.5,
                    8.6, 8.6, 7.8, 8.1, 8.6, 8.5, 8.3, 8.1, 8.0, 7.6],
    'presupuesto_millones': [6, 8, 93, 63, 200, 165, 185, 55, 160, 103,
                            19, 11, 237, 63, 11, 19, 30, 94, 220, 125]
}

### Crear DataFrame
df_peliculas = pd.DataFrame(datos_peliculas)

### === EXPLORACIÓN INICIAL ===

print("\n1.  EXPLORACIÓN INICIAL DEL DATASET")
print("-" * 40)

print("Primeras 5 películas:")
print(df_peliculas.head())

print("\nÚltimas 5 películas:")
print(df_peliculas.tail())

print(f"\nDimensiones del dataset: {df_peliculas.shape}")
print(f"\nInformación del dataset:")
print(df_peliculas.info())

print("\nResumen estadístico:")
print(df_peliculas.describe())

### === FILTRADO BÁSICO ===

print("\n\n2. 🔍 FILTRADO BÁSICO")
print("-" * 40)

### Películas con calificación mayor a 8.5

peliculas_alta_calificacion = df_peliculas[df_peliculas['calificacion'] > 8.5]
print("Películas con calificación > 8.5:")
print(peliculas_alta_calificacion[['titulo', 'calificacion']])

### Películas de ciencia ficción

peliculas_ciencia_ficcion = df_peliculas[df_peliculas['genero'] == 'Ciencia Ficción']
print("\nPelículas de Ciencia Ficción:")
print(peliculas_ciencia_ficcion[['titulo', 'anio', 'calificacion']])

### === FILTRADO CON MÚLTIPLES CONDICIONES (AND) ===

print("\n\n3.  FILTRADO CON MÚLTIPLES CONDICIONES (AND)")
print("-" * 40)

### Películas de Christopher Nolan con calificación > 8.5

condicion_director = df_peliculas['director'] == 'Christopher Nolan'
condicion_calificacion = df_peliculas['calificacion'] > 8.5
peliculas_nolan = df_peliculas[condicion_director & condicion_calificacion]

print("Películas de Christopher Nolan con calificación > 8.5:")
print(peliculas_nolan[['titulo', 'anio', 'calificacion']])

### Películas de los años 90 con duración > 150 minutos
condicion_anio = (df_peliculas['anio'] >= 1990) & (df_peliculas['anio'] < 2000)
condicion_duracion = df_peliculas['duracion_minutos'] > 150
peliculas_largas_90s = df_peliculas[condicion_anio & condicion_duracion]

print("\nPelículas de los 90s con duración > 150 minutos:")
print(peliculas_largas_90s[['titulo', 'anio', 'duracion_minutos']])

### === FILTRADO CON CONDICIONES OR ===

print("\n\n4. 🔄 FILTRADO CON CONDICIONES OR")
print("-" * 40)

### Películas de Animación o Fantasía
condicion_animacion = df_peliculas['genero'] == 'Animación'
condicion_fantasia = df_peliculas['genero'] == 'Fantasía'
peliculas_animacion_fantasia = df_peliculas[condicion_animacion | condicion_fantasia]

print("Películas de Animación o Fantasía:")
print(peliculas_animacion_fantasia[['titulo', 'genero', 'anio']])

### Películas de James Cameron o Steven Spielberg

directores_famosos = ['James Cameron', 'Steven Spielberg']
peliculas_directores_famosos = df_peliculas[df_peliculas['director'].isin(directores_famosos)]

print("\nPelículas de James Cameron o Steven Spielberg:")
print(peliculas_directores_famosos[['titulo', 'director', 'anio']])

### === FILTRADO CON CONDICIONES COMPLEJAS ===
print("\n\n5.  FILTRADO CON CONDICIONES COMPLEJAS")
print("-" * 40)

### Películas con alto presupuesto (>100M) Y alta calificación (>8.0) O de Ciencia Ficción

condicion_presupuesto = df_peliculas['presupuesto_millones'] > 100
condicion_calificacion_alta = df_peliculas['calificacion'] > 8.0
condicion_ciencia_ficcion = df_peliculas['genero'] == 'Ciencia Ficción'

peliculas_complejas = df_peliculas[
    (condicion_presupuesto & condicion_calificacion_alta) | condicion_ciencia_ficcion
]

print("Películas con (presupuesto > 100M Y calificación > 8.0) O de Ciencia Ficción:")
print(peliculas_complejas[['titulo', 'genero', 'presupuesto_millones', 'calificacion']])

### Películas de antes del 2000 con duración entre 120 y 150 minutos

condicion_anio_antiguo = df_peliculas['anio'] < 2000
condicion_duracion_rango = (df_peliculas['duracion_minutos'] >= 120) & (df_peliculas['duracion_minutos'] <= 150)

peliculas_antiguas_medias = df_peliculas[condicion_anio_antiguo & condicion_duracion_rango]

print("\nPelículas de antes del 2000 con duración entre 120-150 minutos:")
print(peliculas_antiguas_medias[['titulo', 'anio', 'duracion_minutos']])

###  === ANÁLISIS DE RESULTADOS ===

print("\n\n6.  ANÁLISIS DE RESULTADOS")
print("-" * 40)

###  Estadísticas de los filtros aplicados

print("Resumen de los filtros aplicados:")
print(f"Total de películas en dataset: {len(df_peliculas)}")
print(f"Películas con calificación > 8.5: {len(peliculas_alta_calificacion)}")
print(f"Películas de Ciencia Ficción: {len(peliculas_ciencia_ficcion)}")
print(f"Películas de Christopher Nolan > 8.5: {len(peliculas_nolan)}")
print(f"Películas de los 90s > 150min: {len(peliculas_largas_90s)}")
print(f"Películas de Animación o Fantasía: {len(peliculas_animacion_fantasia)}")
print(f"Películas con condiciones complejas: {len(peliculas_complejas)}")

###  Calificación promedio por género

print("\nCalificación promedio por género:")
calificacion_por_genero = df_peliculas.groupby('genero')['calificacion'].mean().sort_values(ascending=False)
print(calificacion_por_genero)

### Presupuesto promedio por director

print("\nPresupuesto promedio por director (top 5):")
presupuesto_por_director = df_peliculas.groupby('director')['presupuesto_millones'].mean().sort_values(ascending=False).head(5)
print(presupuesto_por_director)

### === EJERCICIOS PRÁCTICOS ===

print("\n\n7.  EJERCICIOS PRÁCTICOS")
print("-" * 40)

### Ejercicio 1: Películas de los 2000s con calificación > 8.0
df_pelis_20002009 =  (df_peliculas['anio'] > 2000) & (df_peliculas['anio'] < 2009)
df_pelis8 = df_peliculas['calificacion'] > 8.0

df_pelis1 = df_peliculas[df_pelis_20002009 & df_pelis8]

print(df_pelis1[['titulo', 'anio', 'calificacion']])




print("-" * 40)
###  Ejercicio 2: Películas con duración menor a 120 minutos y presupuesto > 50M
print("\nEjercicio 2: Películas con duración < 120min y presupuesto > 50M")
peli120 = df_peliculas['duracion_minutos'] < 120
peli50 = df_peliculas['presupuesto_millones'] > 50

df_pelis2 = df_peliculas[peli120 & peli50]

print(df_pelis2[['titulo', 'duracion_minutos', 'presupuesto_millones']])




print("-" * 40)
# Ejercicio 3: Películas de Drama o Romance con calificación entre 7.5 y 8.5
print("\nEjercicio 3: Películas de Drama o Romance con calificación 7.5-8.5")

genero = (df_peliculas['genero'] == 'Drama') | (df_peliculas['genero'] == 'Romance')

calificacion = (df_peliculas['calificacion'] >= 7.5) & (df_peliculas['calificacion'] <= 8.5)

df_pelis3 = df_peliculas[calificacion | genero]

print(df_pelis3[["titulo", "genero", "calificacion"]])




print("-" * 40)
# Ejercicio 4: Pelicuas de accion o comedia entre 1995 y 2010 con duracion > 120 minutos
print("\nEjerccio 4: Películas de Acción o Comedia entre 1995 y 2010 con duración > 120 minutos")
print("-" * 40)

mask_anio = (df_peliculas['anio'] >= 1995) & (df_peliculas['anio'] <=2010)
print("mask_anio: ",type(mask_anio))












def main():
    taller_exploracion_peliculas()

print("\n" + "=" * 65)
print("🎉 ¡Taller completado!")
print("Habilidades practicadas:")
print(" Exploración inicial de datos")
print(" Filtrado con condiciones simples")
print(" Filtrado con múltiples condiciones (AND/OR)")
print(" Uso de operadores de comparación")
print(" Agrupamiento y análisis estadístico")
print("=" * 65)

if __name__ == "__main__":
    main()



