-- NovaVarejo Brasil | Formacao em SQL
-- Aula 07: relacionamentos e chaves estrangeiras

-- Relacionamento entre vendas e lojas

ALTER TABLE comercial.vendas ADD CONSTRAINT fk_vendas_lojas FOREIGN KEY (id_loja) REFERENCES comercial.lojas(id_loja);

-- consulta previa dos registros da tabela produtos

SELECT * FROM comercial.produtos;

-- consulta previa dos registros da tabela vendas

SELECT * FROM comercial.vendas;



-- Relacionamento entre vendas e produtos

ALTER TABLE comercial.vendas ADD CONSTRAINT fk_vendas_produtos FOREIGN KEY (id_produto) REFERENCES comercial.produtos(id_produto);

-- consulta todos os registros da tabela lojas

SELECT * FROM comercial.lojas ORDER BY id_loja ASC;

-- Inserir os registro das lojas Alphaville, Barueri e Osasco

INSERT INTO comercial.lojas(nome_loja) VALUES ('Alphaville'),('Barueri'),('Osasco');

-- consulta todos os registros da tabela lojas

SELECT * FROM comercial.lojas ORDER BY id_loja ASC;


-- consulta todos os registros da tabela produtos

SELECT * FROM comercial.produtos ORDER BY id_produto ASC;

-- Inserir os registro dos produtos: Notebook, monitor, teclado, mouse e impressora e categorias Informatica e acessorios

INSERT INTO comercial.produtos(nome_produto, categoria) VALUES ('Notebook','Informatica'),('Monitor','Informatica'),('Teclado','Acessorios'),('Mouse','Acessorios'),('Impressora','Informatica');

-- consulta todos os registros da tabela produtos por id_produto ASC

SELECT * FROM comercial.produtos ORDER BY id_produto ASC;

-- consultar os registro das tabelas vendas, produtos e lojas
SELECT * FROM comercial.lojas;

SELECT * FROM comercial.produtos;

SELECT * FROM comercial.vendas;

-- inserir venda id loja 1, id produto 1, quantidade 2, valor unitario 3500.00

INSERT INTO comercial.vendas(id_loja, id_produto, quantidade, preco_unitario) VALUES (1, 1, 2, 3500.00);

-- consultar a tabela vendas por id_venda ASC

SELECT * FROM comercial.vendas ORDER BY id_venda ASC;


-- consultar os registro das tabelas vendas, produtos e lojas

    SELECT * FROM comercial.lojas;

    SELECT * FROM comercial.produtos;

    SELECT * FROM comercial.vendas;

-- inserir venda id loja 99, id produto 1, quantidade 2, valor unitario 3500.00

INSERT INTO comercial.vendas(id_loja, id_produto, quantidade, preco_unitario) VALUES (99, 1, 2, 3500.00);

-- consultar a tabela vendas por id_venda ASC

SELECT * FROM comercial.vendas ORDER BY id_venda ASC;

-- consultar os registro das tabelas vendas, produtos e lojas

    SELECT * FROM comercial.lojas;

    SELECT * FROM comercial.produtos;

    SELECT * FROM comercial.vendas;


-- Teste de integridade referencial, tentar inserir venda com id_produto inexistente
INSERT INTO comercial.vendas(id_loja, id_produto, quantidade, preco_unitario) VALUES (1, 99, 2, 3500.00);

-- consultar a tabela vendas por id_venda ASC

SELECT * FROM comercial.vendas ORDER BY id_venda ASC;