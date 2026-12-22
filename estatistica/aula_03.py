# NovaVarejo Brasil | Formação em Estatística
# Aula 03: medidas de dispersão

# Cálculo da amplitude do faturamento da loja Barueri

from statistics import pvariance, variance, pstdev, stdev

faturamentos = [2700, 1900, 3500, 2300, 4200, 3100]
amplitude = max(faturamentos) - min(faturamentos)

print(f"menor faturamento: R$ {min(faturamentos):.2f}")
print(f"maior faturamento: R$ {max(faturamentos):.2f}")
print(f"Amplitude: R$ {amplitude:.2f}")

# Cálculo da variância populacional dos pedidos da loja Barueri

pedidos = [12, 9, 15, 10, 14]
variancia = pvariance(pedidos)
media_pedidos = sum(pedidos) / len(pedidos)

print(f"Média de pedidos: {media_pedidos:.2f}")
print(f"Variância populacional: {variancia:.2f}")

# Cálculo da variância amostral dos pedidos da loja Osasco

pedidos_amostra = [7, 11, 5, 9, 8]
variancia_amostral = variance(pedidos_amostra)
media_amostral = sum(pedidos_amostra) / len(pedidos_amostra)

print(f"Média amostral: {media_amostral:.2f}")
print(f"Variância amostral: {variancia_amostral:.2f}")

# Cálculo do desvio padrão populacional dos pedidos da loja Barueri

pedidos_barueri = [16, 12, 20, 10, 17]

media_barueri = sum(pedidos_barueri) / len(pedidos_barueri)
variancia_barueri = pvariance(pedidos_barueri)
desvio_padrao_barueri = pstdev(pedidos_barueri)

print(f"Média populacional Barueri: {media_barueri:.2f}")
print(f"Variância populacional Barueri: {variancia_barueri:.2f}")
print(f"Desvio padrão populacional Barueri: {desvio_padrao_barueri:.2f}")

# Cálculo do desvio padrão amostral dos pedidos da loja Alphaville

pedidos_alphaville = [22, 18, 26, 14, 20]
media_alphaville = sum(pedidos_alphaville) / len(pedidos_alphaville)
variancia_alphaville = variance(pedidos_alphaville)
desvio_padrao_alphaville = stdev(pedidos_alphaville)

print(f"Média amostral Alphaville: {media_alphaville:.2f}")
print(f"Variância amostral Alphaville: {variancia_alphaville:.2f}")
print(f"Desvio padrão amostral Alphaville: {desvio_padrao_alphaville:.2f}")