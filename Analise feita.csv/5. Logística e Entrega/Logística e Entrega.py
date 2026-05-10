'''
Logística e Entrega
👉 Pergunta:
•	O tempo de entrega está dentro do esperado?
👉 O que analisar:
•	Tempo real vs tempo estimado

'''
import pandas as pd




df = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\1.Analise de Venda\-Pedidos_limpo.csv')

print('\nPedidos:\n',df.head(3))


# ============================================
#tempo estimado de entrega
# ============================================

df['data_do_pedido_entrega_do_cliente'] = pd.to_datetime(df['data_do_pedido_entrega_do_cliente'])

df['pedido_aprovado_em'] = pd.to_datetime(df['pedido_aprovado_em'])

df['tempo_entrega_real']= ( df['data_do_pedido_entrega_do_cliente']-df['pedido_aprovado_em']).dt.days

print('\nPedidos:\n',df.head(3).to_string())


# ============================================
#tempo estimado
# ============================================

df['data_de_entrega_estimada_pedido'] = pd.to_datetime(df['data_de_entrega_estimada_pedido'])

df ['tempo_estima'] = (df['data_de_entrega_estimada_pedido'] - df ['pedido_aprovado_em']).dt.days

df['diferenca']=df['tempo_estima']-df['tempo_entrega_real']

df['status_entrega'] = df['diferenca'].apply(
    lambda x:'Atrasado' if x > 0 else 'No prazo'
)

df_resumo = df['status_entrega'].value_counts()

print('\nPedidos:\n',df.head(3).to_string())
print('status_entrega:',df_resumo)

# ============================================
# SALVAR RESULTADOS
# ============================================

df.to_csv("logitica_tempo_de_entrega.csv")

df_resumo.to_csv('tempo_de_entrega_Atraso.csv')