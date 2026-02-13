# %%
import pandas as pd

clientes = pd.read_csv("../data/clientes.csv", sep=';')
clientes.head()

# %%

filtro = clientes["qtdePontos"] == 0

clientes_0 = clientes[filtro]
clientes_0["flag_1"] = 1

clientes_0
# %%
 
A = [1,2]
B = A

print(A)
print(B)

B.append("teste")

print("A: ", A)
print("B: ", B)
# %%