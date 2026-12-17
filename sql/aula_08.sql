-- NovaVarejo Brasil | Formacao em SQL
-- Aula 08: funcoes de agregacao

-- Levantamento quantitativo dos registros

--consulta total de lojas

SELECT COUNT(*) AS total_lojas FROM comercial.lojas;

--consulta total de produtos

SELECT COUNT(*) AS total_produtos FROM comercial.produtos;

--consulta total de fornecedores

SELECT COUNT(*) AS total_fornecedores FROM comercial.fornecedores;

--consulta total de vendas

SELECT COUNT(*) AS total_vendas FROM comercial.vendas;


-- Verificacao da completude do cadastro de fornecedores

--consulta total de fornecedores *

SELECT COUNT(*) AS total_fornecedores FROM comercial.fornecedores;

--Identificadores não nulos id_fornecedor total-identificadores não nulos id_fornecedor

SELECT COUNT(id_fornecedor) AS total_id_fornecedor FROM comercial.fornecedores;

--Nomes não nulos nome_fornecedor total-nomes não nulos nome_fornecedor

SELECT COUNT(nome_fornecedor) AS total_nome_fornecedor FROM comercial.fornecedores;

--Limites de crédito não nulos limite_credito total_limites_credito não nulos limite_credito

SELECT COUNT(limite_credito) AS total_limite_credito FROM comercial.fornecedores;

--Situações cadastrais não nulas ativo AS total_situacoes não nulas ativo

SELECT COUNT(ativo) AS total_situacoes FROM comercial.fornecedores;

-- Datas de cadastro não nulas data_cadastro AS total_datas_cadastro não nulas data_cadastro

SELECT COUNT(data_cadastro) AS total_datas_cadastro FROM comercial.fornecedores;





-- Teste controlado de agregacao com valores NULL

-- Total de registros
SELECT COUNT(*) AS total_registros FROM (VALUES (1, 'Tech Brasil', 25000.00, TRUE), (2, 'Distribuidora Paulista', NULL, TRUE), (3, NULL, 15000.00, FALSE), (4, 'Comercial Alpha', 0.00, NULL), (5, NULL, NULL, TRUE)) AS fornecedores_teste(id_fornecedor, nome_fornecedor, limite_credito, ativo);

-- Total de identificadores nao nulos
SELECT COUNT(id_fornecedor) AS total_identificadores FROM (VALUES (1, 'Tech Brasil', 25000.00, TRUE), (2, 'Distribuidora Paulista', NULL, TRUE), (3, NULL, 15000.00, FALSE), (4, 'Comercial Alpha', 0.00, NULL), (5, NULL, NULL, TRUE)) AS fornecedores_teste(id_fornecedor, nome_fornecedor, limite_credito, ativo);

-- Total de nomes nao nulos
SELECT COUNT(nome_fornecedor) AS total_nomes FROM (VALUES (1, 'Tech Brasil', 25000.00, TRUE), (2, 'Distribuidora Paulista', NULL, TRUE), (3, NULL, 15000.00, FALSE), (4, 'Comercial Alpha', 0.00, NULL), (5, NULL, NULL, TRUE)) AS fornecedores_teste(id_fornecedor, nome_fornecedor, limite_credito, ativo);

-- Total de limites de credito nao nulos
SELECT COUNT(limite_credito) AS total_limites_credito FROM (VALUES (1, 'Tech Brasil', 25000.00, TRUE), (2, 'Distribuidora Paulista', NULL, TRUE), (3, NULL, 15000.00, FALSE), (4, 'Comercial Alpha', 0.00, NULL), (5, NULL, NULL, TRUE)) AS fornecedores_teste(id_fornecedor, nome_fornecedor, limite_credito, ativo);

-- Total de situacoes cadastrais nao nulas
SELECT COUNT(ativo) AS total_situacoes FROM (VALUES (1, 'Tech Brasil', 25000.00, TRUE), (2, 'Distribuidora Paulista', NULL, TRUE), (3, NULL, 15000.00, FALSE), (4, 'Comercial Alpha', 0.00, NULL), (5, NULL, NULL, TRUE)) AS fornecedores_teste(id_fornecedor, nome_fornecedor, limite_credito, ativo);


-- Calculo do limite de credito total dos fornecedores

SELECT SUM(limite_credito) AS total_limites_credito FROM comercial.fornecedores;

-- Calculo do faturamento total das vendas

SELECT SUM(quantidade * preco_unitario) AS faturamento_total FROM comercial.vendas;

-- Calculo do limite medio de credito dos fornecedores

SELECT AVG(limite_credito) AS limite_credito_medio FROM comercial.fornecedores;

-- Calculo do valor medio das vendas

SELECT AVG(quantidade * preco_unitario) AS valor_medio_venda FROM comercial.vendas;

-- Identificacao dos limites extremos de credito dos fornecedores

SELECT MIN(limite_credito) AS menor_limite_credito FROM comercial.fornecedores;

SELECT MAX(limite_credito) AS maior_limite_credito FROM comercial.fornecedores;

-- Relatorio estatistico consolidado dos limites de credito

SELECT COUNT(*) AS total_fornecedores, SUM(limite_credito) AS total_limites_credito, AVG(limite_credito) AS limite_credito_medio, MIN(limite_credito) AS menor_limite_credito, MAX(limite_credito) AS maior_limite_credito FROM comercial.fornecedores;


-- Quantidade de produtos cadastrados por categoria

SELECT categoria, COUNT(*) AS total_produtos FROM comercial.produtos GROUP BY categoria ORDER BY total_produtos DESC;

-- Limite total de credito por situacao cadastral

SELECT ativo, SUM(limite_credito) AS total_limite_credito FROM comercial.fornecedores GROUP BY ativo ORDER BY total_limite_credito DESC;


-- Relatorio estatistico de credito por situacao cadastral

SELECT ativo, COUNT(*) AS total_fornecedores, SUM(limite_credito) AS total_limites_credito, AVG(limite_credito) AS limite_credito_medio, MIN(limite_credito) AS menor_limite_credito, MAX(limite_credito) AS maior_limite_credito FROM comercial.fornecedores GROUP BY ativo ORDER BY total_fornecedores DESC;


-- Identificacao das categorias com mais de dois produtos

SELECT categoria, COUNT(*) AS total_produtos FROM comercial.produtos GROUP BY categoria HAVING COUNT(*) > 2 ORDER BY total_produtos DESC;

-- Filtragem de fornecedores por limite de credito e situacao cadastral - WHERE, GROUP BY e HAVING

SELECT ativo, COUNT(*) AS total_fornecedores, SUM(limite_credito) AS total_limites_credito FROM comercial.fornecedores WHERE limite_credito > 20000.00 GROUP BY ativo HAVING COUNT(*) >= 2 ORDER BY total_fornecedores DESC;
