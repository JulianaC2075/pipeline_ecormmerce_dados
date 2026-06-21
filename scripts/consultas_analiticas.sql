-- Consulta 1: total de vendas
SELECT 
    SUM(valor_total) AS total_vendas
FROM fato_pedidos;

-- Consulta 2: vendas por categoria
SELECT 
    categoria,
    SUM(valor_total) AS total_vendas
FROM fato_pedidos
GROUP BY categoria
ORDER BY total_vendas DESC;

-- Consulta 3: produtos mais vendidos
SELECT 
    nome_produto,
    SUM(quantidade) AS quantidade_vendida
FROM fato_pedidos
GROUP BY nome_produto
ORDER BY quantidade_vendida DESC;

-- Consulta 4: vendas por estado
SELECT 
    estado,
    SUM(valor_total) AS total_vendas
FROM fato_pedidos
GROUP BY estado
ORDER BY total_vendas DESC;

-- Consulta 5: vendas por canal
SELECT 
    canal_venda,
    SUM(valor_total) AS total_vendas
FROM fato_pedidos
GROUP BY canal_venda
ORDER BY total_vendas DESC;