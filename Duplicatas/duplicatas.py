#%%
import pandas as pd

#%%

df = pd.DataFrame({"nome": ["Maria", "João", "Maria", "Pedro"], "sobrenome": ["Silva", "Santos", "Silva", "Oliveira"]})

df

#%%
df.duplicated()
# %%
df.drop_duplicates() #remove as linhas duplicadas
# %%

df.drop_duplicates(keep="last") #remove as linhas duplicadas, mantendo a última ocorrência
# %%

#Atividade

import pandas as pd

transacoes = pd.read_csv("../data/transacoes.csv", sep=";")
transacoes
# %%
transacoes["DtCriacao"] = pd.to_datetime(transacoes["DtCriacao"], dayfirst=True)
# %%
transacoes.info()
# %%
transacoes = transacoes.sort_values("DtCriacao", inplace=False)

# %%
transacoes
# %%

transacoes["datasDia"]= transacoes["DtCriacao"].dt.date
transacoes

# %%
transacoes.drop_duplicates(subset=["IdCliente", "datasDia"], keep="first")

# %%
