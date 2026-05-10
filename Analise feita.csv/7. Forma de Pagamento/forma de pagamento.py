'''
💳 7. Forma de Pagamento
👉 Pergunta:
•	Qual forma de pagamento é mais utilizada?
👉 O que analisar:
•	Cartão, boleto, etc.

'''
# ============================================
# IMPORTS
# ============================================
import pandas as pd


df_pagamento = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\4. Localização dos Clientes\df_Pagamentos_dos_pedidos_limpeza.csv')

print('\n-Pagamentos dos pedidos:\n',df_pagamento.head(3).to_string())


# ============================================
# 1.Qual forma de pagamento é mais utilizada?
# ============================================

df_forma_de_pagamento = df_pagamento.groupby('tipo de pagamento')['tipo de pagamento'].count()
print('\nQual forma de pagamento é mais utilizada:\n',df_forma_de_pagamento)

df_pagamento_total = df_pagamento.groupby('tipo de pagamento')['valor_pagamento'].sum()
print('\n Total de pagamento:\n',df_pagamento_total)

df_final = pd.concat([df_forma_de_pagamento, df_pagamento_total], axis=1)

print('\n final\n',df_final)

# ============================================
# SALVAR RESULTADOS
# ============================================

df_final.to_csv("df_forma_de_pagamento.csv")