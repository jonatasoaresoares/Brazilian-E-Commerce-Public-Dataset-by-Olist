'''
Neste analise vamos verificar

👉 Pergunta:
•	Qual o faturamento total e médio por pedido?
👉 O que analisar:
•	Soma dos valores
•	Ticket médio

'''
# ============================================
# IMPORTS
# ============================================
import pandas as pd

# ============================================
# CARREGAMENTO DOS DADOS
# ============================================
df_limpo = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\Itens dos pedidos_tb\Itens dos pedidos (o que foi comprado).csv')
print('\nItens dos pedidos (o que foi comprado):\n',df_limpo.head(3).to_string())


# ============================================
# 1. RENOMEAR COLUNAS
# ============================================

df_limpo.rename(columns={
                            'order_id':'id_pedido',
                            'product_id':'id_do_produto',
                            'seller_id':'ID_do_vendedor',
                            'shipping_limit_date':'data_limite_de_envio',
                            'price' :'preco',
                            'freight_value':'frete_valor'

                },inplace=True)
print('\nItens dos pedidos (o que foi comprado):\n',df_limpo.head(3).to_string())

# ============================================
# 2. VERIFICAR VALORES NULOS
# ============================================

print('\nValores nulos por coluna:\n')
print(df_limpo.isnull().sum())

# ============================================
#preços negativos
# ============================================

print('\npreços negativos\n',(df_limpo['preco']<0).sum())
print('\nfrete_valor negativos\n',(df_limpo['frete_valor']<0).sum())

# ============================================
#receita_total
# ============================================

Recita_total= df_limpo['preco'].sum()
print(f'Recita total:R${Recita_total:,.2f}')


# ============================================
#receita_Ticket médio
# ============================================

receita_por_pedido= df_limpo.groupby('id_pedido')['preco'].sum()
ticket_medio=receita_por_pedido.mean()
print(f"Ticket médio: R$ {ticket_medio:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.'))


df_resumo_receita = pd.DataFrame({
    'indicador': ['Recita total', 'ticket_medio'],
    'valor': [Recita_total, ticket_medio]
})



# ============================================
# SALVAR RESULTADOS
# ============================================

df_limpo.to_csv("df_Itens dos pedidos_limpo.csv", index=False)
df_resumo_receita.to_csv("df_Itens dos pedidos_df_resumo_receita.csv", index=False)