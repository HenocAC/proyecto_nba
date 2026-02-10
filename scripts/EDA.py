import pandas as pd

#Carga de datos
df = pd.read_csv("../data/PlayerStatistics.csv", low_memory = False)
players = pd.read_csv("../data/Players.csv", low_memory = False)
#Exploracion de datos
df.dtypes
df.isna().sum()
df[['points', 'numMinutes']].describe()
df.duplicated().sum()
players.dtypes
players.isna().sum()
players.duplicated().sum()
