
# MENTORIA PROFISSIONAL EM DADOS
# Modulo 1 - Aula 02
# Etapa 2: Reutilizacao de funcoes

empresa = "NovaVarejo Brasil"

# Vendas das tres lojas
vendas_alphaville = [1500, 2300, 1800]
vendas_barueri = [2000, 2500, 3000]
vendas_osasco = [1200, 1800, 2400]


# Funcoes desenvolvidas na Etapa 1
def calcular_faturamento(lista_vendas):
    total = sum(lista_vendas)
    return total


def calcular_media(lista_vendas):
    if len(lista_vendas) == 0:
        raise ValueError("A lista de vendas está vazia. Não é possível calcular a média.")
    total = sum(lista_vendas)
    quantidade_dias = len(lista_vendas)
    media = total / quantidade_dias
    return media



def exibir_relatorio_loja(nome_loja, lista_vendas):
    faturamento = calcular_faturamento(lista_vendas)
    media = calcular_media(lista_vendas)

    print(f"{nome_loja} - Faturamento: R$ {faturamento:.2f}")
    print(f"{nome_loja} - Media diaria: R$ {media:.2f}")



# Relatorio comercial
print("=" * 40)
print(f"RELATORIO COMERCIAL - {empresa}")
print("=" * 40)

exibir_relatorio_loja("Alphaville", vendas_alphaville)
exibir_relatorio_loja("Barueri", vendas_barueri)
exibir_relatorio_loja("Osasco", vendas_osasco)


vendas_nova_loja = [1000, 2000, 3000]

try:
    media_nova_loja = calcular_media(vendas_nova_loja)
    print(f"Nova loja - Media diaria: R$ {media_nova_loja:.2f}")
except ValueError as erro:
    print(f"Nova loja - Erro: {erro}")