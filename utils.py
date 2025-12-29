from datetime import time
from dataset import df
import pandas as pd
import streamlit as st
def format_number(value, prefix = ''):
    while True:
        if value < 1000:
            return f'{prefix} {value:.2f}'
        if value >= 1000 and value < 1000000:
            value = value / 1000
            return f'{prefix} {value:.2f} mil'
        value = value / 1000000
        return f'{prefix} {value:.2f} milhões'
#Função criada para formatar números

#Criar dataframe de receita por Estado
df_rec_estado = df.groupby('Local da compra')[['Preço']].sum()
df_rec_estado = df.drop_duplicates(subset='Local da compra')[['Local da compra', 'lat', 'lon']].merge(df_rec_estado, left_on='Local da compra', right_index=True).sort_values('Preço', ascending=False)#Eliminar duplicatas em local da compra, uni as colunas com merge, coloca em osdem decrescente

#Criar dataframe de receita mensal
df_rec_mensal = df.set_index('Data da Compra').groupby(pd.Grouper(freq='M'))['Preço'].sum().reset_index() #Tornar a data da compra o index, agrupa pelo mês e faz um somatório pelo mes e devolve o index
df_rec_mensal['Ano'] = df_rec_mensal['Data da Compra'].dt.year #Cria a coluna ano, vai pegar o date dime da data da compra e pegar o ano
df_rec_mensal['Mes'] = df_rec_mensal['Data da Compra'].dt.month_name() #Pegar o nome do mês

#Criar dataframe de receita por categoria
df_rec_categoria = df.groupby('Categoria do Produto')[['Preço']].sum().sort_values('Preço', ascending=False) #Agrupar por categoria do produto, somar o preço e colocar em ordem decrescente

#Criar dataframe de vendedores
df_vendedores = pd.DataFrame(df.groupby('Vendedor')['Preço'].agg(['sum', 'count']))#Faz um somatório e uma contagem

#Função para converter arquivo csv
@st.cache_data #Quando a conversão ocorre muitas vezes
def convert_csv(df):
    return df.to_csv(index=False).encode('utf-8')

def mensagem_sucesso():
    st.toast(
        'Arquivo baixado com sucesso', 
        icon='✅'
        )