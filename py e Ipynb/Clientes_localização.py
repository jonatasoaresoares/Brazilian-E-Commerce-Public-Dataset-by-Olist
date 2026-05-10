'''
📍 4. Localização dos Clientes
👉 Pergunta:
•	Quais estados ou cidades compram mais?
👉 O que analisar:

'''
import pandas as pd

df_localizacao_limpeza = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\4. Localização dos Clientes\Nova pasta\-Localização.csv')
#print('\nlocalizacao:\n',df_localizacao_limpaza.head(3).to_string())

df_cliente_limpeza = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\4. Localização dos Clientes\Nova pasta\Clientes.csv')
#print('\ncliente:\n',df_cliente_limpeza.head(3).to_string())

df_pedido_limpeza = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\1.Analise de Venda\-Pedidos_limpo.csv')
print('\nPedido:\n',df_pedido_limpeza.head(3).to_string())

df_Pagamentos_dos_pedidos_limpeza = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\4. Localização dos Clientes\Nova pasta\-Pagamentos dos pedidos.csv')
#print('\n-Pagamentos dos pedidos:\n',df_Pagamentos_dos_pedidos_limpeza.head(3).to_string())


# ============================================
# 1. RENOMEAR COLUNAS
# ============================================

df_localizacao_limpeza.rename(columns={
'geolocation_zip_code_prefix':'Nomegeolocalização_zip_code_prefix',
'geolocation_lat':'geolocalização_lat',
'geolocation_lng':'geolocalização_lng',
'geolocation_city':'geolocalização_cidade',
'geolocation_state':'geolocalização_estado'

                          }, inplace=True)
print('\nLocalização:\n',df_localizacao_limpeza.head(3).to_string())


df_cliente_limpeza.rename(columns={
'customer_id':'ID_do_cliente',
'customer_unique_id':'cliente_unique_id',
'customer_zip_code_prefix':'cliente_zip_code_prefix',
'customer_city':'cidade_cliente',
'customer_state':'estado_do_cliente'

                          }, inplace=True)
print('\ncliente:\n',df_cliente_limpeza.head(3).to_string())


df_Pagamentos_dos_pedidos_limpeza.rename(columns={
'order_id':'id_pedido',
'payment_sequential':'pagamento_sequencial',
'payment_type':'tipo de pagamento',
'payment_installments':'pagamentos_instalações',
'payment_value':'valor_pagamento'

                          }, inplace=True)


print('\ndf_Pagamentos_dos_pedidos_limpeza:\n',df_Pagamentos_dos_pedidos_limpeza.head(3).to_string())






# ============================================
# 2.flitro entre cliente e pedido
# ============================================
df_flitro_df_cliente_limpeza = df_cliente_limpeza[['ID_do_cliente','cidade_cliente','estado_do_cliente']]
df_flitro_df_pedido_limpeza = df_pedido_limpeza[['ID_do_cliente','id_pedido']]
df_flitro_df_Pagamentos_dos_pedidos_limpeza = df_Pagamentos_dos_pedidos_limpeza[['id_pedido','valor_pagamento']]

print('\nflitro_df_cliente_limpeza\n',df_flitro_df_cliente_limpeza.head(3).to_string())
print('\nflitro_df_pedido_limpeza\n',df_flitro_df_pedido_limpeza.head(3).to_string())
print('\nflitro_df_Pagamentos_dos_pedidos_limpeza\n',df_flitro_df_Pagamentos_dos_pedidos_limpeza.head(3).to_string())


# ============================================
# 2.join entre cliente , pedido
# ============================================

df_join_cliente_pedido = df_flitro_df_cliente_limpeza.merge(df_flitro_df_pedido_limpeza, on='ID_do_cliente')
print('\ndf_join_cliente_pedido\n',df_join_cliente_pedido.head(3).to_string())

# ============================================
# 3.join entre df_join_cliente_pedido e Pagamentos_dos_pedidos
# ============================================

df_join_Pagamentos_dos_pedidos = df_join_cliente_pedido.merge(df_flitro_df_Pagamentos_dos_pedidos_limpeza, on = 'id_pedido')
print('\ndf_join_cliente_pedido\n',df_join_Pagamentos_dos_pedidos.head(3).to_string())

# ============================================
# 4.Quais  cidades compram mais?
# ============================================

df_cidade = df_join_Pagamentos_dos_pedidos.groupby(['cidade_cliente'])[['valor_pagamento']]. sum()
df_cidade['valor_pagamento'] = df_cidade['valor_pagamento'].apply(
    lambda x: f"R$ {x:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
)
print('\nQuais cidades compram mais \n',df_cidade.sort_values(by='valor_pagamento', ascending=False))


# ============================================
# 5.Quais  estado compram mais?
# ============================================

df_estado = df_join_Pagamentos_dos_pedidos.groupby(['estado_do_cliente'])[['valor_pagamento']]. sum()
df_estado['valor_pagamento'] = df_estado['valor_pagamento'].apply(
    lambda x: f"R$ {x:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
)

print('\nQuais cidades compram mais \n',df_estado.sort_values(by='valor_pagamento', ascending=False))

# ============================================
# SALVAR RESULTADOS
# ============================================

df_localizacao_limpeza.to_csv("df_localizacao_limpeza.csv", index=False)

df_cliente_limpeza.to_csv("df_cliente_limpeza.csv")

df_Pagamentos_dos_pedidos_limpeza.to_csv("df_Pagamentos_dos_pedidos_limpeza.csv")

df_join_Pagamentos_dos_pedidos.to_csv("df_join_Pagamentos_dos_pedidos.csv")

df_cidade.to_csv("df_cidade_pedidos.csv")

df_estado.to_csv("df_estado_Pagamentos_dos_pedidos.csv")