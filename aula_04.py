# MENTORIA PROFISSIONAL EM DADOS
# Modulo 1 - Aula 04
# Etapa 1 - Lista de dicionarios

empresa = "NovaVarejo Brasil"

vendas = [
    {
        "id_venda": 1,
        "loja": "Alphaville",
        "produto": "Notebook",
        "categoria": "Informatica",
        "quantidade": 2,
        "preco_unitario": 3500.00
    },
    {
        "id_venda": 2,
        "loja": "Barueri",
        "produto": "Monitor",
        "categoria": "Informatica",
        "quantidade": 3,
        "preco_unitario": 900.00
    },
    {
        "id_venda": 3,
        "loja": "Osasco",
        "produto": "Teclado",
        "categoria": "Acessorios",
        "quantidade": 5,
        "preco_unitario": 150.00
    }
]

print("=" * 50)
print("REGISTROS DE VENDAS")
print("=" * 50)

print(f"Empresa: {empresa}")
print(f"Total de registros: {len(vendas)}")

print("-" * 50)

for venda in vendas:
    print(f"ID: {venda['id_venda']}")
    print(f"Loja: {venda['loja']}")
    print(f"Produto: {venda['produto']}")
    print(f"Categoria: {venda['categoria']}")
    print(f"Quantidade: {venda['quantidade']}")
    print(f"Preco unitario: R$ {venda['preco_unitario']:.2f}")
    print("-" * 50)


# Etapa 2 - Processamento dos registros

print("=" * 50)
print("PROCESSAMENTO DAS VENDAS")
print("=" * 50)

for venda in vendas:

    venda["valor_total"] = (
        venda["quantidade"] * venda["preco_unitario"]
    )

    print(f"ID: {venda['id_venda']}")
    print(f"Produto: {venda['produto']}")
    print(f"Valor total: R$ {venda['valor_total']:.2f}")
    print("-" * 50)


# Etapa 2 - Reforco conceitual

print("=" * 50)
print("VALIDACAO DA ESTRUTURA DOS DADOS")
print("=" * 50)

print(f"Total de registros: {len(vendas)}")

for venda in vendas:
    print(f"ID: {venda['id_venda']}")
    print(f"Total de atributos: {len(venda)}")
    print("-" * 50)

# Etapa 3 - Indicadores comerciais

print("=" * 50)
print("INDICADORES COMERCIAIS")
print("=" * 50)

faturamento_total = sum(
    venda["valor_total"] for venda in vendas
)

total_vendas = len(vendas)

unidades_vendidas = sum(
    venda["quantidade"] for venda in vendas
)

ticket_medio = faturamento_total / total_vendas

preco_medio_unitario = (
    faturamento_total / unidades_vendidas
)

print(f"Empresa: {empresa}")
print(f"Faturamento total: R$ {faturamento_total:.2f}")
print(f"Total de vendas: {total_vendas}")
print(f"Unidades vendidas: {unidades_vendidas}")
print(f"Ticket medio: R$ {ticket_medio:.2f}")
print(f"Preco medio unitario: R$ {preco_medio_unitario:.2f}")

print("=" * 50)


# Etapa 3 - Atividade 2
# Agrupamento do faturamento por produto

print("=" * 50)
print("FATURAMENTO POR PRODUTO")
print("=" * 50)

faturamento_produtos = {}

for venda in vendas:

    produto = venda["produto"]
    valor = venda["valor_total"]

    faturamento_produtos[produto] = (
        faturamento_produtos.get(produto, 0) + valor
    )

for produto, faturamento in faturamento_produtos.items():

    participacao = (
        faturamento / faturamento_total
    ) * 100

    print(f"Produto: {produto}")
    print(f"Faturamento: R$ {faturamento:.2f}")
    print(f"Participacao: {participacao:.2f}%")
    print("-" * 50)

print(f"Produtos distintos: {len(faturamento_produtos)}")
print("=" * 50)

# Etapa 4 - Atividade 1
# Agrupamento por loja e categoria

print("=" * 50)
print("FATURAMENTO POR LOJA E CATEGORIA")
print("=" * 50)

faturamento_loja_categoria = {}

for venda in vendas:

    loja = venda["loja"]
    categoria = venda["categoria"]
    valor = venda["valor_total"]

    chave = (loja, categoria)

    faturamento_loja_categoria[chave] = (
        faturamento_loja_categoria.get(chave, 0) + valor
    )

