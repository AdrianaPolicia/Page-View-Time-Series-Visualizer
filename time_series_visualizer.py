import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=['date']) # diz que a coluna date vai ser usada como índice e converte seus dados para o formato de data

# Clean data
df = df[(df.value > df.value.quantile(0.025)) & (df.value < df.value.quantile(0.975))] #remove os valores muito fora da curva (os 2,5% menores e os 2,5% maiores) para deixar os gráficos mais limpos


def draw_line_plot():
    # Draw line plot
    fig = df.plot.line(figsize=(15,5), color='red', legend=False); # "figsize" determina o tamanho da imagem, "color" determina a cor da linha, "legend=false" tira a legenda
    plt.title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019'); #determina o título do gráfico
    plt.xlabel('Date'); # dá o nome do eixo X
    plt.xticks(rotation = 0) # deixa os números do eixo X em pé 
    plt.ylabel('Page Views'); # dá o nome do eixo Y

    fig = fig.figure # transforma em uma "figura" do matplotlib

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

draw_line_plot(); 

def draw_bar_plot():

    # Copy and modify data for monthly bar plot
    df_bar = df.copy() # copia os dados
    df_bar['year'] = df.index.year # pega só o ano da data
    df_bar['month'] = df.index.month_name() # pega só o nome do mes da data

    # agrupando e organizando o df
    df_bar_group = df_bar.groupby(['year', 'month'])['value'].mean() # justa os dados por mês e ano; e tira a média de acessos daquele ano/mês
    df_bar_group = df_bar_group.unstack(level='month') # transforma mês em colunas
    df_bar_group = df_bar_group[['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']] # reorganiza os meses na ordem certa

    # Draw bar plot
    fig = df_bar_group.plot.bar(figsize=(7,7)).figure # cria o gráfico de barras
    plt.xlabel('Years'); # dá o nome do eixo X
    plt.ylabel('Average Page Views'); # dá o nome do eixo Y
    plt.legend(title='Months'); # dá o título para a legenda


    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig
draw_bar_plot(); 

def draw_box_plot():

    # Prepare data for box plots (this part is done!)
    df_box = df.copy() # copia os dados 
    df_box.reset_index(inplace=True) # transforma o índice (date) em coluna normal
    df_box['year'] = [d.year for d in df_box.date] # pega o ano de cada data
    df_box['month'] = [d.strftime('%b') for d in df_box.date] # pega o mês abreviado 

    mon_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'] # determina a ordem correta dos meses

    # Draw box plots (using Seaborn)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 5))  # cria uma figura com 2 gráficos lado a lado
    # faz um gráfico de caixa; x='year' separa por ano; y='value' mostra acessos
    ax1 = sns.boxplot(data=df_box, x='year', y='value', ax=ax1)
    # outro gráfico de caixa, agora separado por mês
    ax2 = sns.boxplot(data=df_box, x='month', y='value', ax=ax2, order=mon_order)

    # Personalizando textos
    ax1.set_ylabel('Page Views')
    ax1.set_xlabel('Year')
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax2.set_ylabel('Page Views')
    ax2.set_xlabel('Month')
    ax2.set_title('Month-wise Box Plot (Seasonality)')

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig

draw_box_plot(); 