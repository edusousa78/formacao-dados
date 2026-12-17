-- NovaVarejo Brasil | Formação em SQL
-- Aula 05: atualização e exclusão de dados

-- Correção do limite de crédito - PT-004
UPDATE comercial.fornecedores
SET limite_credito = 18500.50
WHERE id_fornecedor = 2;

-- Validação do fornecedor após a atualização
SELECT * FROM comercial.fornecedores
WHERE id_fornecedor = 2;

-- Consulta previa do fornecedor ID 4

SELECT * FROM comercial.fornecedores WHERE id_fornecedor = 4;

-- Atualizacao do nome e status do fornecedor ID 4

UPDATE comercial.fornecedores SET nome_fornecedor = 'Comercial Alpha', ativo = TRUE WHERE id_fornecedor = 4;

-- Validacao posterior do fornecedor ID 4

SELECT * FROM comercial.fornecedores WHERE id_fornecedor = 4;



-- Consulta previa dos fornecedores IDs 2 e 4

SELECT * FROM comercial.fornecedores WHERE id_fornecedor IN (2, 4);

-- Atualizacao dos limites de credito dos fornecedores IDs 2 e 4

UPDATE comercial.fornecedores SET limite_credito = 20000.00 WHERE id_fornecedor = 2;
UPDATE comercial.fornecedores SET limite_credito = 20000.00 WHERE id_fornecedor = 4;

-- Validacao posterior dos limites de credito
SELECT * FROM comercial.fornecedores WHERE id_fornecedor IN (2, 4);

-- Consulta previa do registro com credito incorreto
SELECT * FROM comercial.fornecedores WHERE id_fornecedor = 1 AND limite_credito = 25.00;

-- Exclusao controlada do registro incorreto
DELETE FROM comercial.fornecedores WHERE id_fornecedor = 1 AND limite_credito = 25.00;

-- Validacao dos registros restantes do fornecedor ID 1

SELECT * FROM comercial.fornecedores WHERE id_fornecedor = 1;



-- Consulta previa dos registros duplicados
SELECT * FROM comercial.fornecedores WHERE id_fornecedor = 1;

-- Exclusao dos registros duplicados do ID 1
DELETE FROM comercial.fornecedores WHERE id_fornecedor = 1;

-- Reinsercao do cadastro correto do fornecedor
INSERT INTO comercial.fornecedores(
    id_fornecedor,
    nome_fornecedor,
    limite_credito,
    ativo,
    data_cadastro
) VALUES (
    1,
    'Tech Brasil',
    25000.00,
    TRUE,
    '2026-12-04'
);

-- Validacao final da tabela de fornecedores

SELECT * FROM comercial.fornecedores;


-- Definicao da chave primaria da tabela de fornecedores

ALTER TABLE comercial.fornecedores
ADD PRIMARY KEY (id_fornecedor);

-- Consulta previa do fornecedor ID 1

SELECT * FROM comercial.fornecedores WHERE id_fornecedor = 1;

-- Teste negativo de duplicidade da chave primaria

INSERT INTO comercial.fornecedores(
    id_fornecedor,
    nome_fornecedor,
    limite_credito,
    ativo,
    data_cadastro
) VALUES (
    1,
    'Fornecedor Teste',
    10000.00,
    TRUE,
    '2026-12-07'
);

-- Validacao posterior da integridade cadastral
SELECT * FROM comercial.fornecedores WHERE id_fornecedor = 1;

-- Consulta previa dos fornecedores IDs 2 e 3

SELECT * FROM comercial.fornecedores WHERE id_fornecedor IN (2, 3) ORDER BY id_fornecedor ASC;

-- Regularizacao do nome do fornecedor ID 2

UPDATE comercial.fornecedores SET nome_fornecedor = 'Distribuidora Paulista' WHERE id_fornecedor = 2;

-- Regularizacao do nome do fornecedor ID 3

UPDATE comercial.fornecedores SET nome_fornecedor = 'Logística Nacional' WHERE id_fornecedor = 3;

-- Validacao final da tabela de fornecedores

SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;