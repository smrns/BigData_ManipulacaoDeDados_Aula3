import pandas as pd
import os
import numpy as np

os.system('cls')

df_planilha_custos = pd.read_csv('planilha_de_custos.csv')
print(df_planilha_custos.head())

#Criando uma nova coluna no arquivo csv
df_planilha_custos['Custo Total (R$)'] = (
    df_planilha_custos['Preco de Compra (R$)'] + 
    (df_planilha_custos['Preco de Compra (R$)'] * df_planilha_custos['Imposto (%)'] / 100) +
    df_planilha_custos['Frete (R$)'] +
    df_planilha_custos['Taxa Operacional (R$)']
)

print(df_planilha_custos)
print(df_planilha_custos[['Produto', 'Custo Total (R$)']].head(10))

# ------------------------------------------------------------------------------------------------

# Uso da biblioteca numpy

array_custo_total = np.array(df_planilha_custos['Custo Total (R$)'])
print(array_custo_total)


print(30 * '-')
print('\n Medidas de tendencia central')
media = np.mean(array_custo_total)
print(f'\n Média dos Custos: {media:.2f}')

mediana = np.median(array_custo_total)
print(f'\n Mediana dos Custos: {mediana:.2f}')
print(30 * '-')
# ------------------------------------------------------------------------------------------------

# quartis

q1 = np.quantile(array_custo_total, 0.25) 
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print('\n Medidas de posição')
print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')
print(30 * '-')