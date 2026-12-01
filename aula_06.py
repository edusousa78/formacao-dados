# Mentoria Profissional em Dados
# Módulo 01 - Aula 06 - Etapa 1 - Atividade 1
# Empresa: NovaVarejo Brasil
# Objetivo: centralizar as configurações do pipeline ETL.

from pathlib import Path

# Define o diretório de referência do projeto.
DIRETORIO_BASE = Path(__file__).resolve().parent

# Centraliza os parâmetros de execução do pipeline.
CONFIGURACAO = {
    "empresa": "NovaVarejo Brasil",
    "versao": "1.0.0",
    "codificacao": "utf-8",
    "delimitador": ";",
    "origem": DIRETORIO_BASE / "vendas_teste_etl.csv",
    "destino_validas": DIRETORIO_BASE / "pipeline_validas.csv",
    "destino_rejeitadas": DIRETORIO_BASE / "pipeline_rejeitadas.csv"
}

print("=" * 50)
print("CONFIGURACAO DO PIPELINE ETL")
print("=" * 50)

for chave, valor in CONFIGURACAO.items():
    print(f"{chave}: {valor}")

# Verifica a disponibilidade da fonte de dados.
fonte_disponivel = CONFIGURACAO["origem"].is_file()

print(f"\nFonte disponivel: {fonte_disponivel}")
print("=" * 50)



# Etapa 1 - Atividade 2
# Objetivo: centralizar o esquema e os campos do pipeline.

# Define os tipos esperados e a obrigatoriedade dos campos.
ESQUEMA_ENTRADA = {
    "id_venda": {"tipo": int, "obrigatorio": True},
    "loja": {"tipo": str, "obrigatorio": True},
    "produto": {"tipo": str, "obrigatorio": True},
    "categoria": {"tipo": str, "obrigatorio": True},
    "quantidade": {"tipo": int, "obrigatorio": True},
    "preco_unitario": {"tipo": float, "obrigatorio": True}
}

# Deriva as estruturas de entrada e saída do esquema central.
CAMPOS_ENTRADA = list(ESQUEMA_ENTRADA.keys())

CAMPOS_OBRIGATORIOS = [
    campo
    for campo, propriedades in ESQUEMA_ENTRADA.items()
    if propriedades["obrigatorio"]
]

CAMPOS_VALIDAS = CAMPOS_ENTRADA + ["valor_total"]

CAMPOS_REJEITADAS = CAMPOS_ENTRADA + [
    "etapa_rejeicao",
    "motivo"
]

print("\n" + "=" * 50)
print("ESQUEMA DE DADOS DO PIPELINE")
print("=" * 50)

# Apresenta as especificações de cada campo.
for campo, propriedades in ESQUEMA_ENTRADA.items():

    tipo = propriedades["tipo"].__name__
    obrigatorio = propriedades["obrigatorio"]

    print(
        f"{campo}: "
        f"tipo={tipo} | "
        f"obrigatorio={obrigatorio}"
    )

print("\nESTRUTURAS DO PIPELINE")

print(f"Campos de entrada: {len(CAMPOS_ENTRADA)}")
print(f"Campos obrigatorios: {len(CAMPOS_OBRIGATORIOS)}")
print(f"Campos dos validos: {len(CAMPOS_VALIDAS)}")
print(f"Campos dos rejeitados: {len(CAMPOS_REJEITADAS)}")

# Verifica se os esquemas de saída possuem campos duplicados.
esquemas_consistentes = (
    len(CAMPOS_VALIDAS) == len(set(CAMPOS_VALIDAS))
    and
    len(CAMPOS_REJEITADAS) == len(set(CAMPOS_REJEITADAS))
)

print(f"Esquemas sem duplicidades: {esquemas_consistentes}")

print("=" * 50)



# Etapa 2 - Atividade 1
# Objetivo: validar a estrutura do cabeçalho da fonte CSV.

import csv
from collections import Counter


