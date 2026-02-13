# %%

import pandas as pd

df = pd.read_html("https://www.fdic.gov/bank/individual/failed/banklist.html")[0]
df
# %%
df_bancos_falidos =  df
df_bancos_falidos.to_csv("bancos_falidos.csv", index=False, sep=";")
df_bancos_falidos
# %%
  