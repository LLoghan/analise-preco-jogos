import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('Preco_Jogos.csv')
df.columns = df.columns.str.strip()

colunas_preco = [
    'Preço Steam',
    'Preço Playstation',
    'Preço Xbox',
    'Preço Nintendo',
    'Preço EpicGames'
]

def limpar_preco(valor):
    if pd.isna(valor):
        return np.nan
    texto = str(valor).strip()
    if 'não disponível' in texto.lower() or texto == '':
        return np.nan
    texto = re.sub(r'\(.*?\)', '', texto)
    texto = texto.replace('R$', '').strip()
    if ',' in texto and '.' in texto:
        texto = texto.replace('.', '').replace(',', '.')
    elif ',' in texto:
        texto = texto.replace(',', '.')
    try:
        return float(texto)
    except ValueError:
        return np.nan

for col in colunas_preco:
    df[col] = df[col].apply(limpar_preco)

mapa_nomes = {
    'Preço Steam': 'Steam',
    'Preço Playstation': 'PlayStation',
    'Preço Xbox': 'Xbox',
    'Preço Nintendo': 'Nintendo',
    'Preço EpicGames': 'Epic Games'
}

df_plot = df.rename(columns=mapa_nomes)
plataformas = list(mapa_nomes.values())
