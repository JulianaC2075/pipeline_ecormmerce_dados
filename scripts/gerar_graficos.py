import pandas as pd
import matplotlib.pyplot as plt
import os

# Caminhos das pastas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA_DIR = os.path.join(BASE_DIR, "saida")

# Leitura dos indicadores
vendas_por_categoria = pd.read_csv(os.path.join(SAIDA_DIR, "vendas_por_categoria.csv"))
vendas_por_estado = pd.read_csv(os.path.join(SAIDA_DIR, "vendas_por_estado.csv"))
vendas_por_canal = pd.read_csv(os.path.join(SAIDA_DIR, "vendas_por_canal.csv"))
produtos_mais_vendidos = pd.read_csv(os.path.join(SAIDA_DIR, "produtos_mais_vendidos.csv"))

# Gráfico 1: vendas por categoria
plt.figure(figsize=(8, 5))
plt.bar(vendas_por_categoria["categoria"], vendas_por_categoria["valor_total"])
plt.title("Vendas por Categoria")
plt.xlabel("Categoria")
plt.ylabel("Valor Total")
plt.tight_layout()
plt.savefig(os.path.join(SAIDA_DIR, "grafico_vendas_por_categoria.png"))
plt.close()

# Gráfico 2: vendas por estado
plt.figure(figsize=(8, 5))
plt.bar(vendas_por_estado["estado"], vendas_por_estado["valor_total"])
plt.title("Vendas por Estado")
plt.xlabel("Estado")
plt.ylabel("Valor Total")
plt.tight_layout()
plt.savefig(os.path.join(SAIDA_DIR, "grafico_vendas_por_estado.png"))
plt.close()

# Gráfico 3: vendas por canal
plt.figure(figsize=(8, 5))
plt.bar(vendas_por_canal["canal_venda"], vendas_por_canal["valor_total"])
plt.title("Vendas por Canal")
plt.xlabel("Canal de Venda")
plt.ylabel("Valor Total")
plt.tight_layout()
plt.savefig(os.path.join(SAIDA_DIR, "grafico_vendas_por_canal.png"))
plt.close()

# Gráfico 4: produtos mais vendidos
plt.figure(figsize=(10, 5))
plt.bar(produtos_mais_vendidos["nome_produto"], produtos_mais_vendidos["quantidade"])
plt.title("Produtos Mais Vendidos")
plt.xlabel("Produto")
plt.ylabel("Quantidade Vendida")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(SAIDA_DIR, "grafico_produtos_mais_vendidos.png"))
plt.close()

print("Gráficos gerados com sucesso!")
print("Arquivos criados na pasta saida:")
print("- grafico_vendas_por_categoria.png")
print("- grafico_vendas_por_estado.png")
print("- grafico_vendas_por_canal.png")
print("- grafico_produtos_mais_vendidos.png")