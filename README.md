# Análisis de estadísticas NBA – Manu Ginóbili

Proyecto de análisis de datos en Python utilizando estadísticas históricas de la NBA para evaluar el rendimiento de Manu Ginóbili a lo largo de su carrera, tanto en temporada regular como en playoffs, incluyendo métricas tradicionales y estadísticas normalizadas por 36 minutos.



## Objetivo del proyecto

- Analizar la evolución del rendimiento de Manu Ginóbili por temporada.
- Comparar estadísticas tradicionales vs estadísticas normalizadas por 36 minutos.
- Separar desempeño en **Regular Season** y **Playoffs**.
- Practicar un flujo completo de análisis de datos: limpieza, agregación, visualización y exportación.


## Estructura del proyecto

proyecto_nba/
│
├─ data/            # Dataset original (PlayerStatistics.csv)
├─ scripts/         # Código Python (main.py)
├─ outputs/         # Tablas finales en CSV
├─ visuals/         # Gráficas generadas (PNG)
└─ README.md

## Tecnologías utilizadas
- Python
- Pandas
- Matplotlib

## Dataset
- PlayerStatistics.csv (contiene estadisticas por partido de jugadores en temporada regular y playoffs de la NBA)
- Players.csv (Para filtrar por posicion)

Debido a las restricciones de tamaño de GitHub, el archivo completo
`PlayerStatistics.csv` no se incluye en el repositorio.

El dataset original puede obtenerse desde:
https://www.kaggle.com/datasets/eoinamoore/historical-nba-data-and-player-box-scores

El análisis puede reproducirse colocando el archivo en la carpeta `data/`.

Análisis Exploratorio de Datos (EDA)


Antes de realizar los análisis y comparaciones, se llevó a cabo un análisis exploratorio de datos (EDA) con el objetivo de comprender la estructura del dataset, detectar inconsistencias y preparar la información para el análisis estadístico.

Pasos realizados en el EDA

Revisión de la estructura del dataset (dtype, isna, describe).

Identificación de columnas relevantes para el análisis (puntos, asistencias, rebotes, minutos, fechas).

Detección de valores nulos, principalmente en la columna de minutos jugados.

Eliminación de registros con minutos nulos o inválidos.

Identificación y corrección de valores anómalos (minutos negativos).

Conversión de columnas de fecha a formato datetime.

Creación de variables derivadas:

Nombre completo del jugador.

Temporada NBA (season) basada en la fecha del partido.

Validación de rangos lógicos en estadísticas básicas.

Observaciones del EDA

Los minutos jugados presentan alta variabilidad entre temporadas, lo que justifica el uso de métricas normalizadas por 36 minutos.

Existen temporadas con menor cantidad de juegos, asociadas a lesiones o cambios de rol.

El dataset es consistente tras la limpieza y permite realizar agregaciones por jugador, temporada y tipo de competencia (Regular Season vs Playoffs).

## Limpieza de datos
- Eliminación de valores nulos en minutos
- Corrección de minutos negativos
- Conversión de fechas
- Creación de nombre completo y temporada NBA

## Métricas analizadas
- Promedio de puntos, rebotes, asistencias y totales acumulados
- Métricas normalizadas por 36 minutos
- Total de partidos por temporada

## Análisis 1 – Manu Ginóbili
### Temporada regular vs Playoffs
- Promedios normales
- Promedios por 36 minutos
- Visualizaciones por temporada

## Análisis 2 - Comparacion por posicion (GUARD)
- Comparación del rendimiento de Manu Ginóbili frente al promedio de jugadores guard de la liga.
- Métricas tradicionales y normalizadas por 36 minutos.

## Conclusiones Analisis 1

1. Rendimiento general por temporada

Sus promedios de puntos aumentan rápidamente al inicio de su carrera (2002-2008) alcanzando un pico de ~19.5 puntos por partido en 2007-2008.

Después de la temporada 2007-2008, se nota un declive gradual, especialmente después de 2010-2011, llegando a ~7.5 puntos por partido en 2016-2017.

2. Asistencias

Las asistencias promedio aumentan ligeramente al inicio (2 → 4.5 aprox) y se mantienen relativamente estables entre 3–5 asistencias por partido.

Por minutos (por 36) se observa que en ciertas temporadas tardías sigue siendo un buen pasador, incluso si sus minutos bajan.

3. Rebotes

Sus rebotes por partido son modestos (~2–4.7), pero al normalizar por 36 minutos, vemos que su capacidad reboteadora es más consistente (~4–6 rebotes/36min).

4. Comparación normal vs por 36 minutos

En varias temporadas donde su promedio de puntos baja, el rendimiento por 36 minutos sigue mostrando productividad, lo que indica que aunque jugaba menos, seguía siendo efectivo cuando estaba en cancha.

5. Juegos jugados

Hay fluctuaciones en la cantidad de juegos por temporada (34–80), lo que coincide con lesiones o roles cambiantes en el equipo, afectando sus totales acumulados.

Resumen
Manu Ginóbili fue más productivo entre 2004 y 2011, y las métricas por 36 minutos muestran que incluso en etapas finales de su carrera mantuvo una eficiencia relativa elevada y un aporte integral al juego.

#conclusion Análisis 2
Producción por minuto consistentemente superior

A lo largo de prácticamente toda su carrera, Manu Ginóbili presenta promedios per 36 minutos superiores al guard promedio de la liga en puntos, rebotes y asistencias.

Esto es especialmente claro entre 2004–2011, donde Manu supera al promedio de guards por ~4–7 puntos per36 de forma sostenida.

Pico claro de eficiencia (2006–2011)

Durante este periodo:

Manu alcanza 20–22 puntos per36

El promedio de guards se mantiene alrededor de 15–16 puntos per36

Esto confirma que su mejor etapa no fue solo de volumen, sino de impacto real por minuto.

Playmaking por encima de la media

En asistencias per36:

Manu supera al promedio de guards en casi todas las temporadas

A partir de 2009–2013 alcanza picos de 6–8 asistencias per36

Esto refuerza su perfil de:
guard híbrido: anotador + generador de juego
Longevidad y eficiencia tardía

Incluso en sus últimas temporadas (2014–2018):

Manu mantiene valores per36 muy cercanos o superiores al promedio de la posición

A pesar de la caída natural en minutos y rol

Indicador claro de envejecimiento eficiente, no declive abrupto.