def validar_cabecalho(cabecalho):
    """Compara o cabeçalho recebido com o esquema esperado."""

    # Identifica divergências entre a fonte e o contrato de dados.
    campos_ausentes = sorted(
        set(CAMPOS_OBRIGATORIOS) - set(cabecalho)
    )

    campos_desconhecidos = sorted(
        set(cabecalho) - set(CAMPOS_ENTRADA)
    )

    # Identifica nomes de colunas repetidos.
    contagem = Counter(cabecalho)

    campos_duplicados = sorted(
        campo
        for campo, quantidade in contagem.items()
        if quantidade > 1
    )

    estrutura_valida = not (
        campos_ausentes
        or campos_desconhecidos
        or campos_duplicados
    )

    return {
        "total_esperado": len(CAMPOS_ENTRADA),
        "total_recebido": len(cabecalho),
        "campos_ausentes": campos_ausentes,
        "campos_desconhecidos": campos_desconhecidos,
        "campos_duplicados": campos_duplicados,
        "estrutura_valida": estrutura_valida
    }


print("\n" + "=" * 50)
print("VALIDACAO ESTRUTURAL DO CSV")
print("=" * 50)

# Recupera exclusivamente o cabeçalho da fonte de dados.
with open(
    CONFIGURACAO["origem"],
    mode="r",
    encoding=CONFIGURACAO["codificacao"],
    newline=""
) as arquivo:

    leitor = csv.reader(
        arquivo,
        delimiter=CONFIGURACAO["delimitador"]
    )

    cabecalho_real = next(leitor, [])

# Compara a estrutura recebida com o esquema centralizado.
resultado_estrutura = validar_cabecalho(cabecalho_real)

print(f"Fonte: {CONFIGURACAO['origem'].name}")
print(f"Campos esperados: {resultado_estrutura['total_esperado']}")
print(f"Campos recebidos: {resultado_estrutura['total_recebido']}")
print(f"Campos ausentes: {resultado_estrutura['campos_ausentes']}")
print(f"Campos desconhecidos: {resultado_estrutura['campos_desconhecidos']}")
print(f"Campos duplicados: {resultado_estrutura['campos_duplicados']}")
print(f"Estrutura valida: {resultado_estrutura['estrutura_valida']}")

print("=" * 50)


# Etapa 2 - Atividade 2
# Objetivo: testar a capacidade de detectar falhas estruturais.

# Define entradas controladas e os diagnósticos esperados.
cenarios_teste = [
    {
        "id": "T01",
        "descricao": "Cabecalho correto",
        "cabecalho": CAMPOS_ENTRADA.copy(),
        "ausentes": [],
        "desconhecidos": [],
        "duplicados": [],
        "valido": True
    },
    {
        "id": "T02",
        "descricao": "Campo obrigatorio ausente",
        "cabecalho": [
            campo for campo in CAMPOS_ENTRADA
            if campo != "quantidade"
        ],
        "ausentes": ["quantidade"],
        "desconhecidos": [],
        "duplicados": [],
        "valido": False
    },
    {
        "id": "T03",
        "descricao": "Campo desconhecido",
        "cabecalho": CAMPOS_ENTRADA + ["desconto"],
        "ausentes": [],
        "desconhecidos": ["desconto"],
        "duplicados": [],
        "valido": False
    },
    {
        "id": "T04",
        "descricao": "Campo duplicado",
        "cabecalho": CAMPOS_ENTRADA + ["produto"],
        "ausentes": [],
        "desconhecidos": [],
        "duplicados": ["produto"],
        "valido": False
    },
    {
        "id": "T05",
        "descricao": "Multiplas divergencias",
        "cabecalho": [
            campo for campo in CAMPOS_ENTRADA
            if campo != "quantidade"
        ] + ["desconto", "produto"],
        "ausentes": ["quantidade"],
        "desconhecidos": ["desconto"],
        "duplicados": ["produto"],
        "valido": False
    },
    {
        "id": "T06",
        "descricao": "Cabecalho vazio",
        "cabecalho": [],
        "ausentes": sorted(CAMPOS_OBRIGATORIOS),
        "desconhecidos": [],
        "duplicados": [],
        "valido": False
    },
    {
        "id": "T07",
        "descricao": "Ordem diferente das colunas",
        "cabecalho": list(reversed(CAMPOS_ENTRADA)),
        "ausentes": [],
        "desconhecidos": [],
        "duplicados": [],
        "valido": True
    }
]

print("\n" + "=" * 50)
print("TESTES DO CONTRATO ESTRUTURAL")
print("=" * 50)

resultados_testes = []

