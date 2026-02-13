# %%

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('../data/clientes.csv', sep=';')
df.info()

# %%
df
# %%

df['qtdePontos'] 
# %%
df['pontos_100'] = df['qtdePontos'] +100
# %%

nova_coluna = []
for i in df['qtdePontos']:
    nova_coluna.append(i + 100)

nova_coluna
# %%

df.head()
# %%
df["pontos_100"] = df['qtdePontos'] +100

# %%
df.head()

# %%
df["emailTwitch"] = df["flEmail"] + df["flTwitch"]

# %%
df.head()
# %%

df["flEmail"] * df["flTwitch"]
# %%
df["qtdeSocial"] = df["flBlueSky"] + df["flInstagram"] + df["flYouTube"] + df["flTwitch"] + df["flEmail"]
df
# %%
df["todas_social"] = df["flBlueSky"] * df["flInstagram"] * df["flYouTube"] * df["flTwitch"] * df["flEmail"]
df
# %%

df["qtdePontos"].describe()
# %%
np.log(df["qtdePontos"])
# %%
df["log_pontos"] = np.log(df["qtdePontos"]+1) # Adiciona 1 para evitar log(0)
df["log_pontos"].describe()
# %%
plt.hist(df["qtdePontos"], bins=20)
plt.grid(True)
plt.show()

# %%
plt.hist(df["log_pontos"], bins=20)
plt.grid(True)
plt.show()
# %%
