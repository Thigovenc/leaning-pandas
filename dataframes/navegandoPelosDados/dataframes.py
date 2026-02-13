# %%

import pandas as pd

df_clientes = pd.read_csv("../../data/clientes.csv", sep=';')
df_clientes

# %%

df_clientes.head(n=10) #Exibe as 10 primeiras linhas

# %%
df_clientes.tail(n=10) #Exibe as 10 últimas linhas
# %%
df_clientes.sample(n=5) #Exibe 5 linhas aleatórias
# %%
df_clientes.info(memory_usage="deep") #Informações gerais sobre o DataFrame
# %%
df_clientes.shape #Número de linhas e colunas
# %%
df_clientes.columns #Nomes das colunas
# %%
df_clientes.index #Índices das linhas
# %%
df_clientes.dtypes #Tipos de dados de cada coluna
# %%
df_clientes.describe() #Estatísticas descritivas das colunas numéricas
# %%
renamed_columns = {"qtdePontos": "qtPontos"}
df = df_clientes.rename(columns=renamed_columns, inplace=False) #Se o INPLACE for TRUE, ele vai modificar o dataFrame original. Se for FALSE, ele vai retornar um novo DataFrame com as modificações.

# %%
df

# %%
colunas = ["idCliente", "qtPontos"]

df[colunas] #Selecionando colunas específicas

# %%

#SELECT * FROM df
df

# %%
#SELECT idCliente, qtPontos FROM df
df[["idCliente", "qtPontos"]]

# %%
#SELECT * FROM df WHERE qtPontos > 5000
df[df["qtPontos"] > 5000]

# %%

#SELECT idCliente, qtPontos FROM df LIMIT 5

df[["idCliente", "qtPontos"]].sample(5)
# %%

df[["idCliente", "DtCriacao", "qtPontos"]].head(5)

# %%

colunas = df.columns.tolist()
colunas.sort()
colunas

df = df[colunas]
df
# %%
