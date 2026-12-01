# Mentoria Profissional em Dados
# Módulo 01 - Aula 06 - Etapa 6
# Empresa: NovaVarejo Brasil
# Objetivo: consolidar um pipeline ETL monitorado e reutilizável.

import csv
import math
import logging

from pathlib import Path
from collections import Counter
from uuid import uuid4
from time import perf_counter


DIRETORIO_BASE = Path(__file__).resolve().parent

CONFIGURACAO = {
    "empresa": "NovaVarejo Brasil",
    "versao": "1.0.0",
    "codificacao": "utf-8",
    "delimitador": ";",
    "origem": DIRETORIO_BASE / "vendas_teste_etl.csv",
    "destino_validas": DIRETORIO_BASE / "pipeline_validas.csv",
    "destino_rejeitadas": DIRETORIO_BASE / "pipeline_rejeitadas.csv",
    "arquivo_log": DIRETORIO_BASE / "pipeline_etl.log"
}

ESQUEMA_ENTRADA = {
    "id_venda": {"tipo": int, "obrigatorio": True},
    "loja": {"tipo": str, "obrigatorio": True},
    "produto": {"tipo": str, "obrigatorio": True},
    "categoria": {"tipo": str, "obrigatorio": True},
    "quantidade": {"tipo": int, "obrigatorio": True},
    "preco_unitario": {"tipo": float, "obrigatorio": True}
}

CAMPOS_ENTRADA = list(ESQUEMA_ENTRADA)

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


class ErroContratoDados(Exception):
    """Representa uma violação do contrato estrutural."""


class LoggerExecucao(logging.LoggerAdapter):
    """Acrescenta o Run ID aos eventos operacionais."""

    def process(self, msg, kwargs):
        return f"run_id={self.extra['run_id']} | {msg}", kwargs


