import pandas as pd
import numpy as np
from scipy.stats import skew

df = pd.read_csv('Vendas_empresas.csv')

#print(df)

#calculo curtose de três colunas

curtose_vendas_diarias = df['vendas_diarias'].kurtosis()
curtose_custo_operacional = df['custo_operacional'].kurtosis()
curtose_tempo_atd = df['tempo_atendimento'].kurtosis()

print("Curtose - Venda Diárias: ", curtose_vendas_diarias )
print("Curtose - Custo Operacional: ", curtose_custo_operacional )
print("Curtose - Tempo de atendimento: ", curtose_tempo_atd )

#calculo media, mediana e assimetria e distancia

#média
media_vendas = df["vendas_diarias"].mean()
media_custo = df["custo_operacional"].mean()
media_tempo = df["tempo_atendimento"].mean()

#assimetria
assimetria_vendas_dia = df["vendas_diarias"].skew()
assimetria_custo_op = df["custo_operacional"].skew()
assimetria_coluna_tempo_atd = df["tempo_atendimento"].skew()

#variância - para calculo de distancia

variancia_vendas_dia = df["vendas_diarias"].var(ddof=1)
variancia_custo_op = df["custo_operacional"].var(ddof=1)
variancia_coluna_tempo_atd = df["tempo_atendimento"].var(ddof=1)

#distancia
distancia_vendas = ((variancia_vendas_dia/media_vendas)*100)
distancia_custo_op = ((variancia_custo_op/media_custo)*100)
distancia_tempo_atd = ((variancia_coluna_tempo_atd/media_tempo)*100)

#mediana

mediana_vendas = df["vendas_diarias"].median()
mediana_custo = df["custo_operacional"].median()
mediana_tempo = df["tempo_atendimento"].median()

#prints

print("Dados das vendas diárias")
print("Média: ", media_vendas)
print("Mediana: ", mediana_vendas)
print("Assimetria: ",assimetria_vendas_dia)
print("Distância (%): ", distancia_vendas )

print("Dados dos Custos Operacionais")
print("Média: ", media_custo)
print("Mediana: ", mediana_custo)
print("Assimetria: ",assimetria_custo_op)
print("Distância (%): ", distancia_custo_op )

print("Dados do tempo de atendimento")
print("Média: ", media_tempo)
print("Mediana: ", mediana_tempo)
print("Assimetria: ",assimetria_coluna_tempo_atd)
print("Distância (%): ", distancia_tempo_atd )

