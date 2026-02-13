# %%
import pandas as pd

df = pd.read_csv("../data/transacoes.csv", sep=';')

df.sample(10)
# %%
df.head(10)

# %%

pontos= [10, 1, 1, 1, 40, 50 , 100, 130, 30, 25, 50]

valores_50_mais = []
filtro = []

for ponto in pontos:
    filtro.append(ponto >= 50)

valores_50_mais
filtro
# %%    

resultado = []
for i in range(len(pontos)):
    if filtro[i]:
        resultado.append(pontos[i])

resultado

# %%

brinquedo = pd.DataFrame({
    'nome': ['Carrinho', 'Boneca', 'Quebra-cabeça', 'Bola', 'Video Game', 'Drone'],
    'preco': [50, 30, 20, 15, 2000, 500],
    'idade_minima': [3, 3, 5, 1, 12, 14]
})

brinquedo
# %%
brinquedo["preco"]
# %%
filtro = brinquedo["preco"] >= 50
type(filtro)
filtro
# %%

brinquedo[filtro]
# %%

filtro_composto = (brinquedo["preco"] >= 50) & (brinquedo["idade_minima"] >= 10)
brinquedo[filtro_composto]

# %%
