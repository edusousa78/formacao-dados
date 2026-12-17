-- NovaVarejo Brasil | Formação em SQL
-- Aula 02: fundamentos de tabelas e tipos de dados

-- Criação da tabela de fornecedores

CREATE TABLE IF NOT EXISTS comercial.fornecedores(
    id_fornecedor INTEGER,
    nome_fornecedor VARCHAR(150),
    limite_credito NUMERIC(12,2),
    ativo BOOLEAN,
    data_cadastro DATE

);