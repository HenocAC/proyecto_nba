import pandas as pd
import matplotlib.pyplot as plt

#Carga de datos
df = pd.read_csv("../data/PlayerStatistics.csv", low_memory = False)
players = pd.read_csv("../data/Players.csv", low_memory = False)

#Limpieza de datos
df=df.dropna(subset = ['numMinutes']).copy()
mask = df['numMinutes'] < 0 
df.loc[mask, 'numMinutes'] = df.loc[mask, 'numMinutes'].abs() #transforma solo los negativos a positivos
df['gameDateTimeEst'] = pd.to_datetime(df['gameDateTimeEst'], format = 'ISO8601', utc = True) #transforma a datetime
df['full_name'] = (
    df['firstName'] + ' ' + df['lastName']
) #columna nombre completo
#columna season
df['season'] = df['gameDateTimeEst'].apply(
    lambda x: f"{x.year}-{x.year+1}" if x.month>=10 else f"{x.year-1}-{x.year}"
)
#DF principales, por temporada regular, playoffs, manu
regular= df[df['gameType'] == 'Regular Season']
df_manu_regular = regular[regular['full_name'] == 'Manu Ginobili'].copy()
playoffs = df[df['gameType'] =='Playoffs']
df_manu_playoffs = playoffs[playoffs['full_name'] == 'Manu Ginobili'].copy()
# DF temporadas que incluyan a Manu
manu_seasons = (
    regular[regular['full_name'] == 'Manu Ginobili']['season']
    .unique()
)
regular_era = regular[regular['season'].isin(manu_seasons)]
#Union de tabla Players(por posicion) y el df principal(temporadas que incluyan a manu)
regular_era = regular_era.merge(
    players[['personId', 'guard']],
    on='personId',
    how='left'
)

guards_era = regular_era[regular_era['guard'] == 1].copy() #Filtro por posicion

def agg_stats_per_game(df):
    return (
        df
        .groupby(['season', 'full_name', 'gameId'], as_index=False)
        .agg(
            points=('points', 'sum'),
            assists=('assists', 'sum'),
            rebounds=('reboundsTotal', 'sum'),
            minutes=('numMinutes', 'sum')
        )
    )
def add_per36(df):
    df = df[df['minutes'] > 0].copy()

    for col in ['points', 'assists', 'rebounds']:
        df[f'{col}_per36'] = df[col] / df['minutes'] * 36

    return df

def season_summary(df):
    return (
        df
        .groupby(['season', 'full_name'])
        .agg(
            avg_points=('points', 'mean'),
            total_points=('points', 'sum'),

            avg_assists=('assists', 'mean'),
            total_assists=('assists', 'sum'),

            avg_rebounds=('rebounds', 'mean'),
            total_rebounds=('rebounds', 'sum'),

            avg_points_per36=('points_per36', 'mean'),
            avg_assists_per36=('assists_per36', 'mean'),
            avg_rebounds_per36=('rebounds_per36', 'mean'),

            games_played=('points', 'count'),
            num_minutes=('minutes', 'mean')
        )
        .reset_index()
    )

#estadisticas por posicion
# ---- RESUMEN FINAL SG (NORMAL + PER 36) ----
sg_stats_regular = season_summary(
    add_per36(
        agg_stats_per_game(guards_era)
    )
)
#Filtro de minutos mayor a 20
sg_stats_regular = sg_stats_regular[
    sg_stats_regular['num_minutes'] >= 20
].copy()


sg_stats_regular.to_csv(
    '../outputs/sg_stats_regular_final.csv',
    index=False
)



#Estadisticas de Manu temporada regular
manu_stats_regular = season_summary(
    add_per36(
        agg_stats_per_game(df_manu_regular)
    )
)


manu_stats_regular.to_csv(
    '../outputs/manu_stats_regular_final.csv',
    index=False
)

#Promedio de la liga por posicion (SG)
guards_avg = (
    sg_stats_regular
    .groupby('season', as_index=False)
    .agg(
        avg_points_per36=('avg_points_per36', 'mean'),
        avg_assists_per36=('avg_assists_per36', 'mean'),
        avg_rebounds_per36=('avg_rebounds_per36', 'mean'),

        avg_points=('avg_points', 'mean'),
        avg_assists=('avg_assists', 'mean'),
        avg_rebounds=('avg_rebounds', 'mean')
    )
)
#Comparacion de Manu vs SGs
comparison = manu_stats_regular.merge(
    guards_avg,
    on='season',
    suffixes=('_manu', '_guards')
)


