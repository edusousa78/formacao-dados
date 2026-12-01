# Mentoria Profissional em Dados
# Módulo 01 - Aula 05 - Etapa 1 - Atividade 1
# Empresa: NovaVarejo Brasil
# Objetivo: gerar um arquivo CSV com registros de vendas.

import csv
from pathlib import Path

print("=" * 50)
print("GERACAO DE ARQUIVO CSV")
print("=" * 50)

# Define a estrutura das colunas do arquivo CSV.
cabecalho = [
    "id_venda",
    "loja",
    "produto",
    "categoria",
    "quantidade",
    "preco_unitario"
]

# Cada lista interna representa um registro de venda.
registros = [
    [1, "Alphaville", "Notebook", "Informatica", 2, 3500.00],
    [2, "Barueri", "Monitor", "Informatica", 3, 900.00],
    [3, "Osasco", "Teclado", "Acessorios", 5, 150.00]
]

# Define o caminho do CSV na mesma pasta do script Python.
caminho_arquivo = (
    Path(__file__).resolve().parent / "vendas.csv"
)

# Abre o arquivo para escrita, substituindo o conteúdo existente.
# O with garante o fechamento automático do arquivo.
# UTF-8 preserva caracteres especiais e newline evita linhas extras.
with open(
    caminho_arquivo,
    mode="w",
    encoding="utf-8",
    newline=""
) as arquivo:

    # Configura o ponto e vírgula como delimitador dos campos.
    escritor = csv.writer(
        arquivo,
        delimiter=";"
    )

    # Escreve o cabeçalho e os registros de vendas.
    escritor.writerow(cabecalho)
    escritor.writerows(registros)

# Apresenta os indicadores e verifica a existência do arquivo.
print(f"Arquivo: {caminho_arquivo.name}")
print(f"Total de colunas: {len(cabecalho)}")
print(f"Total de registros: {len(registros)}")
print(f"Arquivo existente: {caminho_arquivo.exists()}")

print("=" * 50)



# Etapa 2 - Atividade 1
# Objetivo: carregar registros de vendas de um arquivo CSV.

print("\n" + "=" * 50)
print("LEITURA DE ARQUIVO CSV")
print("=" * 50)

# Abre o arquivo no modo de leitura, preservando seu conteúdo.
with open(
    caminho_arquivo,
    mode="r",
    encoding="utf-8",
    newline=""
) as arquivo:

    # DictReader utiliza o cabeçalho como chaves dos dicionários.
    leitor = csv.DictReader(
        arquivo,
        delimiter=";"
    )

    # Materializa os registros em uma lista para uso posterior.
    vendas_importadas = list(leitor)

# Apresenta os registros carregados em memória.
print(f"Total de registros importados: {len(vendas_importadas)}")

for venda in vendas_importadas:
    print(venda)

# Identifica os tipos de dados recebidos do CSV.
print("\nTIPOS DE DADOS IMPORTADOS")

primeira_venda = vendas_importadas[0]

for campo, valor in primeira_venda.items():
    print(f"{campo}: {type(valor).__name__}")

print("=" * 50)



# Etapa 3 - Atividade 1
# Objetivo: converter os tipos dos dados importados do CSV.

print("\n" + "=" * 50)
print("CONVERSAO DE TIPOS DE DADOS")
print("=" * 50)

# Armazena os registros transformados sem alterar a base original.
vendas_convertidas = []

for venda in vendas_importadas:

    # Converte os campos numéricos conforme o esquema esperado.
    venda_convertida = {
        "id_venda": int(venda["id_venda"]),
        "loja": venda["loja"],
        "produto": venda["produto"],
        "categoria": venda["categoria"],
        "quantidade": int(venda["quantidade"]),
        "preco_unitario": float(venda["preco_unitario"])
    }

    vendas_convertidas.append(venda_convertida)

# Apresenta os registros após a transformação.
print(f"Total de registros convertidos: {len(vendas_convertidas)}")

for venda in vendas_convertidas:
    print(venda)

# Verifica os tipos de dados após a conversão.
print("\nTIPOS DE DADOS CONVERTIDOS")

primeira_venda_convertida = vendas_convertidas[0]

