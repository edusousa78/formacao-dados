-- NovaVarejo Brasil | Formacao em SQL
-- Aula 10: subconsultas e CTEs

-- Identificacao de fornecedores com limite de credito acima da media

Select id_fornecedor, nome_fornecedor, limite_credito FROM comercial.fornecedores WHERE limite_credito > (SELECT AVG(limite_credito) FROM comercial.fornecedores);

-- Identificacao dos fornecedores com maior limite de credito

Select id_fornecedor, nome_fornecedor, limite_credito FROM comercial.fornecedores WHERE limite_credito = (SELECT MAX(limite_credito) FROM comercial.fornecedores);

-- Identificacao dos fornecedores com menor limite de credito

Select id_fornecedor, nome_fornecedor, limite_credito FROM comercial.fornecedores WHERE limite_credito = (SELECT MIN(limite_credito) FROM comercial.fornecedores) ORDER BY id_fornecedor ASC;

-- Identificacao das vendas de produtos da categoria Informatica
Select * FROM comercial.vendas WHERE id_produto IN (SELECT id_produto FROM comercial.produtos WHERE categoria = 'Informatica');

-- Identificacao dos produtos sem vendas registradas

Select * FROM comercial.produtos WHERE id_produto NOT IN (SELECT id_produto FROM comercial.vendas) ORDER BY id_produto ASC;

-- Identificacao das vendas acima de 5000 utilizando tabela derivada

SELECT id_venda, valor_venda FROM (SELECT id_venda, quantidade * preco_unitario AS valor_venda FROM comercial.vendas) AS vendas_calculadas WHERE valor_venda > 5000.00;

-- Identificacao dos fornecedores ativos utilizando CTE

WITH fornecedores_ativos AS (SELECT id_fornecedor, nome_fornecedor, limite_credito FROM comercial.fornecedores WHERE ativo = TRUE) SELECT * FROM fornecedores_ativos ORDER BY id_fornecedor ASC;

-- Identificacao das vendas acima de 5000 utilizando CTE

WITH vendas_calculadas AS (SELECT id_venda, quantidade * preco_unitario AS valor_venda FROM comercial.vendas) SELECT * FROM vendas_calculadas WHERE valor_venda > 5000.00 ORDER BY id_venda ASC;

-- Identificacao das categorias com mais de dois produtos utilizando CTE

WITH Produtos_por_categoria AS (SELECT categoria, COUNT(*) AS total_produtos FROM comercial.produtos GROUP BY categoria) SELECT * FROM Produtos_por_categoria WHERE total_produtos > 2 ORDER BY categoria ASC;