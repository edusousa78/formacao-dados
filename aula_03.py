# MENTORIA PROFISSIONAL EM DADOS
# Modulo 1 - Aula 03
# Etapa 1: Dicionarios

empresa = "NovaVarejo Brasil"

lojas = {
    "Alphaville": [1500, 2300, 1800],
    "Barueri": [2000, 2500, 3000],
    "Osasco": [1200, 1800, 2400]
}

print(f"Empresa: {empresa}")
print(f"Lojas Cadastradas: {len(lojas)}")

for nome_loja, vendas in lojas.items():
    print(f"Loja: {nome_loja} - Vendas: {vendas}")

print("=" * 40)
print("FATURAMENTO POR LOJA")
print("=" * 40)

for nome_loja, vendas in lojas.items():
    faturamento = sum(vendas)
    print(f"{nome_loja}: R$ {faturamento:.2f}")



print("=" * 40)
print("FATURAMENTO CONSOLIDADO")
print("=" * 40)

faturamento_geral = 0

for nome_loja, vendas in lojas.items():
    faturamento_geral += sum(vendas)

print(f"Faturamento geral: R$ {faturamento_geral:.2f}")


print("=" * 40)
print("LOJA COM MAIOR FATURAMENTO")
print("=" * 40)

maior_faturamento = 0
loja_destaque = ""

for nome_loja, vendas in lojas.items():
    faturamento = sum(vendas)
    if faturamento > maior_faturamento:
        maior_faturamento = faturamento
        loja_destaque = nome_loja
print(f"Loja destaque: {loja_destaque}")
print(f"Faturamento: R$ {maior_faturamento:.2f}")

print("=" * 40)
print("LOJA COM MENOR FATURAMENTO")
print("=" * 40)

menor_faturamento = float("inf")
loja_menor_faturamento = ""

for nome_loja, vendas in lojas.items():
    faturamento = sum(vendas)
    if faturamento < menor_faturamento:
        menor_faturamento = faturamento
        loja_menor_faturamento = nome_loja

print(f"Loja com menor faturamento: {loja_menor_faturamento}")
print(f"Faturamento: R$ {menor_faturamento:.2f}")

print("=" * 40)
print("PARTICIPACAO PERCENTUAL POR LOJA")
print("=" * 40)

for nome_loja, vendas in lojas.items():
    faturamento = sum(vendas)
    participacao = (faturamento / faturamento_geral) * 100

    print(f"{nome_loja}: {participacao:.2f}%")

print("=" * 40)
print("VALIDACAO DOS INDICADORES")
print("=" * 40)

soma_percentuais = 0
for nome_loja, vendas in lojas.items():
    faturamento = sum(vendas)
    participacao = (faturamento / faturamento_geral) * 100
    soma_percentuais += participacao

if abs(soma_percentuais - 100) < 0.01:
    print("Validação: Ok")
else:
    print("Validação: Erro")

print(f"Soma dos percentuais: {soma_percentuais:.2f}%")

print("=" * 40)
print("DICIONARIO COM FATURAMENTO")
print("=" * 40)

faturamento_lojas = {}

for nome_loja, vendas in lojas.items():
    faturamento_lojas[nome_loja] = sum(vendas)

print(faturamento_lojas)


print("=" * 40)
print("FATURAMENTO CONSOLIDADO REFATORADO")
print("=" * 40)

faturamento_refatorado = sum(faturamento_lojas.values())

print(f"Faturamento geral: R$ {faturamento_refatorado:.2f}")

if faturamento_refatorado == faturamento_geral:
    print("Validação da refatoração: Ok")
else:
    print("Validação da refatoração: Erro")