for campo, valor in primeira_venda_convertida.items():
    print(f"{campo}: {type(valor).__name__}")

print("=" * 50)


# Etapa 4 - Atividade 1
# Objetivo: tratar erros de conversão e isolar registros inválidos.

print("\n" + "=" * 50)
print("TRATAMENTO DE ERROS DE CONVERSAO")
print("=" * 50)

# Simula registros externos com problemas de conversão.
registros_com_erros = [
    {
        "id_venda": "4",
        "loja": "Barueri",
        "produto": "Mouse",
        "categoria": "Acessorios",
        "quantidade": "dois",
        "preco_unitario": "80.0"
    },
    {
        "id_venda": "5",
        "loja": "Osasco",
        "produto": "Headset",
        "categoria": "Acessorios",
        "quantidade": "3",
        "preco_unitario": ""
    },
    {
        "id_venda": "6",
        "loja": "Alphaville",
        "produto": "Webcam",
        "categoria": "Informatica",
        "quantidade": "1",
        "preco_unitario": "abc"
    }
]

# Cria uma base de simulação sem alterar os dados importados.
vendas_simuladas = vendas_importadas + registros_com_erros

vendas_aceitas = []
vendas_rejeitadas = []

for venda in vendas_simuladas:

    try:
        # Converte os campos conforme o esquema de dados.
        venda_convertida = {
            "id_venda": int(venda["id_venda"]),
            "loja": venda["loja"],
            "produto": venda["produto"],
            "categoria": venda["categoria"],
            "quantidade": int(venda["quantidade"]),
            "preco_unitario": float(venda["preco_unitario"])
        }

        vendas_aceitas.append(venda_convertida)

    except (ValueError, TypeError) as erro:

        # Preserva o registro original e o motivo da rejeição.
        vendas_rejeitadas.append({
            "registro": venda.copy(),
            "motivo": str(erro)
        })

# Calcula os indicadores de qualidade da conversão.
total_processado = len(vendas_simuladas)
total_aceito = len(vendas_aceitas)
total_rejeitado = len(vendas_rejeitadas)

taxa_aceitacao = total_aceito / total_processado * 100
taxa_rejeicao = total_rejeitado / total_processado * 100

print(f"Total processado: {total_processado}")
print(f"Registros aceitos: {total_aceito}")
print(f"Registros rejeitados: {total_rejeitado}")
print(f"Taxa de aceitacao: {taxa_aceitacao:.2f}%")
print(f"Taxa de rejeicao: {taxa_rejeicao:.2f}%")

# Apresenta os erros identificados para auditoria.
print("\nREGISTROS REJEITADOS")

for rejeicao in vendas_rejeitadas:

    registro = rejeicao["registro"]

    print(f"ID: {registro['id_venda']}")
    print(f"Produto: {registro['produto']}")
    print(f"Motivo: {rejeicao['motivo']}")
    print("-" * 50)

print("=" * 50)


# Etapa 4 - Atividade 2
# Objetivo: validar registros conforme as regras de negócio.

import math

print("\n" + "=" * 50)
print("VALIDACAO DAS REGRAS DE NEGOCIO")
print("=" * 50)

# Simula registros com tipos corretos, mas valores inválidos.
registros_invalidos = [
    {
        "id_venda": 7,
        "loja": "Barueri",
        "produto": "Mouse",
        "categoria": "Acessorios",
        "quantidade": -2,
        "preco_unitario": 80.0
    },
    {
        "id_venda": 8,
        "loja": "Osasco",
        "produto": "Headset",
        "categoria": "Acessorios",
        "quantidade": 3,
        "preco_unitario": 0.0
    },
    {
        "id_venda": 9,
        "loja": "Alphaville",
        "produto": "",
        "categoria": "Informatica",
        "quantidade": 0,
        "preco_unitario": 250.0
    }
]

# Combina os registros convertidos com os casos de teste.
vendas_para_validacao = vendas_aceitas + registros_invalidos

vendas_validas = []
vendas_invalidas = []

