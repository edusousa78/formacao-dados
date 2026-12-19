-- NovaVarejo Brasil | Formacao em SQL
-- Avaliacao integradora do Modulo 02

-- Relatorio consolidado de vendas e faturamento por loja

SELECT l.id_loja, l.nome_loja, COUNT(v.id_venda) AS total_vendas, SUM(v.quantidade * v.preco_unitario) AS faturamento_total FROM comercial.lojas AS l LEFT JOIN comercial.vendas AS v ON l.id_loja = v.id_loja GROUP BY l.id_loja, l.nome_loja ORDER BY l.id_loja ASC;

-- Consolidacao das unidades vendidas e faturamento por produto

SELECT  p.nome_produto, SUM(v.quantidade) AS total_unidades_vendidas, SUM(v.quantidade * v.preco_unitario) AS faturamento_total FROM comercial.produtos AS p INNER JOIN comercial.vendas AS v ON p.id_produto = v.id_produto GROUP BY p.nome_produto ORDER BY faturamento_total ASC;