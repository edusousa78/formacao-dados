# Mentoria Profissional em Dados
# Empresa: NovaVarejo Brasil
# Objetivo: automatizar os testes do contrato estrutural.

import pytest

from pipeline_etl import (
    CAMPOS_ENTRADA,
    ErroContratoDados,
    validar_cabecalho,
    garantir_contrato
)


# Referência independente do contrato esperado.
CAMPOS_ESPERADOS = [
    "id_venda",
    "loja",
    "produto",
    "categoria",
    "quantidade",
    "preco_unitario"
]


def test_esquema_entrada():
    """Verifica a definição do esquema de entrada."""

    assert CAMPOS_ENTRADA == CAMPOS_ESPERADOS


# Valida diferentes estruturas de cabeçalho.
@pytest.mark.parametrize(
    "cabecalho, ausentes, desconhecidos, duplicados, valido",
    [
        (
            CAMPOS_ESPERADOS.copy(),
            [], [], [], True
        ),
        (
            CAMPOS_ESPERADOS[:-2] + ["preco_unitario"],
            ["quantidade"], [], [], False
        ),
        (
            CAMPOS_ESPERADOS + ["desconto"],
            [], ["desconto"], [], False
        ),
        (
            CAMPOS_ESPERADOS + ["produto"],
            [], [], ["produto"], False
        ),
        (
            CAMPOS_ESPERADOS[:-2]
            + ["preco_unitario", "desconto", "produto"],
            ["quantidade"], ["desconto"], ["produto"], False
        ),
        (
            [],
            sorted(CAMPOS_ESPERADOS), [], [], False
        ),
        (
            CAMPOS_ESPERADOS[::-1],
            [], [], [], True
        )
    ],
    ids=[
        "cabecalho_correto",
        "campo_ausente",
        "campo_desconhecido",
        "campo_duplicado",
        "multiplas_divergencias",
        "cabecalho_vazio",
        "ordem_alterada"
    ]
)
def test_validar_cabecalho(
    cabecalho, ausentes, desconhecidos, duplicados, valido
):
    """Compara os diagnósticos obtidos com os esperados."""

    resultado = validar_cabecalho(cabecalho)

    assert resultado["total_esperado"] == 6
    assert resultado["total_recebido"] == len(cabecalho)
    assert resultado["campos_ausentes"] == ausentes
    assert resultado["campos_desconhecidos"] == desconhecidos
    assert resultado["campos_duplicados"] == duplicados
    assert resultado["estrutura_valida"] is valido


def test_contrato_autorizado():
    """Confirma a autorização de um cabeçalho válido."""

    resultado = garantir_contrato(CAMPOS_ESPERADOS.copy())

    assert resultado["estrutura_valida"] is True


def test_contrato_bloqueado():
    """Confirma o bloqueio e o diagnóstico de um contrato inválido."""

    cabecalho_invalido = [
        campo
        for campo in CAMPOS_ESPERADOS
        if campo != "quantidade"
    ] + ["desconto", "produto"]

    with pytest.raises(ErroContratoDados) as excecao:
        garantir_contrato(cabecalho_invalido)

    mensagem = str(excecao.value)

    assert "campos_ausentes: quantidade" in mensagem
    assert "campos_desconhecidos: desconto" in mensagem
    assert "campos_duplicados: produto" in mensagem