def configurar_logger(caminho_log):
    """Configura o logging persistente e interativo."""

    logger = logging.getLogger("novavarejo.etl")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    formatador = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    handlers = [
        logging.FileHandler(
            caminho_log,
            mode="a",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]

    for handler in handlers:
        handler.setLevel(logging.INFO)
        handler.setFormatter(formatador)
        logger.addHandler(handler)

    return logger


def validar_cabecalho(cabecalho):
    """Compara o cabeçalho recebido com o contrato esperado."""

    ausentes = sorted(
        set(CAMPOS_OBRIGATORIOS) - set(cabecalho)
    )

    desconhecidos = sorted(
        set(cabecalho) - set(CAMPOS_ENTRADA)
    )

    duplicados = sorted(
        campo
        for campo, quantidade in Counter(cabecalho).items()
        if quantidade > 1
    )

    return {
        "total_esperado": len(CAMPOS_ENTRADA),
        "total_recebido": len(cabecalho),
        "campos_ausentes": ausentes,
        "campos_desconhecidos": desconhecidos,
        "campos_duplicados": duplicados,
        "estrutura_valida": not (
            ausentes or desconhecidos or duplicados
        )
    }


def garantir_contrato(cabecalho):
    """Bloqueia fontes incompatíveis com o esquema."""

    resultado = validar_cabecalho(cabecalho)

    if not resultado["estrutura_valida"]:
        divergencias = []

        for categoria in (
            "campos_ausentes",
            "campos_desconhecidos",
            "campos_duplicados"
        ):
            if resultado[categoria]:
                campos = ", ".join(resultado[categoria])
                divergencias.append(f"{categoria}: {campos}")

        raise ErroContratoDados(" | ".join(divergencias))

    return resultado


def extrair_dados(caminho):
    """Valida a estrutura e carrega os registros da fonte."""

    with open(
        caminho,
        mode="r",
        encoding=CONFIGURACAO["codificacao"],
        newline=""
    ) as arquivo:

        leitor = csv.DictReader(
            arquivo,
            delimiter=CONFIGURACAO["delimitador"],
            strict=True
        )

        garantir_contrato(leitor.fieldnames or [])

        return list(leitor)


def transformar_dados(dados):
    """Converte, valida e separa os registros recebidos."""

    validos = []
    rejeitados = []

    for registro in dados:

        # Converte os campos conforme o esquema de entrada.
        try:
            if None in registro:
                raise ValueError("Registro com colunas excedentes")

            venda = {}

            for campo, propriedades in ESQUEMA_ENTRADA.items():
                valor = registro[campo]

                if valor is None:
                    raise ValueError(f"Campo ausente: {campo}")

                venda[campo] = propriedades["tipo"](valor)

        except (ValueError, TypeError, KeyError) as erro:
            rejeicao = {
                campo: registro.get(campo)
                for campo in CAMPOS_ENTRADA
            }

            rejeicao["etapa_rejeicao"] = "Conversao"
            rejeicao["motivo"] = str(erro)

            rejeitados.append(rejeicao)
            continue

        # Aplica as regras de negócio.
        erros = []

        if venda["id_venda"] <= 0:
            erros.append("Identificador invalido")

        for campo in ("loja", "produto", "categoria"):
            if not venda[campo].strip():
                erros.append(f"Campo nao informado: {campo}")

        if venda["quantidade"] <= 0:
            erros.append("Quantidade deve ser positiva")

        if (
            not math.isfinite(venda["preco_unitario"])
            or venda["preco_unitario"] <= 0
        ):
            erros.append("Preco unitario invalido")

        if erros:
            rejeicao = registro.copy()
            rejeicao["etapa_rejeicao"] = "Regra de negocio"
            rejeicao["motivo"] = " | ".join(erros)

            rejeitados.append(rejeicao)
            continue

        venda["valor_total"] = round(
            venda["quantidade"] * venda["preco_unitario"],
            2
        )

        validos.append(venda)

    return validos, rejeitados


def carregar_dados(dados, caminho, campos):
    """Persiste os registros em um arquivo CSV."""

    caminho.parent.mkdir(parents=True, exist_ok=True)

    with open(
        caminho,
        mode="w",
        encoding=CONFIGURACAO["codificacao"],
        newline=""
    ) as arquivo:

        escritor = csv.DictWriter(
            arquivo,
            fieldnames=campos,
            delimiter=CONFIGURACAO["delimitador"]
        )

        escritor.writeheader()
        escritor.writerows(dados)

    return len(dados)


def verificar_persistencia(dados, caminho, campos):
    """Confere o cabeçalho e os registros efetivamente gravados."""

    with open(
        caminho,
        mode="r",
        encoding=CONFIGURACAO["codificacao"],
        newline=""
    ) as arquivo:

        leitor = csv.DictReader(
            arquivo,
            delimiter=CONFIGURACAO["delimitador"]
        )

        if leitor.fieldnames != campos:
            return False

        registros_gravados = list(leitor)

    registros_esperados = [
        {
            campo: (
                "" if registro.get(campo) is None
                else str(registro[campo])
            )
            for campo in campos
        }
        for registro in dados
    ]

    return registros_gravados == registros_esperados


def executar_pipeline(
    origem,
    destino_validas,
    destino_rejeitadas,
    logger
):
    """Orquestra o ETL com rastreabilidade e controle de falhas."""

    run_id = str(uuid4())
    inicio = perf_counter()

    log = LoggerExecucao(logger, {"run_id": run_id})

    relatorio = {
        "run_id": run_id,
        "fonte": origem.name,
        "status": "FALHA",
        "total_recebido": 0,
        "total_validos": 0,
        "total_rejeitados": 0,
        "taxa_aprovacao": 0.0,
        "faturamento": 0.0,
        "conciliacao": False,
        "integridade_validos": False,
        "integridade_rejeitados": False,
        "tipo_erro": None,
        "motivo": None
    }

    log.info("Pipeline iniciado | fonte=%s", origem.name)

    try:
        # Impede a sobrescrita da fonte ou a colisão de destinos.
        caminhos = {
            origem.resolve(),
            destino_validas.resolve(),
            destino_rejeitadas.resolve()
        }

        if len(caminhos) != 3:
            raise ValueError("Origem e destinos devem ser distintos")

        # Extract
        dados = extrair_dados(origem)

        relatorio["total_recebido"] = len(dados)

        log.info(
            "Extracao concluida | registros=%d",
            len(dados)
        )

        # Transform
        validos, rejeitados = transformar_dados(dados)

        relatorio["total_validos"] = len(validos)
        relatorio["total_rejeitados"] = len(rejeitados)

        log.info(
            "Transformacao concluida | validos=%d | rejeitados=%d",
            len(validos),
            len(rejeitados)
        )

        # Load
        carregar_dados(
            validos,
            destino_validas,
            CAMPOS_VALIDAS
        )

        carregar_dados(
            rejeitados,
            destino_rejeitadas,
            CAMPOS_REJEITADAS
        )

        log.info("Carga concluida")

        # Auditoria dos resultados persistidos.
        relatorio["integridade_validos"] = verificar_persistencia(
            validos,
            destino_validas,
            CAMPOS_VALIDAS
        )

        relatorio["integridade_rejeitados"] = verificar_persistencia(
            rejeitados,
            destino_rejeitadas,
            CAMPOS_REJEITADAS
        )

        relatorio["conciliacao"] = (
            len(dados) == len(validos) + len(rejeitados)
        )

        relatorio["faturamento"] = round(
            sum(venda["valor_total"] for venda in validos),
            2
        )

        if dados:
            relatorio["taxa_aprovacao"] = (
                len(validos) / len(dados) * 100
            )

        if not all([
            relatorio["conciliacao"],
            relatorio["integridade_validos"],
            relatorio["integridade_rejeitados"]
        ]):
            raise RuntimeError("Falha na auditoria dos resultados")

        relatorio["status"] = "SUCESSO"

        log.info(
            "Auditoria concluida | faturamento=%.2f",
            relatorio["faturamento"]
        )

    except ErroContratoDados as erro:
        relatorio["status"] = "BLOQUEADO"
        relatorio["tipo_erro"] = type(erro).__name__
        relatorio["motivo"] = str(erro)

        log.error("Contrato violado | motivo=%s", erro)

    except (OSError, UnicodeError, csv.Error, ValueError) as erro:
        relatorio["tipo_erro"] = type(erro).__name__
        relatorio["motivo"] = str(erro)

        log.error("Falha operacional | motivo=%s", erro)

    except Exception as erro:
        relatorio["tipo_erro"] = type(erro).__name__
        relatorio["motivo"] = str(erro)

        log.exception("Falha inesperada")

    finally:
        relatorio["duracao_segundos"] = (
            perf_counter() - inicio
        )

        log.info(
            "Pipeline encerrado | status=%s | duracao=%.6f s",
            relatorio["status"],
            relatorio["duracao_segundos"]
        )

    return relatorio


def main():
    """Executa o pipeline e apresenta o relatório operacional."""

    logger = configurar_logger(CONFIGURACAO["arquivo_log"])

    relatorio = executar_pipeline(
        CONFIGURACAO["origem"],
        CONFIGURACAO["destino_validas"],
        CONFIGURACAO["destino_rejeitadas"],
        logger
    )

    print("\n" + "=" * 50)
    print("RELATORIO OPERACIONAL - NOVAVAREJO BRASIL")
    print("=" * 50)

    for campo, valor in relatorio.items():
        if campo in ("faturamento", "taxa_aprovacao"):
            print(f"{campo}: {valor:.2f}")

        elif campo == "duracao_segundos":
            print(f"{campo}: {valor:.6f}")

        else:
            print(f"{campo}: {valor}")

    print("=" * 50)

    return 0 if relatorio["status"] == "SUCESSO" else 1


if __name__ == "__main__":
    raise SystemExit(main())