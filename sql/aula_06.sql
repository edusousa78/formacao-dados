-- NovaVarejo Brasil | Formacao em SQL
-- Aula 06: restricoes de integridade

-- Obrigatoriedade do nome dos fornecedores
ALTER TABLE comercial.fornecedores ALTER COLUMN nome_fornecedor SET NOT NULL;

-- Consulta previa dos fornecedores cadastrados

SELECT * FROM comercial.fornecedores;

-- Teste negativo da restricao NOT NULL
INSERT INTO  comercial.fornecedores(
    id_fornecedor,
    nome_fornecedor,
    limite_credito,
    ativo,
    data_cadastro
) VALUES (
    5,
    NULL,
    15000.00,
    TRUE,
    '2026-12-11'
);

-- Validacao posterior da integridade cadastral

SELECT * FROM comercial.fornecedores;


-- Consulta previa dos fornecedores cadastrados

SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;

-- Implementacao da restricao de unicidade do nome

ALTER TABLE comercial.fornecedores ADD CONSTRAINT uq_fornecedores_nome UNIQUE (nome_fornecedor);



-- Consulta previa para o teste de unicidade

SELECT * FROM comercial.fornecedores WHERE nome_fornecedor = 'Tech Brasil';

-- Teste negativo da restricao UNIQUE

INSERT INTO comercial.fornecedores(id_fornecedor, nome_fornecedor, limite_credito, ativo, data_cadastro) VALUES (5,'Tech Brasil',30000.00,TRUE,'2026-12-11');

-- Validacao posterior da integridade cadastral

SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;

-- Consulta previa dos limites de credito
SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;

-- Impedir limites de credito negativos
ALTER TABLE comercial.fornecedores ADD CONSTRAINT ck_fornecedores_limite_credito CHECK (limite_credito >= 0);

-- Impedir limites de credito nulos
ALTER TABLE comercial.fornecedores ALTER COLUMN limite_credito SET NOT NULL;

-- Validacao posterior dos registros
SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;

-- Consulta previa para o teste de limite de credito
SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;

-- Teste negativo da restricao CHECK
INSERT INTO comercial.fornecedores (id_fornecedor, nome_fornecedor, limite_credito, ativo, data_cadastro) VALUES ( 5, 'Fornecedor Teste', -1500.00, TRUE, '2026-12-11' );

-- Validacao posterior da integridade cadastral
SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;


-- Consulta previa para o teste de credito nulo
SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;

-- Teste negativo de NOT NULL no limite de credito

INSERT INTO comercial.fornecedores (id_fornecedor, nome_fornecedor, limite_credito, ativo, data_cadastro) VALUES (5, 'Fornecedor Teste', NULL, TRUE, '2026-12-11');

-- Validacao posterior da integridade cadastral
SELECT * FROM comercial.fornecedores ORDER BY id_fornecedor ASC;