# Executa os cenários e compara os diagnósticos.
for cenario in cenarios_teste:

    resultado = validar_cabecalho(cenario["cabecalho"])

    teste_aprovado = (
        resultado["campos_ausentes"] == cenario["ausentes"]
        and resultado["campos_desconhecidos"] == cenario["desconhecidos"]
        and resultado["campos_duplicados"] == cenario["duplicados"]
        and resultado["estrutura_valida"] == cenario["valido"]
    )

    resultados_testes.append({
        "id": cenario["id"],
        "descricao": cenario["descricao"],
        "aprovado": teste_aprovado
    })

    status = "APROVADO" if teste_aprovado else "REPROVADO"

    print(f"\n{cenario['id']} - {cenario['descricao']}")
    print(f"Validade esperada: {cenario['valido']}")
    print(f"Validade obtida: {resultado['estrutura_valida']}")
    print(f"Ausentes: {resultado['campos_ausentes']}")
    print(f"Desconhecidos: {resultado['campos_desconhecidos']}")
    print(f"Duplicados: {resultado['campos_duplicados']}")
    print(f"Resultado: {status}")

# Consolida os indicadores de execução dos testes.
total_testes = len(resultados_testes)

testes_aprovados = sum(
    1 for teste in resultados_testes
    if teste["aprovado"]
)

testes_reprovados = total_testes - testes_aprovados

taxa_sucesso = (
    testes_aprovados / total_testes * 100
    if total_testes > 0
    else 0.0
)

print("\n" + "=" * 50)
print("RELATORIO DE TESTES ESTRUTURAIS")
print("=" * 50)

print(f"Total de testes: {total_testes}")
print(f"Testes aprovados: {testes_aprovados}")
print(f"Testes reprovados: {testes_reprovados}")
print(f"Taxa de sucesso: {taxa_sucesso:.2f}%")

print("=" * 50)


# Etapa 2 - Atividade 3
# Objetivo: bloquear fontes incompatíveis com o contrato de dados.


class ErroContratoDados(Exception):
    """Representa uma violação do contrato estrutural."""


def garantir_contrato(cabecalho):
    """Autoriza a estrutura ou lança uma exceção personalizada."""

    resultado = validar_cabecalho(cabecalho)

    if not resultado["estrutura_valida"]:

        # Consolida as divergências em uma mensagem de diagnóstico.
        divergencias = []

        for categoria in (
            "campos_ausentes",
            "campos_desconhecidos",
            "campos_duplicados"
        ):
            if resultado[categoria]:
                campos = ", ".join(resultado[categoria])
                divergencias.append(f"{categoria}: {campos}")

        mensagem = " | ".join(divergencias)

        raise ErroContratoDados(mensagem)

    return resultado


print("\n" + "=" * 50)
print("VALIDACAO PREVENTIVA DO PIPELINE")
print("=" * 50)

# Verifica o contrato da fonte real.
try:
    garantir_contrato(cabecalho_real)
    print("Fonte real: AUTORIZADA")

except ErroContratoDados as erro:
    print("Fonte real: BLOQUEADA")
    print(f"Motivo: {erro}")


# Simula uma fonte com múltiplas divergências estruturais.
cabecalho_invalido = [
    campo
    for campo in CAMPOS_ENTRADA
    if campo != "quantidade"
] + ["desconto", "produto"]

processamento_autorizado = False

try:
    garantir_contrato(cabecalho_invalido)

    processamento_autorizado = True

except ErroContratoDados as erro:
    print("\nFonte simulada: BLOQUEADA")
    print(f"Motivo: {erro}")

print(f"\nProcessamento autorizado: {processamento_autorizado}")

print("=" * 50)



# Etapa 3 - Atividade 1
# Objetivo: configurar o registro de eventos operacionais.

import logging


CONFIGURACAO["arquivo_log"] = DIRETORIO_BASE / "pipeline_etl.log"


def configurar_logger(caminho_log):
    """Configura o registro de eventos no terminal e em arquivo."""

    logger = logging.getLogger("novavarejo.etl")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    # Evita a duplicação de handlers em novas configurações.
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    formatador = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Configura as saídas persistente e interativa.
    handler_arquivo = logging.FileHandler(
        caminho_log,
        mode="a",
        encoding="utf-8"
    )

    handler_terminal = logging.StreamHandler()

    for handler in (handler_arquivo, handler_terminal):
        handler.setLevel(logging.INFO)
        handler.setFormatter(formatador)
        logger.addHandler(handler)

    return logger


print("\n" + "=" * 50)
print("CONFIGURACAO DE LOGGING")
print("=" * 50, flush=True)

logger = configurar_logger(CONFIGURACAO["arquivo_log"])

