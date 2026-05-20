import pandas as pd
import os 
import numpy as np



df_planilha_moveis = pd.read_csv('planilha_moveis.csv')
#print(df_planilha_moveis.head())

df_planilha_moveis['Total Arrecadado'] = (
    df_planilha_moveis['Preco'] * df_planilha_moveis['Vendidos']
)

array_moveis = np.array(df_planilha_moveis['Total Arrecadado'])
print(array_moveis)


print('\n--- ANÁLISE ESTATÍSTICA DE VENDAS ---')
q1 = np.quantile(array_moveis, 0.25)
menor_valor = np.min(array_moveis)
print(f'1. Faixa dos menores valores: De R$ {menor_valor:.2f} até R$ {q1:.2f} (25% dos produtos mais baratos)')

mediana = np.median(array_moveis)
print(f'2. Padrão central das vendas (Mediana): R$ {mediana:.2f}')

q3 = np.quantile(array_moveis, 0.75)
maior_valor = np.max(array_moveis)
print(f'3. Produtos com maior representatividade financeira: A partir de R$ {q3:.2f} (indo até R$ {maior_valor:.2f})')