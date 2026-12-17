-- NovaVarejo Brasil | Formação em SQL
-- Aula 03: inserção e consulta básica de dados

-- Cadastro do primeiro fornecedor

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

-- Cadastro de múltiplos fornecedores

INSERT INTO comercial.fornecedores(
    id_fornecedor,
    limite_credito,
    ativo,
    data_cadastro
) VALUES (
    2,
    18500.00,
    TRUE,
    '2026-12-04'),
    (
    3,
    42750.90,
    TRUE,
    '2026-12-03'),
    (
        4,
        9800.00,
        FALSE,
        '2026-12-01'
    );

    -- Consulta completa dos fornecedores cadastrados

SELECT * FROM comercial.fornecedores;

-- Consulta dos limites de crédito dos fornecedores
SELECT id_fornecedor, nome_fornecedor, limite_credito FROM comercial.fornecedores;