# Emite eventos controlados para validar a configuração.
logger.debug("Mensagem de depuracao")
logger.info("Sistema de logging inicializado")
logger.warning("Evento de advertencia simulado")
logger.error("Evento de erro simulado")
logger.critical("Evento critico simulado")

print(f"\nArquivo de log: {CONFIGURACAO['arquivo_log'].name}")
print(f"Arquivo criado: {CONFIGURACAO['arquivo_log'].is_file()}")
print(f"Handlers configurados: {len(logger.handlers)}")
print(f"Nivel minimo: {logging.getLevelName(logger.level)}")

print("=" * 50)


# Etapa 3 - Atividade 2
# Objetivo: integrar o logging à validação estrutural.


def validar_fonte_com_log(nome_fonte, cabecalho, logger):
    """Valida o contrato e registra os eventos da operação."""

    logger.info(
        "Inicio da validacao estrutural | fonte=%s",
        nome_fonte
    )

    try:
        resultado = garantir_contrato(cabecalho)

    except ErroContratoDados as erro:

        logger.error(
            "Fonte bloqueada | fonte=%s | motivo=%s",
            nome_fonte,
            erro
        )

        return False

    logger.info(
        "Fonte autorizada | fonte=%s | campos=%d",
        nome_fonte,
        resultado["total_recebido"]
    )

    return True


print("\n" + "=" * 50)
print("LOGGING OPERACIONAL DO CONTRATO")
print("=" * 50, flush=True)

# Executa a validação da fonte real.
fonte_real_autorizada = validar_fonte_com_log(
    CONFIGURACAO["origem"].name,
    cabecalho_real,
    logger
)

# Verifica o comportamento diante de uma fonte simulada.
fonte_simulada_autorizada = validar_fonte_com_log(
    "fonte_simulada",
    cabecalho_invalido,
    logger
)

# Consolida os resultados da validação.
total_fontes = 2

fontes_autorizadas = sum([
    fonte_real_autorizada,
    fonte_simulada_autorizada
])

fontes_bloqueadas = total_fontes - fontes_autorizadas

logger.info(
    "Validacao encerrada | total=%d | autorizadas=%d | bloqueadas=%d",
    total_fontes,
    fontes_autorizadas,
    fontes_bloqueadas
)

print(f"\nFontes verificadas: {total_fontes}")
print(f"Fontes autorizadas: {fontes_autorizadas}")
print(f"Fontes bloqueadas: {fontes_bloqueadas}")

print("=" * 50)



# Etapa 3 - Atividade 3
# Objetivo: identificar execuções e monitorar sua duração.

from uuid import uuid4
from time import perf_counter


class LoggerExecucao(logging.LoggerAdapter):
    """Acrescenta o identificador às mensagens da execução."""

    def process(self, msg, kwargs):
        return f"run_id={self.extra['run_id']} | {msg}", kwargs


def executar_validacao_monitorada(nome_fonte, cabecalho, logger):
    """Executa a validação com rastreabilidade e medição de tempo."""

    run_id = str(uuid4())
    inicio = perf_counter()

    # Contextualiza os eventos sem criar novos handlers.
    logger_execucao = LoggerExecucao(
        logger,
        {"run_id": run_id}
    )

    logger_execucao.info(
        "Execucao iniciada | fonte=%s",
        nome_fonte
    )

    autorizado = validar_fonte_com_log(
        nome_fonte,
        cabecalho,
        logger_execucao
    )

    duracao = perf_counter() - inicio
    status = "AUTORIZADA" if autorizado else "BLOQUEADA"

    logger_execucao.info(
        "Execucao encerrada | status=%s | duracao=%.6f s",
        status,
        duracao
    )

    return {
        "run_id": run_id,
        "fonte": nome_fonte,
        "autorizado": autorizado,
        "status": status,
        "duracao_segundos": duracao
    }


print("\n" + "=" * 50)
print("MONITORAMENTO DAS EXECUCOES")
print("=" * 50, flush=True)

# Executa os cenários com identificadores independentes.
execucoes = [
    executar_validacao_monitorada(
        CONFIGURACAO["origem"].name,
        cabecalho_real,
        logger
    ),
    executar_validacao_monitorada(
        "fonte_simulada",
        cabecalho_invalido,
        logger
    )
]

print("\nRELATORIO DE EXECUCOES")

for execucao in execucoes:
    print(f"\nRun ID: {execucao['run_id']}")
    print(f"Fonte: {execucao['fonte']}")
    print(f"Status: {execucao['status']}")
    print(f"Duracao: {execucao['duracao_segundos']:.6f} s")

