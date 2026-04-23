# Dados Semi Estruturados
# Criação de arquivo semi estruturados
# JSON

import pandas as pd

dados_json = {
    "Nome": ["Ana", "Bruno", "Lério", "Pezzolato"],
    "Idade": [16, 18, 17, 18],
    "Cidade": ["São Caetano do Sul", "Vancouver", "Assis - Itália", "São Pedro"],
}

df_json = pd.DataFrame(dados_json)

# lines nn add a numeracao/indicie de nada
df_json.to_json("dados_semi.json", orient="records", lines=False)
