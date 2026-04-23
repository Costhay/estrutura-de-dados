import pandas as pd

df_excel = pd.read_excel('tipos_de_dados/dados_estruturados.xlsx', sheet_name=["Planilha Estruturada"])

print(df_excel)