for venda in vendas_para_validacao:

    erros = []

    # Valida os campos de identificação e descrição.
    if venda["id_venda"] <= 0:
        erros.append("Identificador invalido")

    if not venda["loja"].strip():
        erros.append("Loja nao informada")

    if not venda["produto"].strip():
        erros.append("Produto nao informado")

    if not venda["categoria"].strip():
        erros.append("Categoria nao informada")

    # Valida os campos numéricos conforme as regras comerciais.
    if venda["quantidade"] <= 0:
        erros.append("Quantidade deve ser maior que zero")

    if (
        not math.isfinite(venda["preco_unitario"])
        or venda["preco_unitario"] <= 0
    ):
        erros.append("Preco unitario deve ser positivo e finito")

    # Classifica o registro preservando os motivos da rejeição.
    if erros:
        vendas_invalidas.append({
            "registro": venda.copy(),
            "erros": erros
        })
    else:
        vendas_validas.append(venda.copy())

# Consolida os indicadores da validação semântica.
total_validado = len(vendas_para_validacao)
total_validas = len(vendas_validas)
total_invalidas = len(vendas_invalidas)

total_violacoes = sum(
    len(item["erros"])
    for item in vendas_invalidas
)

taxa_validade = (
    total_validas / total_validado * 100
    if total_validado > 0
    else 0.0
)

print(f"Total validado: {total_validado}")
print(f"Registros validos: {total_validas}")
print(f"Registros invalidos: {total_invalidas}")
print(f"Total de violacoes: {total_violacoes}")
print(f"Taxa de validade: {taxa_validade:.2f}%")

# Apresenta as violações identificadas para auditoria.
print("\nDETALHAMENTO DAS VIOLACOES")

for item in vendas_invalidas:

    print(f"ID: {item['registro']['id_venda']}")

    for erro in item["erros"]:
        print(f" - {erro}")

    print("-" * 50)

print("=" * 50)

# Etapa 5 - Atividade 1
# Objetivo: exportar dados validados e rejeitados para arquivos CSV.

print("\n" + "=" * 50)
print("EXPORTACAO DOS RESULTADOS")
print("=" * 50)

# Define os caminhos e esquemas dos arquivos de saída.
caminho_validas = caminho_arquivo.parent / "vendas_validas.csv"
caminho_rejeitadas = caminho_arquivo.parent / "vendas_rejeitadas.csv"

campos_validas = cabecalho + ["valor_total"]
campos_rejeitadas = cabecalho + ["etapa_rejeicao", "motivo"]

# Enriquece os registros válidos com o valor total da venda.
vendas_exportacao = []

for venda in vendas_validas:
    registro = venda.copy()
    registro["valor_total"] = round(
        venda["quantidade"] * venda["preco_unitario"], 2
    )

    vendas_exportacao.append(registro)

# Consolida as rejeições de conversão e de regras de negócio.
rejeicoes_exportacao = []

for item in vendas_rejeitadas:
    registro = item["registro"].copy()
    registro["etapa_rejeicao"] = "Conversao"
    registro["motivo"] = item["motivo"]

    rejeicoes_exportacao.append(registro)

for item in vendas_invalidas:
    registro = item["registro"].copy()
    registro["etapa_rejeicao"] = "Regra de negocio"
    registro["motivo"] = " | ".join(item["erros"])

    rejeicoes_exportacao.append(registro)

# Exporta os registros aprovados conforme o esquema definido.
with open(
    caminho_validas,
    mode="w",
    encoding="utf-8",
    newline=""
) as arquivo:

    escritor = csv.DictWriter(
        arquivo,
        fieldnames=campos_validas,
        delimiter=";"
    )

    escritor.writeheader()
    escritor.writerows(vendas_exportacao)

# Exporta os registros rejeitados para auditoria.
with open(
    caminho_rejeitadas,
    mode="w",
    encoding="utf-8",
    newline=""
) as arquivo:

    escritor = csv.DictWriter(
        arquivo,
        fieldnames=campos_rejeitadas,
        delimiter=";"
    )

    escritor.writeheader()
    escritor.writerows(rejeicoes_exportacao)

# Consolida os indicadores da exportação.
faturamento_exportado = sum(
    venda["valor_total"]
    for venda in vendas_exportacao
)

