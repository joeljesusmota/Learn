import pandas as pd
import numpy as np

datos_peliculas = {
    'titulo': ['falsa','El Padrino', 'Pulp Fiction', 'El Señor de los Anillos', 'Matrix', 'Titanic',
                'Interestelar', 'El Caballero Oscuro', 'Forrest Gump', 'Origen', 'Gladiador',
                'El Silencio de los Corderos', 'Parásitos', 'Avatar', 'Jurassic Park', 'Star Wars',
                'Volver al Futuro', 'Toy Story', 'Buscando a Nemo', 'Los Vengadores', 'Harry Potter'],
    'anio': [1996, 1972, 1994, 2001, 1999, 1997, 2014, 2008, 1994, 2010, 2000,
            1991, 2019, 2009, 1993, 1977, 1985, 1995, 2003, 2012, 2001],
    'genero': ['Comedia','Drama', 'Crimen', 'Fantasía', 'Ciencia Ficción', 'Romance',
                'Ciencia Ficción', 'Acción', 'Drama', 'Ciencia Ficción', 'Acción',
                'Thriller', 'Drama', 'Ciencia Ficción', 'Aventura', 'Ciencia Ficción',
                'Ciencia Ficción', 'Animación', 'Animación', 'Acción', 'Fantasía'],
    'duracion_minutos': [121, 175, 154, 178, 136, 194, 169, 152, 142, 148, 155,
                        118, 132, 162, 127, 121, 116, 81, 100, 143, 152],
    'director': ['joel','Francis Ford Coppola', 'Quentin Tarantino', 'Peter Jackson', 'Hermanas Wachowski', 'James Cameron',
                'Christopher Nolan', 'Christopher Nolan', 'Robert Zemeckis', 'Christopher Nolan', 'Ridley Scott',
                'Jonathan Demme', 'Bong Joon-ho', 'James Cameron', 'Steven Spielberg', 'George Lucas',
                'Robert Zemeckis', 'John Lasseter', 'Andrew Stanton', 'Joss Whedon', 'Chris Columbus'],
    'calificacion': [9.9, 9.2, 8.9, 8.9, 8.7, 7.9, 8.6, 9.0, 8.8, 8.8, 8.5,
                    8.6, 8.6, 7.8, 8.1, 8.6, 8.5, 8.3, 8.1, 8.0, 7.6],
    'presupuesto_millones': [10, 6, 8, 93, 63, 200, 165, 185, 55, 160, 103,
                            19, 11, 237, 63, 11, 19, 30, 94, 220, 125]
}

### Crear DataFrame
df_peliculas = pd.DataFrame(datos_peliculas)

### === EJERCICIOS PRÁCTICOS ===

print("\n\ EJERCICIOS PRÁCTICOS")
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
mask_genero = (df_peliculas['genero'] == 'accion') | (df_peliculas['genero'] == 'comedia')

df_pelis4 = df_peliculas[(mask_anio & mask_genero) & df_peliculas['duracion_minutos'] > 120]
print(df_pelis4[['titulo', 'anio', 'genero', 'duracion_minutos']])