for chave, faturamento in faturamento_loja_categoria.items():

    loja, categoria = chave

    print(f"Loja: {loja}")
    print(f"Categoria: {categoria}")
    print(f"Faturamento: R$ {faturamento:.2f}")
    print("-" * 50)

print(f"Total de grupos: {len(faturamento_loja_categoria)}")
print("=" * 50)

# Etapa 4 - Atividade 2
# Teste de consistencia das agregacoes

print("=" * 50)
print("TESTE DE CONSISTENCIA")
print("=" * 50)

vendas_teste = vendas.copy()

vendas_teste.append({
    "id_venda": 4,
    "loja": "Alphaville",
    "produto": "Notebook",
    "categoria": "Informatica",
    "quantidade": 1,
    "preco_unitario": 3500.00,
    "valor_total": 3500.00
})

faturamento_teste = sum(
    venda["valor_total"] for venda in vendas_teste
)

agrupamento_teste = {}

for venda in vendas_teste:

    chave = (venda["loja"], venda["categoria"])

    agrupamento_teste[chave] = (
        agrupamento_teste.get(chave, 0)
        + venda["valor_total"]
    )

total_agrupado = sum(agrupamento_teste.values())

print(f"Registros originais: {len(vendas)}")
print(f"Registros de teste: {len(vendas_teste)}")
print(f"Total de grupos: {len(agrupamento_teste)}")

print("-" * 50)

for chave, faturamento in agrupamento_teste.items():

    loja, categoria = chave

    print(f"Loja: {loja}")
    print(f"Categoria: {categoria}")
    print(f"Faturamento: R$ {faturamento:.2f}")
    print("-" * 50)

print(f"Faturamento de teste: R$ {faturamento_teste:.2f}")
print(f"Total agrupado: R$ {total_agrupado:.2f}")

diferenca = abs(faturamento_teste - total_agrupado)

print(f"Diferenca: R$ {diferenca:.2f}")

if diferenca < 0.000001:
    print("Validacao financeira: OK")
else:
    print("Validacao financeira: FALHA")

print("=" * 50)



# Etapa 5 - Atividade 1
# Validacao dos campos obrigatorios

print("=" * 50)
print("DATA QUALITY - COMPLETUDE")
print("=" * 50)

campos_obrigatorios = {
    "id_venda",
    "loja",
    "produto",
    "categoria",
    "quantidade",
    "preco_unitario",
    "valor_total"
}

registros_validos = 0
registros_invalidos = 0

for venda in vendas:

    campos_presentes = set(venda.keys())

    campos_ausentes = (
        campos_obrigatorios - campos_presentes
    )

    print(f"ID: {venda.get('id_venda', 'Ausente')}")

    if not campos_ausentes:

        registros_validos += 1

        print("Completude: OK")

    else:

        registros_invalidos += 1

        print("Completude: FALHA")
        print(f"Campos ausentes: {sorted(campos_ausentes)}")

    print("-" * 50)

taxa_completude = (
    registros_validos / len(vendas) * 100
    if vendas else 0
)

print(f"Total de registros: {len(vendas)}")
print(f"Registros validos: {registros_validos}")
print(f"Registros invalidos: {registros_invalidos}")
print(f"Taxa de completude: {taxa_completude:.2f}%")

print("=" * 50)


# Etapa 5 - Atividade 2
# Validacao de valores dos registros

print("=" * 50)
print("DATA QUALITY - VALIDACAO DE VALORES")
print("=" * 50)

vendas_auditoria = vendas.copy()

vendas_auditoria.extend([
    {
        "id_venda": 4,
        "loja": "Alphaville",
        "produto": None,
        "categoria": "Informatica",
        "quantidade": 1,
        "preco_unitario": 3500.00,
        "valor_total": 3500.00
    },
    {
        "id_venda": 5,
        "loja": "",
        "produto": "Monitor",
        "categoria": "Informatica",
        "quantidade": -2,
        "preco_unitario": 900.00,
        "valor_total": -1800.00
    },
    {
        "id_venda": 6,
        "loja": "Osasco",
        "produto": "Teclado",
        "categoria": "   ",
        "quantidade": 1,
        "preco_unitario": 0.00,
        "valor_total": 0.00
    }
])

vendas_validas = []
vendas_invalidas = []

total_erros = 0

