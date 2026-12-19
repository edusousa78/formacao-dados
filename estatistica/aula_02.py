# NovaVarejo Brasil | Formação em Estatística
# Aula 02: medidas de tendência central

# Cálculo do faturamento médio diário da loja Barueri

faturamentos = [2100, 2800, 1900, 3400, 3800]

faturamento_total = sum(faturamentos)
quantidade_observacoes = len(faturamentos)
media = faturamento_total / quantidade_observacoes

print(f"Quantidade de observações: {quantidade_observacoes}")
print(f"Faturamento total: R$ {faturamento_total:.2f}")
print(f"Média: R$ {media:.2f}")

# Cálculo da mediana do faturamento da loja Osasco

from statistics import median

faturamento_osasco = [1700, 2500, 3400, 1900, 2800, 3800]
quantidade_observacoes = len(faturamento_osasco)
mediana_faturamento = median(faturamento_osasco)


print(f"Quantidade de observações: {quantidade_observacoes}")
print(f"Mediana: R$ {mediana_faturamento:.2f}")
