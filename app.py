import streamlit as st
import plotly.express as px
from dataset import df #Importar o DataFrame
from utils import format_number #Importando função
from graficos import grafico_map_estado, grafico_rec_mensal, grafico_rec_estado, grafico_rec_categoria, grafico_rec_vendedores, grafico_vendas_vendedores #Importar o gráfico

st.title("Dashboard de Vendas") #Coloca um título
st.set_page_config(layout='wide') #Deixar um pouco mais larga o espaçamento da página, formato do layout

#Desenvolver filtroa

st.sidebar.title('Filtro de Vendedores')

filtro_vendedor = st.sidebar.multiselect(
    'Vendedores',
    df['Vendedor'].unique()
)#Adicionar o multiselect na sidebar

if filtro_vendedor:
    df = df[df['Vendedor'].isin(filtro_vendedor)]#Se coluna vendedor estiver contida em filtro vendedor

#Criar abas
aba1, aba2, aba3 = st.tabs(['DataSet', 'Receita', 'Vendedores'])
 
with aba1: #Enquanto na aba1
    st.dataframe(df)

with aba2:
    col1, col2 =  st.columns(2) #Criando 2 colunas
    with col1: #Enquanto na coluna 1
        st.metric('Receita Total', format_number(df["Preço"].sum(), 'R$')) #Criar uma métrica com o somatório de 'preço'
        st.plotly_chart(grafico_map_estado, use_container_width=True) #Pegar gráficos do plotly e utiliza a largura do container
        st.plotly_chart(grafico_rec_estado, use_container_width=True)
    with col2:
        st.metric('Quantidade de Vendas', format_number(df.shape[0])) #Criar uma métrica com o total de vendas
        st.plotly_chart(grafico_rec_mensal, use_container_width=True)
        st.plotly_chart(grafico_rec_categoria, use_container_width=True)

with aba3:
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(grafico_rec_vendedores)
    with col2:
        st.plotly_chart(grafico_vendas_vendedores)