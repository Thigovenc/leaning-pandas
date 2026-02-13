#%%

import pandas as pd

clientes = pd.read_csv('../data/clientes.csv', sep=';')

clientes
# %%
clientes["qtdePontos"].sort_values()

# %%
clientes["qtdePontos"].sort_values(ascending=False)
# %%
top_5 = clientes.sort_values(by="qtdePontos", ascending=False).head(5)["idCliente"]
type(top_5)
# %%


pessoas = pd.DataFrame({
    "nome": ["João", "Maria", "Pedro", "Ana", "Carlos"],
    "idade": [20, 30, 40, 50, 60],
    "salario": [5044, 3064, 5044 , 10000, 2000]
})

pessoas
# %%
pessoas.sort_values(by=["salario","idade"], ascending=False) # Ordena primeiro por salário e depois por idade, ambos em ordem decrescente
# %%
