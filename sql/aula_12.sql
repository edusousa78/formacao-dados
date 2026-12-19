-- NovaVarejo Brasil | Formacao em SQL
-- Aula 12: indices e fundamentos de desempenho

-- Analise do plano de consulta dos fornecedores por limite de credito

EXPLAIN  SELECT * FROM comercial.fornecedores WHERE limite_credito > 20000 ORDER BY limite_credito DESC;

-- Medicao da execucao da consulta dos fornecedores por limite de credito

EXPLAIN ANALYZE SELECT * FROM comercial.fornecedores WHERE limite_credito > 20000 ORDER BY limite_credito DESC;

-- Criacao do indice para consultas por limite de credito dos fornecedores

CREATE INDEX idx_fornecedores_limite_credito ON comercial.fornecedores (limite_credito);

-- Analise do desempenho da consulta apos a criacao do indice

EXPLAIN ANALYZE SELECT * FROM comercial.fornecedores WHERE limite_credito > 20000 ORDER BY limite_credito DESC;

-- Atualizacao das estatisticas da tabela de fornecedores

ANALYZE comercial.fornecedores;

-- Analise do plano de consulta apos atualizacao das estatisticas

EXPLAIN ANALYZE SELECT * FROM comercial.fornecedores WHERE limite_credito > 20000 ORDER BY limite_credito DESC;

-- Criacao da tabela de laboratorio com 10000 registros sinteticos

CREATE TABLE comercial.teste_desempenho AS SELECT generate_series(1, 10000) AS id_registro;

-- Validacao da quantidade de registros do laboratorio

SELECT COUNT(*) AS total_registros FROM  comercial.teste_desempenho;

-- Atualizacao das estatisticas da tabela de laboratorio

ANALYZE comercial.teste_desempenho;

-- Medicao do desempenho da consulta seletiva antes da indexacao

EXPLAIN ANALYZE SELECT * FROM comercial.teste_desempenho WHERE id_registro = 7500;