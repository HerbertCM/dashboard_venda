import json
import pandas as pd

#Realizar a leitura dos dados do formato json
file = open('dados/vendas.json')
data = json.load(file)

#Transformar o DataFrame
df = pd.DataFrame.from_dict(data) #Se basear em dicionário, já que json vem nesse formato

df['Data da Compra'] = pd.to_datetime(df['Data da Compra'], format='%d/%m/%Y') #Mudar o tipo da coluna, informando o formato, dia mes ano