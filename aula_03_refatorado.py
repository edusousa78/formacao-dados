# MENTORIA PROFISSIONAL EM DADOS
# Modulo 1 - Aula 03
# Relatorio empresarial de faturamento

empresa = "NovaVarejo Brasil"

lojas = {
    "Alphaville": [1500, 2300, 1800],
    "Barueri": [2000, 2500, 3000],
    "Osasco": [1200, 1800, 2400]
}

# Transformacao dos dados

faturamento_lojas = {}

for nome_loja, vendas in lojas.items():
    faturamento_lojas[nome_loja] = sum(vendas)

# Calculo dos indicadores

faturamento_geral = sum(faturamento_lojas.values())

loja_destaque = max(
    faturamento_lojas,
    key=faturamento_lojas.get
)

loja_menor_faturamento = min(
    faturamento_lojas,
    key=faturamento_lojas.get
)

# Apresentacao do relatorio

print("=" * 50)
print("RELATORIO GERENCIAL DE FATURAMENTO")
print("=" * 50)

print(f"Empresa: {empresa}")
print(f"Lojas cadastradas: {len(lojas)}")

print("=" * 50)
print("DESEMPENHO POR LOJA")
print("=" * 50)

soma_percentuais = 0

for nome_loja, faturamento in faturamento_lojas.items():

    participacao = (faturamento / faturamento_geral) * 100

    soma_percentuais += participacao

    print(f"Loja: {nome_loja}")
    print(f"Faturamento: R$ {faturamento:.2f}")
    print(f"Participacao: {participacao:.2f}%")
    print("-" * 50)

print("INDICADORES CONSOLIDADOS")
print("=" * 50)

print(f"Faturamento geral: R$ {faturamento_geral:.2f}")

print(f"Loja destaque: {loja_destaque}")
print(f"Maior faturamento: R$ {faturamento_lojas[loja_destaque]:.2f}")

print(f"Loja com menor faturamento: {loja_menor_faturamento}")
print(f"Menor faturamento: R$ {faturamento_lojas[loja_menor_faturamento]:.2f}")

print("=" * 50)
print("VALIDACAO DOS INDICADORES")
print("=" * 50)

if abs(soma_percentuais - 100) < 0.01:
    print("Validacao: OK")
else:
    print("Validacao: ERRO")

print(f"Soma dos percentuais: {soma_percentuais:.2f}%")