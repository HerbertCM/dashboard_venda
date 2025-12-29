import streamlit as st
from dataset import df
from utils import convert_csv, mensagem_sucesso

st.title("DataSet de Vendas")

with st.expander("Colunas"): #Janela que expande
    colunas = st.multiselect(
        "Selecione as Colunas",
        list(df.columns),
        list(df.columns)
        )
st.sidebar.title('Filtros')
with st.sidebar.expander('Categoria do Produto'):
    categorias = st.multiselect(
        "Selecione as Categorias",
        df["Categoria do Produto"].unique(),
        df["Categoria do Produto"].unique()         
        )
with st.sidebar.expander('Preço do Produto'):
    preco = st.slider( #Janela que desliza o valor
        'Selecione o Preço',
        0, 5000,
        (0, 5000)
        )
with st.sidebar.expander('Data da Compra'):
    data_compra = st.date_input(#inputar uma data
        'Selecione a data',
        (df['Data da Compra'].min(),
        df['Data da Compra'].max()) #Abre e fecha parenteses porque está dentro de uma tupla
    )

#Filtrar com Pandas
query = ''' 
    `Categoria do Produto` in @categorias and \
    @preco[0] <= Preço <= @preco[1] and \
    @data_compra[0] <= `Data da Compra` <= @data_compra[1]
'''#Valores não numéricos precisam de crase
filtro_dados = df.query(query) #Passando o query
filtro_dados = filtro_dados[colunas] #Passando as colunas

st.dataframe(filtro_dados)

st.markdown(f'A tabela possui :blue[{filtro_dados.shape[0]}] Linhas e :blue[{filtro_dados.shape[1]}] Colunas')

st.markdown('Escreva o nome do arquivo')

col1, col2 = st.columns(2)
with col1:
    nome_arquivo = st.text_input(
        'Nome do Arquivo',
        label_visibility = 'collapsed'
    )
    nome_arquivo += '.csv' #Ficar no formato

with col2:
    st.download_button(
        'Baixar arquivo',
        data=convert_csv(filtro_dados),
        file_name=nome_arquivo,
        mime='text/csv',
        on_click=mensagem_sucesso
    )