for venda in vendas_auditoria:

    erros = []

    # Validacao dos campos textuais

    for campo in ["loja", "produto", "categoria"]:

        valor = venda.get(campo)

        if valor is None:
            erros.append(f"{campo}: valor nulo")

        elif not isinstance(valor, str):
            erros.append(f"{campo}: tipo invalido")

        elif not valor.strip():
            erros.append(f"{campo}: texto vazio")

    # Validacao da quantidade

    quantidade = venda.get("quantidade")

    if (
        not isinstance(quantidade, int)
        or isinstance(quantidade, bool)
        or quantidade <= 0
    ):
        erros.append("quantidade: valor invalido")

    # Validacao do preco unitario

    preco = venda.get("preco_unitario")

    if (
        not isinstance(preco, (int, float))
        or isinstance(preco, bool)
        or not (0 < preco < float("inf"))
    ):
        erros.append("preco_unitario: valor invalido")

    # Classificacao dos registros

    print(f"ID: {venda.get('id_venda', 'Ausente')}")

    if erros:

        vendas_invalidas.append(venda)

        total_erros += len(erros)

        print("Status: INVALIDO")

        for erro in erros:
            print(f"Erro: {erro}")

    else:

        vendas_validas.append(venda)

        print("Status: VALIDO")

    print("-" * 50)

# Indicadores de qualidade

total_auditado = len(vendas_auditoria)

taxa_validade = (
    len(vendas_validas) / total_auditado * 100
    if total_auditado else 0
)

print(f"Registros originais: {len(vendas)}")
print(f"Registros auditados: {total_auditado}")
print(f"Registros validos: {len(vendas_validas)}")
print(f"Registros invalidos: {len(vendas_invalidas)}")
print(f"Total de erros: {total_erros}")
print(f"Taxa de validade: {taxa_validade:.2f}%")

print("=" * 50)


# Etapa 5 - Atividade 3
# Validacao de unicidade dos identificadores

print("=" * 50)
print("DATA QUALITY - UNICIDADE")
print("=" * 50)

vendas_unicidade = vendas.copy()

vendas_unicidade.extend([
    vendas[0].copy(),
    {
        "id_venda": 4,
        "loja": "Osasco",
        "produto": "Mouse",
        "categoria": "Acessorios",
        "quantidade": 2,
        "preco_unitario": 100.00,
        "valor_total": 200.00
    },
    vendas[1].copy()
])

ids_encontrados = set()

registros_unicos = []
registros_duplicados = []

for venda in vendas_unicidade:

    id_venda = venda["id_venda"]

    if id_venda in ids_encontrados:

        registros_duplicados.append(venda)

        print(f"ID: {id_venda} - DUPLICADO")

        continue

    ids_encontrados.add(id_venda)

    registros_unicos.append(venda)

    print(f"ID: {id_venda} - UNICO")

# Indicadores de unicidade

total_unicidade = len(vendas_unicidade)

taxa_unicidade = (
    len(registros_unicos) / total_unicidade * 100
    if total_unicidade else 0
)

taxa_duplicidade = (
    len(registros_duplicados) / total_unicidade * 100
    if total_unicidade else 0
)

faturamento_bruto = sum(
    venda["valor_total"]
    for venda in vendas_unicidade
)

faturamento_sem_duplicidade = sum(
    venda["valor_total"]
    for venda in registros_unicos
)

impacto_duplicidade = sum(
    venda["valor_total"]
    for venda in registros_duplicados
)

print("-" * 50)

print(f"Registros originais: {len(vendas)}")
print(f"Registros auditados: {total_unicidade}")
print(f"Registros unicos: {len(registros_unicos)}")
print(f"Registros duplicados: {len(registros_duplicados)}")
print(f"Taxa de unicidade: {taxa_unicidade:.2f}%")
print(f"Taxa de duplicidade: {taxa_duplicidade:.2f}%")

print("-" * 50)

print(f"Faturamento bruto: R$ {faturamento_bruto:.2f}")
print(f"Faturamento sem duplicidade: R$ {faturamento_sem_duplicidade:.2f}")
print(f"Impacto das duplicidades: R$ {impacto_duplicidade:.2f}")

print("=" * 50)

# Etapa 5 - Atividade 4
# Validacao de consistencia financeira

import math

print("=" * 50)
print("DATA QUALITY - CONSISTENCIA FINANCEIRA")
print("=" * 50)

vendas_consistencia = vendas.copy()

