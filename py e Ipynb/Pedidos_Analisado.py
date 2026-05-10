# ============================================
# Qual pergunta essa tabela vai responder ?
# ============================================

'''	Como evoluíram os pedidos ao longo do tempo? '''



# ============================================
# IMPORTS
# ============================================
import pandas as pd


# ============================================
# CARREGAMENTO DOS DADOS
# ============================================
df_limpo = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\1.Analise de Venda\-Pedidos.csv')
print('\n-Pedidos:\n',df_limpo.head(3).to_string())



# ============================================
# 1. RENOMEAR COLUNAS
# ============================================

df_limpo.rename(columns={'order_id':'id_pedido',
                   'customer_id':'ID_do_cliente',
                   'order_status':'status_pedido',
                   'order_purchase_timestamp':'pedido_compra_carimbo de data_hora',
                   'order_approved_at':'pedido_aprovado_em',
                   'order_delivered_carrier_date':'data_da_transportadora_de_pedido_entrega',
                    'order_delivered_customer_date':'data_do_pedido_entrega_do_cliente',
                    'order_estimated_delivery_date':'data_de_entrega_estimada_pedido'

                                        }, inplace=True)
print('\n-Pedidos:\n',df_limpo.head(3).to_string())

# ============================================
# 2. Tipos de dados
# ============================================

print('\nTipos de dados\n:', df_limpo.dtypes)


# ============================================
# 3. Transformação de dados
# ============================================
df_limpo['pedido_compra_carimbo de data_hora'] = pd.to_datetime(df_limpo['pedido_compra_carimbo de data_hora'])
df_limpo['pedido_aprovado_em'] = pd.to_datetime(df_limpo['pedido_aprovado_em'])
df_limpo['data_da_transportadora_de_pedido_entrega'] = pd.to_datetime(df_limpo['data_da_transportadora_de_pedido_entrega'])
df_limpo['data_do_pedido_entrega_do_cliente'] = pd.to_datetime(df_limpo['data_do_pedido_entrega_do_cliente'])
df_limpo['data_de_entrega_estimada_pedido'] = pd.to_datetime(df_limpo['data_de_entrega_estimada_pedido'])

print('\nTipos de dados\n:', df_limpo.dtypes)

# ============================================
# 4. VERIFICAR VALORES NULOS
# ============================================

print('\nValores nulos por coluna:\n',df_limpo.isnull().sum())


# ============================================
# 5. Seperar  data da hora
# ============================================

df_limpo['ano_mes_pedido_compra'] = df_limpo['pedido_compra_carimbo de data_hora'].dt.to_period('M')

print('\nSeperar  data da hora:\n',df_limpo.head(3).to_string())

# ============================================
# 6. quantidade de pedidos por mês:
# ============================================

df_pedidos_por_mes = df_limpo.groupby(['ano_mes_pedido_compra'])['id_pedido'].count()

print('\nQuantidade de pedidos por mês:\n', df_pedidos_por_mes)
# ============================================
# 7. slavar:
# ============================================
df_limpo.to_csv("-Pedidos_limpo.csv", index=False)
df_pedidos_por_mes.to_csv("Quantidade de pedidos por mês.csv")