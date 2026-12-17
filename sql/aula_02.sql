
-- NovaVarejo Brasil | Engenharia de Dados
-- Aula 02: modelagem e definição de dados

-- Etapa 1: criação do schema corporativo
-- Provisionamento administrativo já executado como postgres.
/*
CREATE SCHEMA IF NOT EXISTS comercial
    AUTHORIZATION novavarejo_dev;
*/

-- Auditoria do schema e de seu proprietário
SELECT
    schema_name AS esquema,
    schema_owner AS proprietario
FROM information_schema.schemata
WHERE schema_name = 'comercial';

-- Etapa 2: criação da tabela cadastral de lojas
CREATE TABLE IF NOT EXISTS comercial.lojas (
    id_loja INTEGER GENERATED ALWAYS AS IDENTITY,
    nome_loja VARCHAR(100)
);

-- Auditoria da estrutura da tabela
SELECT
    ordinal_position AS posicao,
    column_name AS coluna,
    data_type AS tipo,
    character_maximum_length AS limite,
    is_identity AS identidade
FROM information_schema.columns
WHERE table_schema = 'comercial'
    AND table_name = 'lojas'
ORDER BY ordinal_position;



-- Etapa 2: criação da tabela cadastral de produtos
CREATE TABLE IF NOT EXISTS comercial.produtos (
    id_produto INTEGER GENERATED ALWAYS AS IDENTITY,
    nome_produto VARCHAR(150),
    categoria VARCHAR(80)
);

-- Auditoria da estrutura cadastral de produtos
SELECT
    ordinal_position AS posicao,
    column_name AS coluna,
    data_type AS tipo,
    character_maximum_length AS limite,
    is_identity AS identidade
FROM information_schema.columns
WHERE table_schema = 'comercial'
    AND table_name = 'produtos'
ORDER BY ordinal_position;


-- Etapa 2: criação da tabela transacional de vendas
CREATE TABLE IF NOT EXISTS comercial.vendas (
    id_venda INTEGER GENERATED ALWAYS AS IDENTITY,
    id_loja INTEGER,
    id_produto INTEGER,
    quantidade INTEGER,
    preco_unitario NUMERIC(12, 2)
);

-- Auditoria dos tipos e da precisão numérica
SELECT
    ordinal_position AS posicao,
    column_name AS coluna,
    data_type AS tipo,
    numeric_precision AS precisao,
    numeric_scale AS escala,
    is_identity AS identidade
FROM information_schema.columns
WHERE table_schema = 'comercial'
    AND table_name = 'vendas'
ORDER BY ordinal_position;


-- Etapa 3: implementação das chaves primárias
/*BEGIN;

ALTER TABLE comercial.lojas
    ADD CONSTRAINT pk_lojas PRIMARY KEY (id_loja);

ALTER TABLE comercial.produtos
    ADD CONSTRAINT pk_produtos PRIMARY KEY (id_produto);

ALTER TABLE comercial.vendas
    ADD CONSTRAINT pk_vendas PRIMARY KEY (id_venda);

COMMIT;
*/

-- Auditoria das chaves primárias
SELECT
    tc.table_name AS tabela,
    tc.constraint_name AS restricao,
    kcu.column_name AS coluna,
    tc.constraint_type AS tipo
FROM information_schema.table_constraints AS tc
INNER JOIN information_schema.key_column_usage AS kcu
    ON tc.constraint_catalog = kcu.constraint_catalog
    AND tc.constraint_schema = kcu.constraint_schema
    AND tc.constraint_name = kcu.constraint_name
    AND tc.table_schema = kcu.table_schema
    AND tc.table_name = kcu.table_name
WHERE tc.table_schema = 'comercial'
    AND tc.constraint_type = 'PRIMARY KEY'
ORDER BY tc.table_name;



-- Etapa 3: obrigatoriedade dos atributos essenciais
BEGIN;

ALTER TABLE comercial.lojas
    ALTER COLUMN nome_loja SET NOT NULL;

ALTER TABLE comercial.produtos
    ALTER COLUMN nome_produto SET NOT NULL,
    ALTER COLUMN categoria SET NOT NULL;

ALTER TABLE comercial.vendas
    ALTER COLUMN id_loja SET NOT NULL,
    ALTER COLUMN id_produto SET NOT NULL,
    ALTER COLUMN quantidade SET NOT NULL,
    ALTER COLUMN preco_unitario SET NOT NULL;

COMMIT;

-- Auditoria da obrigatoriedade dos atributos
SELECT
    table_name AS tabela,
    column_name AS coluna,
    data_type AS tipo,
    is_nullable AS aceita_nulo
FROM information_schema.columns
WHERE table_schema = 'comercial'
    AND table_name IN ('lojas', 'produtos', 'vendas')
ORDER BY table_name, ordinal_position;