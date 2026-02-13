# %%

import pandas as pd

df = pd.read_csv("../data/clientes.csv", sep=";")

# %%
df["qtdePontos"].astype(float).astype(str).str.replace(".", ",")
# %%

pd.to_datetime(df["DtCriacao"])
df["DtCriacao"] = pd.to_datetime(df["DtCriacao"], dayfirst=True)
# %%
df["qtdePontos"] #Para substituir de fato a coluna, e necessario atribuir o resultado a ela mesma
df["qtdePontos"] = df["qtdePontos"].astype(float).astype(str).str.replace(".", ",")
# %%

df["DtCriacao"].dt.year

# %%
df["DtCriacao"].dt.month

# %%