# Audita a unicidade dos identificadores e as durações.
identificadores = {
    execucao["run_id"]
    for execucao in execucoes
}

ids_unicos = len(identificadores) == len(execucoes)

duracoes_validas = all(
    execucao["duracao_segundos"] >= 0
    for execucao in execucoes
)

print(f"\nTotal de execucoes: {len(execucoes)}")
print(f"Identificadores unicos: {ids_unicos}")
print(f"Duracoes validas: {duracoes_validas}")

print("=" * 50)


# Etapa 4 - Atividade 1
# Objetivo: tratar falhas operacionais e controlar o encerramento.


def validar_arquivo_monitorado(caminho, logger):
    """Valida uma fonte CSV com tratamento centralizado de falhas."""

    run_id = str(uuid4())
    inicio = perf_counter()

    logger_execucao = LoggerExecucao(
        logger,
        {"run_id": run_id}
    )

    status = "FALHA"
    tipo_erro = None
    motivo = None

    logger_execucao.info(
        "Execucao iniciada | fonte=%s",
        caminho.name
    )

    try:
        # Recupera o cabeçalho diretamente da fonte.
        with open(
            caminho,
            mode="r",
            encoding=CONFIGURACAO["codificacao"],
            newline=""
        ) as arquivo:

            leitor = csv.reader(
                arquivo,
                delimiter=CONFIGURACAO["delimitador"]
            )

            cabecalho = next(leitor, [])

        garantir_contrato(cabecalho)

        status = "AUTORIZADA"

        logger_execucao.info(
            "Contrato estrutural aprovado | campos=%d",
            len(cabecalho)
        )

    except ErroContratoDados as erro:
        status = "BLOQUEADA"
        tipo_erro = type(erro).__name__
        motivo = str(erro)

        logger_execucao.error(
            "Contrato violado | motivo=%s",
            motivo
        )

    except (OSError, UnicodeError, csv.Error) as erro:
        tipo_erro = type(erro).__name__
        motivo = str(erro)

        logger_execucao.error(
            "Falha operacional | tipo=%s | motivo=%s",
            tipo_erro,
            motivo
        )

    except Exception as erro:
        tipo_erro = type(erro).__name__
        motivo = str(erro)

        logger_execucao.exception(
            "Falha inesperada | tipo=%s",
            tipo_erro
        )

    finally:
        # Registra o encerramento independentemente do resultado.
        duracao = perf_counter() - inicio

        logger_execucao.info(
            "Execucao encerrada | status=%s | duracao=%.6f s",
            status,
            duracao
        )

    return {
        "run_id": run_id,
        "fonte": caminho.name,
        "status": status,
        "tipo_erro": tipo_erro,
        "motivo": motivo,
        "duracao_segundos": duracao
    }


print("\n" + "=" * 50)
print("TRATAMENTO CENTRALIZADO DE EXCECOES")
print("=" * 50, flush=True)

# Define uma fonte inexistente sem modificar os arquivos atuais.
caminho_inexistente = (
    DIRETORIO_BASE / f"fonte_inexistente_{uuid4().hex}.csv"
)

resultados_operacionais = [
    validar_arquivo_monitorado(
        CONFIGURACAO["origem"],
        logger
    ),
    validar_arquivo_monitorado(
        caminho_inexistente,
        logger
    )
]

print("\nRELATORIO DE FALHAS OPERACIONAIS")

for resultado in resultados_operacionais:
    print(f"\nFonte: {resultado['fonte']}")
    print(f"Run ID: {resultado['run_id']}")
    print(f"Status: {resultado['status']}")
    print(f"Tipo de erro: {resultado['tipo_erro']}")
    print(f"Motivo: {resultado['motivo']}")
    print(f"Duracao: {resultado['duracao_segundos']:.6f} s")

# Consolida os estados das execuções monitoradas.
resumo_operacional = Counter(
    resultado["status"]
    for resultado in resultados_operacionais
)

print("\nINDICADORES OPERACIONAIS")
print(f"Total de execucoes: {len(resultados_operacionais)}")
print(f"Autorizadas: {resumo_operacional['AUTORIZADA']}")
print(f"Bloqueadas: {resumo_operacional['BLOQUEADA']}")
print(f"Falhas: {resumo_operacional['FALHA']}")

print("=" * 50)