# Importa a biblioteca pandas para manipulação de dados, especialmente leitura de arquivos CSV
import pandas as pd
# Importa matplotlib.pyplot para criação de gráficos e visualizações
import matplotlib.pyplot as plt
# Importa linregress do scipy.stats para calcular regressão linear
from scipy.stats import linregress
# Importa numpy para operações numéricas, como criação de arrays de anos
import numpy as np

def draw_plot():
    # Passo 1: Carregar os dados do arquivo CSV
    # Lê o arquivo 'epa-sea-level.csv' usando pandas, que contém dados históricos de nível do mar
    # O DataFrame resultante terá colunas como 'Year' e 'CSIRO Adjusted Sea Level'
    df = pd.read_csv('epa-sea-level.csv')

    # Passo 2: Criar o gráfico de dispersão
    # Plota os pontos de dados: anos no eixo X e níveis do mar (em polegadas) no eixo Y
    # Isso mostra a variação histórica dos níveis do mar ao longo do tempo
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Passo 3: Calcular e plotar a primeira linha de melhor ajuste
    # Usa regressão linear em todos os dados históricos para prever a tendência futura
    # Calcula a inclinação (slope) e intercepto da linha de regressão
    slope, intercept, r, p, se = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    # Cria um array de anos de 1880 a 2050 para estender a linha de regressão
    years_extended = np.arange(1880, 2051)
    # Calcula os valores da linha de regressão para os anos estendidos
    line = slope * years_extended + intercept
    # Plota a linha em vermelho, representando a primeira projeção
    plt.plot(years_extended, line, color='red', label='Primeira linha de melhor ajuste (todos os dados)')

    # Passo 4: Calcular e plotar a segunda linha de melhor ajuste
    # Filtra os dados para incluir apenas anos a partir de 2000, focando em tendências recentes
    df_recent = df[df['Year'] >= 2000]
    # Calcula a regressão linear apenas para os dados recentes
    slope2, intercept2, r2, p2, se2 = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    # Cria um array de anos de 2000 a 2050 para a segunda linha
    years_extended2 = np.arange(2000, 2051)
    # Calcula os valores da segunda linha de regressão
    line2 = slope2 * years_extended2 + intercept2
    # Plota a linha em verde, representando a segunda projeção baseada em dados recentes
    plt.plot(years_extended2, line2, color='green', label='Segunda linha de melhor ajuste (a partir de 2000)')

    # Passo 5: Adicionar rótulos, título e configurações visuais
    # Define o rótulo do eixo X como 'Year' (Ano)
    plt.xlabel('Year')
    # Define o rótulo do eixo Y como 'Sea Level (inches)' (Nível do Mar em polegadas)
    plt.ylabel('Sea Level (inches)')
    # Define o título do gráfico como 'Rise in Sea Level' (Aumento do Nível do Mar)
    plt.title('Rise in Sea Level')
    # Configura os ticks do eixo X para mostrar anos específicos
    plt.xticks([1850, 1875, 1900, 1925, 1950, 1975, 2000, 2025, 2050, 2075])
    # Adiciona uma legenda para distinguir as linhas de regressão
    plt.legend()

    # Passo 6: Salvar o gráfico e retornar para testes
    # Salva o gráfico como uma imagem PNG chamada 'sea_level_plot.png'
    plt.savefig('sea_level_plot.png')
    # Retorna o objeto de eixos do gráfico para que os testes possam verificá-lo
    return plt.gca()