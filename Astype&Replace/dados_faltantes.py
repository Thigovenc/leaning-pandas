#%%
import pandas as pd

#%%

clientes = pd.read_csv("../data/clientes.csv", sep=";")

clientes

#%%
clientes.dropna() #dropa as linhas que tem pelo menos um valor faltante
# %%

clientes.dropna(how="all") #dropa as linhas que tem todos os valores faltantes

# %%
clientes.dropna(how="any") #dropa as linhas que tem pelo menos um valor faltante, mesmo resultado do dropna() sem argumentos
# %%

df = pd.DataFrame({"nome": [None, "Maria", "João"], "idade": [None, 42, 53], "salario": [500, None, 1000]})
df
#dropa as linhas que tem pelo menos um valor faltante
# %%
#df.dropna(how="all") #dropa as linhas que tem todos os valores faltantes
# %%
#df.dropna(how="any") #dropa as linhas que tem pelo menos um valor

# %%
#df.dropna(how= "all", subset=["idade"]) #dropa as linhas que tem valor faltante na coluna "idade"
# %%

df['idade'].fillna(0) #preenche os valores faltantes da coluna "idade" com 0
# %%

df.fillna(0) #preenche os valores faltantes de todas as colunas com 0

# %%
#df = df.fillna(0) #preenche os valores faltantes de todas as colunas com 0 e atribui o resultado a df
#df
# %%
df
# %%
df.fillna({"nome": "Desconecido", "idade": 0, "salario": 0}) #preenche os valores faltantes de cada coluna com um valor diferente
# %%
