import pandas as pd
from scipy.stats import skew

df = pd.read_csv('Vendas_empresas.csv')



""" assimetria_custo_op = df["custo_operacional"].skew()  # Calcula o coeficiente de assimetria da coluna
assimetria_coluna_tempo_atd = df["tempo_atendimento"].skew()

print("Coef. de assimetria - custo operacional: ", assimetria_custo_op) 
print("Coef. de assimetria - tempo de atendimento: ",assimetria_coluna_tempo_atd)  """

assimetria_custo_op = df["custo_operacional"].skew()  
valor_curtose = df['custo_operacional'].kurtosis()

print("Coef. de assimetria - custo operacional: ", assimetria_custo_op)
print(valor_curtose)