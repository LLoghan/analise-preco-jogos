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

def jogo_espec():
    df_plot[plataformas] = df_plot[plataformas].replace('Não disponível', np.nan)
    jogo = input("Digite o nome do jogo: ")
    procura = df_plot[df_plot['Jogo'] == jogo]
    while procura.empty:
        jogo = input("Jogo não encontrado. Digite novamente: ")
        procura = df_plot[df_plot['Jogo'] == jogo]

    precos = procura[plataformas].iloc[0].dropna()

    fig, graf = plt.subplots(figsize=(14, 6))
    barras = graf.bar(
        precos.index,
        precos.values,
        color=['#FF1E56', '#FF5722', '#FF9800', '#E91E63', '#D500F9'],
        edgecolor='black'
    )
    graf.set_title(f'Comparação de preços de jogo único: {jogo}', fontsize=12, fontweight='bold')
    graf.set_xlabel('Plataformas')
    graf.set_ylabel('Preço (R$)')
    graf.grid(axis='y', linestyle='--', alpha=0.5)
    graf.bar_label(barras, fmt='%.2f', padding=2)
    plt.tight_layout()
    nome_arquivo = re.sub(r'[\\/*?:"<>|]', '_', jogo)
    plt.savefig(f'grafico_{nome_arquivo}.png', dpi=300, bbox_inches='tight')
    plt.show()
