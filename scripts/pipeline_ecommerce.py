import pandas as pd
import os
import sqlite3

# Caminhos das pastas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
SAIDA_DIR = os.path.join(BASE_DIR, "saida")

# Leitura dos arquivos CSV
clientes = pd.read_csv(os.path.join(DADOS_DIR, "clientes.csv"))
produtos = pd.read_csv(os.path.join(DADOS_DIR, "produtos.csv"))
pedidos = pd.read_csv(os.path.join(DADOS_DIR, "pedidos.csv"))
pagamentos = pd.read_csv(os.path.join(DADOS_DIR, "pagamentos.csv"))

print("Arquivos carregados com sucesso!")
print("--------------------------------")
print(f"Clientes: {len(clientes)} registros")
print(f"Produtos: {len(produtos)} registros")
print(f"Pedidos: {len(pedidos)} registros")
print(f"Pagamentos: {len(pagamentos)} registros")

# Integração dos dados
pedidos_completos = pedidos.merge(clientes, on="id_cliente", how="left")
pedidos_completos = pedidos_completos.merge(produtos, on="id_produto", how="left")
pedidos_completos = pedidos_completos.merge(pagamentos, on="id_pedido", how="left")

# Transformações
pedidos_completos["valor_total"] = pedidos_completos["quantidade"] * pedidos_completos["preco"]

# Remoção de pedidos cancelados/estornados da visão analítica principal
pedidos_validos = pedidos_completos[
    (pedidos_completos["status_pedido"] != "Cancelado") &
    (pedidos_completos["status_pagamento"] != "Estornado")
]

# Criação da pasta de saída, caso não exista
os.makedirs(SAIDA_DIR, exist_ok=True)

# Geração do arquivo consolidado
arquivo_saida = os.path.join(SAIDA_DIR, "pedidos_consolidados.csv")
pedidos_validos.to_csv(arquivo_saida, index=False, encoding="utf-8-sig")

print("--------------------------------")
print("Transformação concluída com sucesso!")
print(f"Arquivo gerado: {arquivo_saida}")
print(f"Pedidos válidos para análise: {len(pedidos_validos)} registros")

# Indicadores analíticos
total_vendas = pedidos_validos["valor_total"].sum()
quantidade_pedidos = pedidos_validos["id_pedido"].nunique()
ticket_medio = total_vendas / quantidade_pedidos

vendas_por_categoria = pedidos_validos.groupby("categoria")["valor_total"].sum().reset_index()
vendas_por_estado = pedidos_validos.groupby("estado")["valor_total"].sum().reset_index()
vendas_por_canal = pedidos_validos.groupby("canal_venda")["valor_total"].sum().reset_index()
produtos_mais_vendidos = pedidos_validos.groupby("nome_produto")["quantidade"].sum().reset_index()

# Exportação dos indicadores
vendas_por_categoria.to_csv(os.path.join(SAIDA_DIR, "vendas_por_categoria.csv"), index=False, encoding="utf-8-sig")
vendas_por_estado.to_csv(os.path.join(SAIDA_DIR, "vendas_por_estado.csv"), index=False, encoding="utf-8-sig")
vendas_por_canal.to_csv(os.path.join(SAIDA_DIR, "vendas_por_canal.csv"), index=False, encoding="utf-8-sig")
produtos_mais_vendidos.to_csv(os.path.join(SAIDA_DIR, "produtos_mais_vendidos.csv"), index=False, encoding="utf-8-sig")

print("--------------------------------")
print("Indicadores gerados com sucesso!")
print(f"Total de vendas: R$ {total_vendas:.2f}")
print(f"Quantidade de pedidos: {quantidade_pedidos}")
print(f"Ticket médio: R$ {ticket_medio:.2f}")

# Criação do banco SQLite analítico
banco_saida = os.path.join(SAIDA_DIR, "ecommerce_analytics.db")

conexao = sqlite3.connect(banco_saida)

pedidos_validos.to_sql("fato_pedidos", conexao, if_exists="replace", index=False)
vendas_por_categoria.to_sql("vendas_por_categoria", conexao, if_exists="replace", index=False)
vendas_por_estado.to_sql("vendas_por_estado", conexao, if_exists="replace", index=False)
vendas_por_canal.to_sql("vendas_por_canal", conexao, if_exists="replace", index=False)
produtos_mais_vendidos.to_sql("produtos_mais_vendidos", conexao, if_exists="replace", index=False)

conexao.close()

print("--------------------------------")
print("Banco SQLite analítico gerado com sucesso!")
print(f"Banco gerado em: {banco_saida}")