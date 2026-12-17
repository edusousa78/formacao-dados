-- NovaVarejo Brasil | Formação em SQL
-- Aula 04: filtragem e ordenação de dados

-- Consulta dos fornecedores ativos
SELECT * FROM comercial.fornecedores WHERE ativo = TRUE;

-- Consulta dos fornecedores com limite de credito superior a R$ 20.000,00

SELECT * FROM comercial.fornecedores WHERE limite_credito > 20000.00;

-- Consulta dos fornecedores ativos com limite de credito
-- igual ou superior a R$ 30.000,00

SELECT * FROM comercial.fornecedores
WHERE ativo = TRUE AND limite_credito >= 30000.00;

-- Consulta dos fornecedores inativos ou com limite
-- de credito igual ou superior a R$ 30.000,00

SELECT * FROM comercial.fornecedores WHERE ativo = FALSE OR limite_credito >= 30000.00;

-- Consulta dos fornecedores por limite de credito crescente

SELECT * FROM comercial.fornecedores ORDER BY limite_credito ASC;

-- Consulta dos fornecedores por limite de credito decrescente

SELECT * FROM comercial.fornecedores ORDER BY limite_credito DESC;

-- Consulta dos identificadores distintos de fornecedores

SELECT DISTINCT id_fornecedor FROM comercial.fornecedores ORDER BY id_fornecedor ASC;

-- Consulta dos tres maiores limites de credito cadastrados

SELECT TOP (3) * FROM comercial.fornecedores ORDER BY limite_credito DESC;
