'''

6. Satisfação do Cliente
👉 Pergunta:
•	O que influencia as avaliações dos clientes?
👉 O que analisar:
•	Nota média (reviews)
•	Relação com atraso na entrega

'''

import pandas as pd

df_Avaliacoes_dos_clientes = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\-Avaliações dos clientes.csv')

df_limpeza_pedido = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\projeto final\Analise feita.csv\1.Analise de Venda\-Pedidos_limpo.csv')

print('\nAvaliações dos clientes:\n',df_Avaliacoes_dos_clientes.head(3).to_string())


print('\nAvaliações dos pedido:\n',df_limpeza_pedido.head(3).to_string())

# ============================================
# 1. RENOMEAR COLUNAS
# ============================================

df_Avaliacoes_dos_clientes.rename(columns={
'order_id':'id_pedido',
'review_score':'pontuação_revisão',
'review_score review_comment_title':'nota_da_avaliação título_do_comentário_da_avaliação',
'review_comment_message':'mensagem_de_comentário_de_avaliação',
'review_creation_date':'data_de_criação_da_avaliação',
'review_answer_timestamp':'revisão_resposta_carimbo de data/hora',

                                        },inplace=True)

print('\nAvaliações dos clientes:\n',df_Avaliacoes_dos_clientes.head(3).to_string())


# ============================================
# exclir dados nullos
# ============================================
print('\ntipos\n',df_Avaliacoes_dos_clientes.dtypes)
print('\nDados nullos\n:',df_Avaliacoes_dos_clientes.dropna(inplace=True))
print('\nDados contagem\n',df_Avaliacoes_dos_clientes.isna().sum())

# ============================================
#Nota média (reviews)
# ============================================
df_media_avaliacao = df_Avaliacoes_dos_clientes[['pontuação_revisão']].mean()

print('\nNota média:', round(df_media_avaliacao, 2))



# ============================================
# SALVAR RESULTADOS
# ============================================

df_Avaliacoes_dos_clientes.to_csv("df_Avaliações dos clientes_limpeza.csv", index=False)

df_media_avaliacao.to_csv("df_media_avaliacao.csv")