# Dados Estruturados
# Criação de arquivos estruturados
# pip install pandas
# pip install openpyxl

import pandas as pd

# Estrutura de dicionario
dados_planilha = {
    "Nome": ["Ana", "Bruno", "Lério", "Pezzolato"],
    "Idade": [16, 18, 17, 18],
    "Cidade": ["São Caetano do Sul", "Vancouver", "Assis - Itália", "São Pedro"],
}

# DataFrame é uma estrutura bi dimensional
df_planilha = pd.DataFrame(dados_planilha)

# Salvar em excel
with pd.ExcelWriter("dados_estruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=False)