comparison.to_csv(
    '../outputs/comparison_final.csv',
    index=False
)

#Estadisticas de Manu playoffs
manu_stats_playoffs = season_summary(
    add_per36(
        agg_stats_per_game(df_manu_playoffs)
    )
)


manu_stats_playoffs.to_csv(
    '../outputs/manu_stats_playoffs_final.csv',
    index=False
)


#Graficas Finales 

#puntos temporada regular
plt.figure()
plt.plot(manu_stats_regular['season'], manu_stats_regular['avg_points'], marker='o')
plt.title('Promedio de puntos - Temporada regular - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Puntos por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_points_regular.png', dpi=300)
#plt.show()

#rebotes temporada regular
plt.figure()
plt.plot(manu_stats_regular['season'], manu_stats_regular['avg_rebounds'], marker='o')
plt.title('Promedio de rebotes - Temporada regular - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Rebotes por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_rebounds_regular.png', dpi=300)
#plt.show()

#asistencias temporada regular
plt.figure()
plt.plot(manu_stats_regular['season'], manu_stats_regular['avg_assists'], marker='o')
plt.title('Promedio de asistencias - Temporada regular - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Asistencias por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_assists_regular.png', dpi=300)
#plt.show()

#puntos playoffs
plt.figure()
plt.plot(manu_stats_playoffs['season'], manu_stats_playoffs['avg_points'], marker='o')
plt.title('Promedio de puntos - Playoffs - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Puntos por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_points_playoffs.png', dpi=300)
#plt.show()

#rebotes playoffs
plt.figure()
plt.plot(manu_stats_playoffs['season'], manu_stats_playoffs['avg_rebounds'], marker='o')
plt.title('Promedio de rebotes - Playoffs - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Rebotes por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_rebounds_playoffs.png', dpi=300)
#plt.show()

#asistencias playoffs
plt.figure()
plt.plot(manu_stats_playoffs['season'], manu_stats_playoffs['avg_assists'], marker='o')
plt.title('Promedio de asistencias - Playoffs - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Asistencias por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_assists_playoffs.png', dpi=300)
#plt.show()

#puntos por 36 temporada regular
plt.figure()
plt.plot(manu_stats_regular['season'], manu_stats_regular['avg_points_per36'], marker='o')
plt.title('Promedio de puntos - Temporada regular - 36- Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Puntos por partido 36')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_points_regular36.png', dpi=300)
#plt.show()

#rebotes por 36 temporada regular
plt.figure()
plt.plot(manu_stats_regular['season'], manu_stats_regular['avg_rebounds_per36'], marker='o')
plt.title('Promedio de rebotes - Temporada regular - 36 - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Rebotes por partido 36')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_rebounds_regular36.png', dpi=300)
#plt.show()

#asistencias por 36 temporada regular
plt.figure()
plt.plot(manu_stats_regular['season'], manu_stats_regular['avg_assists_per36'], marker='o')
plt.title('Promedio de asistencias - Temporada regular - 36 - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Asistencias por partido 36')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_asissts_regular36.png', dpi=300)
#plt.show()


#puntos playoffs por 36 
plt.figure()
plt.plot(manu_stats_playoffs['season'], manu_stats_playoffs['avg_points_per36'], marker='o')
plt.title('Promedio de puntos - Playoffs - 36 - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Puntos por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_points_playoffs36.png', dpi=300)
#plt.show()


#rebotes playoffs por 36
plt.figure()
plt.plot(manu_stats_playoffs['season'], manu_stats_playoffs['avg_rebounds_per36'], marker='o')
plt.title('Promedio de rebotes - Playoffs - 36 - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Rebotes por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_rebounds_playoffs36.png', dpi=300)
#plt.show()

#asistencias playoffs por 36
plt.figure()
plt.plot(manu_stats_playoffs['season'], manu_stats_playoffs['avg_assists_per36'], marker='o')
plt.title('Promedio de asistencias - Playoffs - 36 - Manu Ginóbili')
plt.xlabel('Temporada')
plt.ylabel('Asistencias por partido')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../visuals/avg_asists_playoffs36.png', dpi=300)
#plt.show()