print(f"Arquivo: {caminho_validas.name}")
print(f"Registros validos: {len(vendas_exportacao)}")
print(f"Faturamento exportado: R$ {faturamento_exportado:.2f}")
print(f"Arquivo existente: {caminho_validas.exists()}")

print()

print(f"Arquivo: {caminho_rejeitadas.name}")
print(f"Registros rejeitados: {len(rejeicoes_exportacao)}")
print(f"Arquivo existente: {caminho_rejeitadas.exists()}")

print("=" * 50)


# Etapa 6 - Atividade 1
# Objetivo: implementar uma função reutilizável de extração.

def extrair_dados(caminho):
    """Carrega registros de um CSV em uma lista de dicionários."""

    # Valida a existência de um arquivo de entrada.
    if not caminho.is_file():
        raise FileNotFoundError(
            f"Arquivo nao encontrado: {caminho.name}"
        )

    with open(
        caminho,
        mode="r",
        encoding="utf-8",
        newline=""
    ) as arquivo:

        leitor = csv.DictReader(arquivo, delimiter=";")
        dados = list(leitor)

    return dados


print("\n" + "=" * 50)
print("PIPELINE ETL - EXTRACAO")
print("=" * 50)

# Testa a extração utilizando a fonte original.
dados_extraidos = extrair_dados(caminho_arquivo)

print(f"Fonte de dados: {caminho_arquivo.name}")
print(f"Registros extraidos: {len(dados_extraidos)}")
print(f"Tipo da estrutura: {type(dados_extraidos).__name__}")
print(f"Integridade da extracao: {dados_extraidos == vendas_importadas}")

# Testa o comportamento diante de um arquivo inexistente.
caminho_inexistente = (
    caminho_arquivo.parent / "arquivo_teste_inexistente.csv"
)

print("\nTESTE DE EXCECAO")

try:
    extrair_dados(caminho_inexistente)

except FileNotFoundError as erro:
    print(f"Erro tratado: {erro}")

print("=" * 50)


# Etapa 6 - Atividade 2
# Objetivo: integrar conversão, validação e enriquecimento dos dados.

def transformar_dados(dados):
    """Retorna os registros válidos e as rejeições do processamento."""

    validos = []
    rejeitados = []

    for registro in dados:

        # Converte os campos conforme o esquema esperado.
        try:
            venda = {
                "id_venda": int(registro["id_venda"]),
                "loja": registro["loja"],
                "produto": registro["produto"],
                "categoria": registro["categoria"],
                "quantidade": int(registro["quantidade"]),
                "preco_unitario": float(registro["preco_unitario"])
            }

        except (ValueError, TypeError, KeyError) as erro:
            rejeicao = registro.copy()
            rejeicao["etapa_rejeicao"] = "Conversao"
            rejeicao["motivo"] = str(erro)

            rejeitados.append(rejeicao)
            continue

        # Aplica as regras de negócio aos registros convertidos.
        erros = []

        if venda["id_venda"] <= 0:
            erros.append("Identificador invalido")

        if not isinstance(venda["loja"], str) or not venda["loja"].strip():
            erros.append("Loja nao informada ou invalida")

        if not isinstance(venda["produto"], str) or not venda["produto"].strip():
            erros.append("Produto nao informado ou invalido")

        if not isinstance(venda["categoria"], str) or not venda["categoria"].strip():
            erros.append("Categoria nao informada ou invalida")

        if venda["quantidade"] <= 0:
            erros.append("Quantidade deve ser maior que zero")

        if (
            not math.isfinite(venda["preco_unitario"])
            or venda["preco_unitario"] <= 0
        ):
            erros.append("Preco unitario deve ser positivo e finito")

        # Isola os registros que violam as regras comerciais.
        if erros:
            rejeicao = registro.copy()
            rejeicao["etapa_rejeicao"] = "Regra de negocio"
            rejeicao["motivo"] = " | ".join(erros)

            rejeitados.append(rejeicao)
            continue

        # Enriquece exclusivamente os registros aprovados.
        venda["valor_total"] = round(
            venda["quantidade"] * venda["preco_unitario"], 2
        )

        validos.append(venda)

    return validos, rejeitados

