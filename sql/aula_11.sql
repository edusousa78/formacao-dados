-- NovaVarejo Brasil | Formacao em SQL
-- Aula 11: views e reutilizacao de consultas

-- Criacao da view de fornecedores ativos

CREATE VIEW comercial.vw_fornecedores_ativos AS SELECT id_fornecedor, nome_fornecedor, limite_credito FROM comercial.fornecedores WHERE ativo = TRUE;

-- Validacao dos registros retornados pela view

SELECT * FROM comercial.vw_fornecedores_ativos ORDER BY id_fornecedor ASC;

-- Criacao da view com o valor calculado das vendas

CREATE VIEW comercial.vw_vendas_calculadas AS SELECT id_venda, quantidade, preco_unitario, (quantidade * preco_unitario) AS valor_venda FROM comercial.vendas;

-- Consulta das vendas com valor superior a 5000

SELECT * FROM comercial.vw_vendas_calculadas WHERE valor_venda > 5000 ORDER BY valor_venda DESC;

-- Criacao da view de vendas por loja com inner join

CREATE VIEW comercial.vw_vendas_lojas AS SELECT v.id_venda, l.nome_loja, v.quantidade, v.preco_unitario FROM comercial.vendas v INNER JOIN comercial.lojas l ON v.id_loja = l.id_loja;

-- Validacao da view de vendas por loja

SELECT * FROM comercial.vw_vendas_lojas ORDER BY id_venda ASC;

-- Criacao da view de quantidade de produtos por categoria

CREATE VIEW comercial.vw_produtos_por_categoria AS SELECT categoria, COUNT(*) AS total_produtos FROM comercial.produtos GROUP BY categoria;

-- Validacao dos indicadores de produtos por categoria

SELECT * FROM comercial.vw_produtos_por_categoria ORDER BY total_produtos DESC;

-- Atualizacao da view de fornecedores ativos com a data de cadastro

CREATE OR REPLACE VIEW comercial.vw_fornecedores_ativos AS SELECT id_fornecedor, nome_fornecedor, limite_credito, data_cadastro FROM comercial.fornecedores WHERE ativo = TRUE;

-- Validacao da estrutura atualizada da view

SELECT * FROM comercial.vw_fornecedores_ativos ORDER BY id_fornecedor ASC;

-- Criacao da view exclusiva para teste de remocao

CREATE VIEW comercial.vw_teste_remocao_aula11 AS SELECT id_fornecedor, nome_fornecedor FROM comercial.fornecedores;

-- Consulta previa da view de teste
SELECT * FROM comercial.vw_teste_remocao_aula11 ORDER BY id_fornecedor ASC;

-- Remocao controlada da view de teste

DROP VIEW comercial.vw_teste_remocao_aula11;

-- Validacao da preservacao dos fornecedores cadastrados
SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;
