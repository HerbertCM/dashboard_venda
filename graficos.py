import plotly.express as px
from utils import df_rec_estado, df_rec_mensal, df_rec_categoria, df_vendedores

#Criar gráficos de mapa
grafico_map_estado = px.scatter_geo(
    df_rec_estado,
    lat ='lat',
    lon ='lon',
    scope = 'south america',
    size = 'Preço',
    template = 'seaborn',
    hover_name = 'Local da compra', #Quando passar o mouse
    hover_data = {'lat': False, 'lon': False},
    title = 'Receita por Estado'
)

#Criar gráfico de receita mensal
grafico_rec_mensal = px.line(
    df_rec_mensal,
    x = 'Mes',
    y = 'Preço',
    markers=True, #para ter marcadores
    range_y=(0, df_rec_mensal.max()),
    color = 'Ano', #Define a legenda, colocando a cor por ano
    line_dash='Ano',
    title='Receita Mensal'
)

grafico_rec_mensal.update_layout(yaxis_title = 'Receita') #Mudar o nome do eixo y de preço para receita

#Criar gráfico de local da compra pelo preço
grafico_rec_estado = px.bar(
    df_rec_estado.head(7), #Pegar os 7 primeiros registros, tail são os ultimos
    x = 'Local da compra',
    y = 'Preço',
    text_auto=True,
    title='Top Receita por Estados'
)

grafico_rec_estado.update_layout(yaxis_title = 'Receita')

#Criar gráfico de receita por categoria
grafico_rec_categoria = px.bar(
    df_rec_categoria.head(7),
    text_auto=True,
    title='Top 7 Categorias com Maior Receita'
)

grafico_rec_categoria.update_layout(yaxis_title = 'Receita')

#Criar gráfico de Receita por vendedores
grafico_rec_vendedores = px.bar(
    df_vendedores[['sum']].sort_values('sum', ascending=False).head(7),
    x = 'sum',
    y = df_vendedores[['sum']].sort_values('sum', ascending=False).head(7).index, #Pegar o index do sum, os nomes
    text_auto=True,
    title='Top 7 vendedores por Receita'
)

#Criar gráfico de Vendas dos vendedores
grafico_vendas_vendedores = px.bar(
    df_vendedores[['count']].sort_values('count', ascending=False).head(7),
    x = 'count',
    y = df_vendedores[['count']].sort_values('count', ascending=False).head(7).index,
    text_auto=True,
    title='Top 7 Vendedores por Venda'
)
