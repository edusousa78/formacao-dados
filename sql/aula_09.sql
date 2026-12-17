-- NovaVarejo Brasil | Formacao em SQL
-- Aula 09: juncoes de tabelas

-- Relacionamento entre vendas e lojas com INNER JOIN

SELECT * FROM comercial.vendas AS v INNER JOIN comercial.lojas AS l ON v.id_loja = l.id_loja;

-- Relatorio comercial de vendas com selecao de colunas

SELECT v.id_venda, l.nome_loja, v.quantidade, v.preco_unitario FROM comercial.vendas AS v INNER JOIN comercial.lojas AS l ON v.id_loja = l.id_loja;

-- Relatorio detalhado de vendas por loja e produto

SELECT v.id_venda, l.nome_loja, p.nome_produto, v.quantidade, v.preco_unitario FROM comercial.vendas AS v INNER JOIN comercial.lojas AS l ON v.id_loja = l.id_loja INNER JOIN comercial.produtos AS p ON v.id_produto = p.id_produto;

-- Identificacao de todas as lojas e suas respectivas vendas com LEFT JOIN

SELECT l.id_loja, l.nome_loja, v.id_venda, v.quantidade, v.preco_unitario FROM comercial.lojas AS l LEFT JOIN comercial.vendas AS v ON l.id_loja = v.id_loja;

-- Identificacao de todas as lojas e suas respectivas vendas com RIGHT JOIN

SELECT l.id_loja, l.nome_loja, v.id_venda, v.quantidade, v.preco_unitario FROM comercial.vendas AS v RIGHT JOIN comercial.lojas AS l ON v.id_loja = l.id_loja;


-- Consulta de lojas e vendas com FULL OUTER JOIN

SELECT l.id_loja, l.nome_loja, v.id_venda, v.quantidade, v.preco_unitario FROM comercial.lojas AS l FULL OUTER JOIN comercial.vendas AS v ON l.id_loja = v.id_loja;