print("\n" + "=" * 50)
print("PIPELINE ETL - TRANSFORMACAO")
print("=" * 50)

# Reúne os casos anteriores em uma única base de teste.
dados_teste = (
    dados_extraidos
    + registros_com_erros
    + registros_invalidos
)

dados_validos, dados_rejeitados = transformar_dados(dados_teste)

# Consolida os indicadores do processamento integrado.
total_entrada = len(dados_teste)
total_aprovado = len(dados_validos)
total_reprovado = len(dados_rejeitados)

faturamento_transformado = sum(
    venda["valor_total"]
    for venda in dados_validos
)

taxa_aprovacao = (
    total_aprovado / total_entrada * 100
    if total_entrada > 0
    else 0.0
)

print(f"Registros recebidos: {total_entrada}")
print(f"Registros validos: {total_aprovado}")
print(f"Registros rejeitados: {total_reprovado}")
print(f"Taxa de aprovacao: {taxa_aprovacao:.2f}%")
print(f"Faturamento valido: R$ {faturamento_transformado:.2f}")

# Reconcilia a quantidade de registros recebidos e classificados.
integridade = total_entrada == total_aprovado + total_reprovado

print(f"Conciliacao de registros: {integridade}")

print("\nREGISTROS REJEITADOS")

for registro in dados_rejeitados:
    print(
        f"ID: {registro['id_venda']} | "
        f"Etapa: {registro['etapa_rejeicao']}"
    )

print("=" * 50)




# Etapa 6 - Atividade 3
# Objetivo: implementar uma função reutilizável de carregamento.

def carregar_dados(dados, caminho, campos):
    """Exporta registros para CSV e retorna a quantidade escrita."""

    # Garante a existência do diretório de destino.
    caminho.parent.mkdir(parents=True, exist_ok=True)

    with open(
        caminho,
        mode="w",
        encoding="utf-8",
        newline=""
    ) as arquivo:

        escritor = csv.DictWriter(
            arquivo,
            fieldnames=campos,
            delimiter=";"
        )

        escritor.writeheader()
        escritor.writerows(dados)

    return len(dados)


print("\n" + "=" * 50)
print("PIPELINE ETL - CARREGAMENTO")
print("=" * 50)

# Define os destinos do pipeline sem sobrescrever as saídas anteriores.
caminho_etl_validas = (
    caminho_arquivo.parent / "etl_vendas_validas.csv"
)

caminho_etl_rejeitadas = (
    caminho_arquivo.parent / "etl_vendas_rejeitadas.csv"
)

# Persiste os resultados produzidos pela transformação.
quantidade_validas = carregar_dados(
    dados_validos,
    caminho_etl_validas,
    campos_validas
)

quantidade_rejeitadas = carregar_dados(
    dados_rejeitados,
    caminho_etl_rejeitadas,
    campos_rejeitadas
)

# Reimporta os arquivos para verificar os dados persistidos.
validas_persistidas = extrair_dados(caminho_etl_validas)
rejeitadas_persistidas = extrair_dados(caminho_etl_rejeitadas)

# Compara os registros persistidos com os registros exportados.
integridade_validas = validas_persistidas == [
    {campo: str(valor) for campo, valor in registro.items()}
    for registro in dados_validos
]

integridade_rejeitadas = rejeitadas_persistidas == [
    {campo: str(valor) for campo, valor in registro.items()}
    for registro in dados_rejeitados
]

faturamento_persistido = sum(
    float(venda["valor_total"])
    for venda in validas_persistidas
)

conciliacao_carga = (
    len(validas_persistidas) + len(rejeitadas_persistidas)
    == len(dados_teste)
)

print(f"Arquivo: {caminho_etl_validas.name}")
print(f"Registros carregados: {quantidade_validas}")
print(f"Integridade dos registros: {integridade_validas}")

print()

print(f"Arquivo: {caminho_etl_rejeitadas.name}")
print(f"Registros carregados: {quantidade_rejeitadas}")
print(f"Integridade dos registros: {integridade_rejeitadas}")

print("\nINDICADORES DO CARREGAMENTO")

