# NovaVarejo Brasil | Formação em Estatística
# Aula 04: medidas de posição

# Cálculo dos quartis do faturamento da loja Osasco

from statistics import median
from math import ceil

faturamentos = [5400, 2800, 4600, 1800, 6200, 3400, 5000, 4000]

faturamentos_ordenados = sorted(faturamentos)

meio = len(faturamentos_ordenados) // 2
metade_inferior = faturamentos_ordenados[:meio]
metade_superior = faturamentos_ordenados[meio:]

q1 = median(metade_inferior)
q2 = median(faturamentos_ordenados)
q3 = median(metade_superior)

print(f"Faturamentos ordenados: {faturamentos_ordenados}")
print(f"Q1 (1º quartil): R$ {q1:.2f}")
print(f"Q2 (2º quartil / mediana): R$ {q2:.2f}")
print(f"Q3 (3º quartil): R$ {q3:.2f}")

# Cálculo do percentil 90 do faturamento da loja Alphaville

faturamentos_alphaville = [ 5200, 2800, 6800, 3600, 4400, 5800, 2200, 7600, 4000, 6400, 3200, 4800 ]

percentil = 90

faturamentos_alphaville_ordenados = sorted(faturamentos_alphaville)

posicao = ceil((percentil / 100) * len(faturamentos_alphaville_ordenados))
p90 = faturamentos_alphaville_ordenados[posicao - 1]

print(f"Faturamentos ordenados: {faturamentos_alphaville_ordenados}")
print(f"Posição do P90: {posicao}")
print(f"P90 do faturamento da loja Alphaville: R$ {p90:.2f}")

# Cálculo do intervalo interquartil do faturamento da loja Osasco

faturamentos_osasco = [4600, 2400, 5800, 3200,6800, 1800, 4200, 3600]

faturamentos_osasco_ordenados = sorted(faturamentos_osasco)

meio_osasco = len(faturamentos_osasco_ordenados) // 2
q1_osasco = median(faturamentos_osasco_ordenados[:meio_osasco])
q3_osasco = median(faturamentos_osasco_ordenados[meio_osasco:])
iqr_osasco = q3_osasco - q1_osasco

print(f"Faturamentos ordenados: {faturamentos_osasco_ordenados}")
print(f"Q1 (1º quartil): R$ {q1_osasco:.2f}")
print(f"Q3 (3º quartil): R$ {q3_osasco:.2f}")
print(f"IQR (Intervalo Interquartil): R$ {iqr_osasco:.2f}")

# Identificação de outliers no faturamento da loja Barueri

faturamentos_barueri = [4600, 3200, 18000, 3800, 4200, 5000, 400, 3600, 4400, 4000]

faturamentos_barueri_ordenados = sorted(faturamentos_barueri)

meio_barueri = len(faturamentos_barueri_ordenados) // 2
q1_barueri = median(faturamentos_barueri_ordenados[:meio_barueri])
q3_barueri = median(faturamentos_barueri_ordenados[meio_barueri:])
iqr_barueri = q3_barueri - q1_barueri

limite_inferior = q1_barueri - 1.5 * iqr_barueri
limite_superior = q3_barueri + 1.5 * iqr_barueri

outliers_barueri = []
for faturamento in faturamentos_barueri:
    if faturamento < limite_inferior or faturamento > limite_superior:
        outliers_barueri.append(faturamento)

print(f"Faturamentos ordenados Barueri: {faturamentos_barueri_ordenados}")
print(f"Q1 Barueri: R$ {q1_barueri:.2f}")
print(f"Q3 Barueri: R$ {q3_barueri:.2f}")
print(f"IQR Barueri: R$ {iqr_barueri:.2f}")
print(f"Limite inferior: R$ {limite_inferior:.2f}")
print(f"Limite superior: R$ {limite_superior:.2f}")
print(f"Outliers identificados: {outliers_barueri}")
print(f"Quantidade de outliers: {len(outliers_barueri)}")