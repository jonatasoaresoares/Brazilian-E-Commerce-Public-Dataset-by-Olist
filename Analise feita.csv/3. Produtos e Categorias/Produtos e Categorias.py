'''
3. Produtos e Categorias
 Pergunta:
•	Quais produtos ou categorias vendem mais?
 O que analisar:
•	Quantidade vendida
•	Receita por produto

'''
# ============================================
# IMPORTS
# ============================================
import pandas as pd
from numpy.lib.recfunctions import join_by

df_produto = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\3. Produtos e Categorias\-Produtos.csv')

df_pedidos_limpo = pd.read_csv(r'C:\Users\Lenovo\Documents\projeto\projeto-final\2. Receita e Faturamento\df_Itens dos pedidos_limpo.csv')

print('\nProduto:\n',df_produto.head(3).to_string())
print('\npedidos_limpo:\n',df_pedidos_limpo.head(3).to_string())

# ============================================
# 1. RENOMEAR COLUNAS
# ============================================

df_produto.rename(columns={
                            'product_id':'id_do_produto',
                            'product_category_name':'nome_da_categoria_do_produto',
                            'product_name_lenght':'comprimento do nome_do_produto',
                            'product_description_lenght':'comprimento da descrição do produto',
                            'product_photos_qty':'quantidade_fotos_produto',
                            'product_weight_g':'peso_produto_g',
                            'product_length_cm':'comprimento_do_produto_cm',
                            'product_height_cm':'altura_produto_cm',
                            'product_width_cm':'largura_produto_cm'
                           }, inplace=True)

print('\nProduto:\n',df_produto.head(3).to_string())
print(df_produto.dtypes)

# ============================================
# 2. Id_pedidos duplicados
# ============================================

print('\nid_pedidos duplicatos\n',df_pedidos_limpo['id_pedido'].duplicated().sum())

print('Total de linhas:', df_pedidos_limpo.shape[0])
print('IDs únicos:', df_pedidos_limpo['id_pedido'].nunique())

# ============================================
# 3. Tabelas flitradas
# ============================================

df_pedidos_flitrado = df_pedidos_limpo[['id_pedido', 'order_item_id', 'id_do_produto', 'preco']]
df_produto_flitrado = df_produto[['id_do_produto', 'nome_da_categoria_do_produto']]

df_join_tabelas_Produtos_Categorias = df_pedidos_flitrado.merge(
    df_produto_flitrado,
    left_on='id_do_produto',
    right_on='id_do_produto'
)

df_join_tabelas_Produtos_Categorias.rename(columns={
    'order_item_id': 'quantidade_vendida',
    'preco': 'receita_total'
}, inplace=True)





print('\nJoin\n',df_join_tabelas_Produtos_Categorias.head(3).to_string())

# ============================================
# 4. Quais produtos ou categorias vendem mais?
# ============================================

df_Quantidade_mais_vendidas = df_join_tabelas_Produtos_Categorias.groupby('nome_da_categoria_do_produto').agg({'quantidade_vendida':'count',
                                                                                                               'receita_total':'sum'})

print('\nQuantidade_mais_vendidas\n:', df_Quantidade_mais_vendidas.round(2))



# ============================================
# SALVAR RESULTADOS
# ============================================

df_join_tabelas_Produtos_Categorias.to_csv("Produto_e_categoria_df_join_tabelas_Produtos_Categorias.csv", index=False)


df_Quantidade_mais_vendidas.to_csv("Produto_e_categoria_df_Quantidade_mais_vendidas.csv" )