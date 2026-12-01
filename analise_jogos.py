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

def cat():
    categorias = df_plot['Categoria'].value_counts()
    plt.figure(figsize=(8, 6))
    plt.gcf().patch.set_facecolor('white')
    cores_pizza = plt.cm.tab20(np.linspace(0, 1, len(categorias)))
    wedges, texts, autotexts = plt.pie(
        categorias,
        labels=categorias.index,
        autopct='%1.1f%%',
        startangle=140,
        colors=cores_pizza,
        pctdistance=0.75,
        wedgeprops=dict(edgecolor='white', linewidth=2)
    )
    for text in texts:
        text.set_fontweight('bold')
        text.set_fontsize(11)
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(10)
    plt.title('Distribuição dos Jogos por Gênero', fontweight='bold', fontsize=12)
    plt.tight_layout()
    plt.savefig('grafico_generos_pizza.png', dpi=300, bbox_inches='tight')
    plt.show()

    top_generos = df_plot['Categoria'].value_counts().head(5)
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor('white')
    cores_generos = ['#FF1E56', '#FF5722', '#FF9800', '#E91E63', '#D500F9']
    bars = ax.bar(
        top_generos.index,
        top_generos.values,
        color=cores_generos[:len(top_generos)],
        edgecolor='black',
        linewidth=1.2,
        width=0.55
    )
    ax.set_title('Top 5 Gêneros com Mais Jogos', fontweight='bold', fontsize=12)
    ax.set_ylabel('Quantidade de Jogos', fontweight='bold')
    ax.set_xlabel('Gênero', fontweight='bold')
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    ax.bar_label(bars, padding=3, fontweight='bold')
    plt.tight_layout()
    plt.savefig('grafico_top_generos.png', dpi=300, bbox_inches='tight')
    plt.show()

    quantidade_generos = df_plot['Categoria'].value_counts()
    cores_conjuntos = plt.cm.tab20(np.linspace(0, 1, len(quantidade_generos)))
    plt.figure(figsize=(10, 6))
    plt.gcf().patch.set_facecolor('white')
    plt.scatter(
        quantidade_generos.index,
        quantidade_generos.values,
        s=quantidade_generos.values * 18,
        color=cores_conjuntos,
        alpha=0.9,
        edgecolors='black',
        linewidth=2
    )
    for genero, valor in quantidade_generos.items():
        plt.annotate(
            f'{valor} jogos',
            (genero, valor),
            textcoords='offset points',
            xytext=(0, 20),
            ha='center',
            fontweight='bold'
        )
    plt.title('Distribuição e Quantidade de Jogos por Gênero', fontweight='bold', fontsize=13)
    plt.xlabel('Gênero', fontweight='bold')
    plt.ylabel('Quantidade de Jogos', fontweight='bold')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig('grafico_conjuntos_generos.png', dpi=300, bbox_inches='tight')
    plt.show()