vendas_consistencia.extend([
    {
        "id_venda": 4,
        "loja": "Alphaville",
        "produto": "Notebook",
        "categoria": "Informatica",
        "quantidade": 2,
        "preco_unitario": 3500.00,
        "valor_total": 8000.00
    },
    {
        "id_venda": 5,
        "loja": "Barueri",
        "produto": "Monitor",
        "categoria": "Informatica",
        "quantidade": 3,
        "preco_unitario": 900.00,
        "valor_total": 2500.00
    },
    {
        "id_venda": 6,
        "loja": "Osasco",
        "produto": "Mouse",
        "categoria": "Acessorios",
        "quantidade": 2,
        "preco_unitario": 100.00,
        "valor_total": 200.00
    }
])

registros_consistentes = []
registros_inconsistentes = []

total_diferencas = 0.0

for venda in vendas_consistencia:

    valor_esperado = (
        venda["quantidade"] * venda["preco_unitario"]
    )

    valor_registrado = venda["valor_total"]

    diferenca = abs(
        valor_registrado - valor_esperado
    )

    consistente = math.isclose(
        valor_registrado,
        valor_esperado,
        rel_tol=0,
        abs_tol=0.000001
    )

    print(f"ID: {venda['id_venda']}")
    print(f"Valor registrado: R$ {valor_registrado:.2f}")
    print(f"Valor esperado: R$ {valor_esperado:.2f}")

    if consistente:

        registros_consistentes.append(venda)

        print("Status: CONSISTENTE")

    else:

        registros_inconsistentes.append(venda)

        total_diferencas += diferenca

        print("Status: INCONSISTENTE")
        print(f"Diferenca: R$ {diferenca:.2f}")

    print("-" * 50)

# Indicadores de consistencia

total_consistencia = len(vendas_consistencia)

taxa_consistencia = (
    len(registros_consistentes) / total_consistencia * 100
    if total_consistencia else 0
)

faturamento_registrado = sum(
    venda["valor_total"]
    for venda in vendas_consistencia
)

faturamento_esperado = sum(
    venda["quantidade"] * venda["preco_unitario"]
    for venda in vendas_consistencia
)

diferenca_liquida = (
    faturamento_registrado - faturamento_esperado
)

print(f"Registros originais: {len(vendas)}")
print(f"Registros auditados: {total_consistencia}")
print(f"Registros consistentes: {len(registros_consistentes)}")
print(f"Registros inconsistentes: {len(registros_inconsistentes)}")
print(f"Taxa de consistencia: {taxa_consistencia:.2f}%")

print("-" * 50)

print(f"Faturamento registrado: R$ {faturamento_registrado:.2f}")
print(f"Faturamento esperado: R$ {faturamento_esperado:.2f}")
print(f"Total de diferencas absolutas: R$ {total_diferencas:.2f}")
print(f"Diferenca liquida: R$ {diferenca_liquida:.2f}")

print("=" * 50)


# Etapa 6 - Atividade 1
# Consolidacao do relatorio empresarial

from pprint import pprint

print("=" * 60)
print("RELATORIO EXECUTIVO CONSOLIDADO")
print("=" * 60)

relatorio_executivo = {
    "empresa": empresa,

    "indicadores_comerciais": {
        "faturamento_total": faturamento_total,
        "total_vendas": total_vendas,
        "unidades_vendidas": unidades_vendidas,
        "ticket_medio": round(ticket_medio, 2),
        "preco_medio_unitario": round(
            preco_medio_unitario, 2
        )
    },

    "faturamento_por_produto": faturamento_produtos,

    "faturamento_por_loja_categoria": (
        faturamento_loja_categoria
    ),

    "auditoria_de_qualidade": {
        "completude_base_original": {
            "registros_auditados": len(vendas),
            "taxa_completude": round(taxa_completude, 2)
        },

        "teste_validade": {
            "registros_auditados": total_auditado,
            "registros_validos": len(vendas_validas),
            "registros_invalidos": len(vendas_invalidas),
            "total_erros": total_erros,
            "taxa_validade": round(taxa_validade, 2)
        },

        "teste_unicidade": {
            "registros_auditados": total_unicidade,
            "registros_duplicados": len(
                registros_duplicados
            ),
            "taxa_unicidade": round(taxa_unicidade, 2),
            "impacto_financeiro": impacto_duplicidade
        },

        "teste_consistencia": {
            "registros_auditados": total_consistencia,
            "registros_inconsistentes": len(
                registros_inconsistentes
            ),
            "taxa_consistencia": round(
                taxa_consistencia, 2
            ),
            "diferencas_absolutas": total_diferencas,
            "diferenca_liquida": diferenca_liquida
        }
    }
}

pprint(
    relatorio_executivo,
    sort_dicts=False,
    width=80
)

print("=" * 60)