print(f"Total carregado: {quantidade_validas + quantidade_rejeitadas}")
print(f"Faturamento persistido: R$ {faturamento_persistido:.2f}")
print(f"Conciliacao da carga: {conciliacao_carga}")

print("=" * 50)




# Etapa 6 - Atividade 4
# Objetivo: orquestrar e validar o pipeline ETL completo.

def executar_pipeline(origem, destino_validas, destino_rejeitadas):
    """Executa o fluxo ETL e retorna os indicadores operacionais."""

    # Protege a fonte e evita destinos coincidentes.
    caminhos = {
        origem.resolve(),
        destino_validas.resolve(),
        destino_rejeitadas.resolve()
    }

    if len(caminhos) != 3:
        raise ValueError("Os caminhos devem ser distintos")

    # Extract: recupera os registros da fonte.
    dados = extrair_dados(origem)

    # Transform: converte, valida e enriquece os registros.
    validos, rejeitados = transformar_dados(dados)

    # Load: disponibiliza os resultados em arquivos CSV.
    carregar_dados(validos, destino_validas, campos_validas)

    carregar_dados(
        rejeitados,
        destino_rejeitadas,
        campos_rejeitadas
    )

    # Valida os registros efetivamente persistidos.
    validos_lidos = extrair_dados(destino_validas)
    rejeitados_lidos = extrair_dados(destino_rejeitadas)

    integridade_validos = validos_lidos == [
        {campo: str(valor) for campo, valor in registro.items()}
        for registro in validos
    ]

    integridade_rejeitados = rejeitados_lidos == [
        {campo: str(valor) for campo, valor in registro.items()}
        for registro in rejeitados
    ]

    total_recebido = len(dados)
    total_validos = len(validos_lidos)
    total_rejeitados = len(rejeitados_lidos)

    conciliacao = (
        total_recebido == total_validos + total_rejeitados
    )

    faturamento = sum(
        float(venda["valor_total"])
        for venda in validos_lidos
    )

    taxa_aprovacao = (
        total_validos / total_recebido * 100
        if total_recebido > 0
        else 0.0
    )

    # Determina o status operacional da execução.
    sucesso = (
        integridade_validos
        and integridade_rejeitados
        and conciliacao
    )

    return {
        "fonte": origem.name,
        "total_recebido": total_recebido,
        "total_validos": total_validos,
        "total_rejeitados": total_rejeitados,
        "taxa_aprovacao": taxa_aprovacao,
        "faturamento": faturamento,
        "integridade_validos": integridade_validos,
        "integridade_rejeitados": integridade_rejeitados,
        "conciliacao": conciliacao,
        "status": "SUCESSO" if sucesso else "FALHA"
    }


print("\n" + "=" * 50)
print("PIPELINE ETL - EXECUCAO INTEGRADA")
print("=" * 50)

# Materializa a base de teste em um arquivo de entrada.
caminho_teste_etl = (
    caminho_arquivo.parent / "vendas_teste_etl.csv"
)

carregar_dados(
    dados_teste,
    caminho_teste_etl,
    cabecalho
)

# Executa o pipeline completo a partir da fonte CSV.
relatorio_etl = executar_pipeline(
    caminho_teste_etl,
    caminho_etl_validas,
    caminho_etl_rejeitadas
)

# Apresenta o relatório operacional da execução.
print(f"Empresa: NovaVarejo Brasil")
print(f"Fonte: {relatorio_etl['fonte']}")
print(f"Registros recebidos: {relatorio_etl['total_recebido']}")
print(f"Registros validos: {relatorio_etl['total_validos']}")
print(f"Registros rejeitados: {relatorio_etl['total_rejeitados']}")
print(f"Taxa de aprovacao: {relatorio_etl['taxa_aprovacao']:.2f}%")
print(f"Faturamento valido: R$ {relatorio_etl['faturamento']:.2f}")

print("\nAUDITORIA DO PIPELINE")

print(f"Integridade dos validos: {relatorio_etl['integridade_validos']}")
print(f"Integridade dos rejeitados: {relatorio_etl['integridade_rejeitados']}")
print(f"Conciliacao: {relatorio_etl['conciliacao']}")
print(f"Status operacional: {relatorio_etl['status']}")

print("=" * 50)