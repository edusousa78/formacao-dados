# NovaVarejo Brasil | Formação em Estatística
# Aula 05: Distribuição e visualização de dados

# Cálculo das frequências relativas e acumuladas dos prazos de entrega

import matplotlib.pyplot as plt
from statistics import mean, median
from scipy.stats import skew

# Lista dos prazos de entrega disponíveis.
prazos_entrega = [1, 2, 3, 4, 5]

# Lista com a frequência absoluta de cada prazo.
frequencias_absolutas = [6, 12, 10, 8, 4]

# Soma todas as frequências para obter o total de pedidos.
total_pedidos = sum(frequencias_absolutas)

# Acumula a quantidade de pedidos a cada prazo processado.
frequencia_absoluta_acumulada = 0

print("DISTRIBUIÇÃO DE FREQUÊNCIAS — OSASCO")
print("Prazo | fi | fri (%) | Fi | Fri (%)")

# Percorre simultaneamente prazos e suas frequências absolutas.
for prazo, frequencia_absoluta in zip(prazos_entrega, frequencias_absolutas):
    # Calcula o percentual correspondente à frequência absoluta.
    frequencia_relativa_percentual = frequencia_absoluta / total_pedidos * 100

    # Acrescenta a frequência atual ao acumulado.
    frequencia_absoluta_acumulada += frequencia_absoluta

    # Calcula o percentual acumulado até o prazo atual.
    frequencia_relativa_acumulada_percentual = (
        frequencia_absoluta_acumulada / total_pedidos * 100
    )

    print(
        f"{prazo} | {frequencia_absoluta} | "
        f"{frequencia_relativa_percentual:.2f}% | "
        f"{frequencia_absoluta_acumulada} | "
        f"{frequencia_relativa_acumulada_percentual:.2f}%"
    )

# Exibe o total e confirma se o acumulado final corresponde a ele.
print(f"Total de pedidos: {total_pedidos}")
print(
    "Validação do acumulado: "
    f"{frequencia_absoluta_acumulada} == {total_pedidos} -> "
    f"{frequencia_absoluta_acumulada == total_pedidos}"
)

# Distribuição de frequências por classes do faturamento da loja Osasco

# Dados simulados de faturamento diário da unidade Osasco.
faturamentos_osasco = [1600, 2400, 3800, 4200, 2900, 1800, 3200, 4600, 2100, 3500, 1400, 2700, 4900, 3100, 2000, 4400, 3600, 1900, 2800, 4000]

# Limites inferior e superior das quatro classes.
# Cada intervalo inclui o limite inferior e exclui o limite superior.
classes = [(1000, 2000), (2000, 3000), (3000, 4000), (4000, 5000)]

# Total de observações obtido pela quantidade de itens da lista.
total_observacoes = len(faturamentos_osasco)

# Acumula a quantidade de faturamentos contabilizados pelas classes.
frequencia_absoluta_acumulada = 0

print("DISTRIBUIÇÃO DE FREQUÊNCIAS POR CLASSES — OSASCO")
print("Classe | fi | fri (%) | Fi | Fri (%)")

# Percorre uma classe por vez.
for limite_inferior, limite_superior in classes:
    # Reinicia a frequência absoluta para cada nova classe.
    frequencia_absoluta = 0

    # Percorre todos os faturamentos para verificar a pertinência à classe.
    for faturamento in faturamentos_osasco:
        if limite_inferior <= faturamento < limite_superior:
            frequencia_absoluta += 1

    # Calcula a frequência relativa percentual da classe.
    frequencia_relativa_percentual = (
        frequencia_absoluta / total_observacoes * 100
    )

    # Acrescenta a frequência absoluta da classe ao acumulado.
    frequencia_absoluta_acumulada += frequencia_absoluta

    # Calcula a frequência relativa acumulada percentual.
    frequencia_relativa_acumulada_percentual = (
        frequencia_absoluta_acumulada / total_observacoes * 100
    )

    print(
        f"[{limite_inferior}, {limite_superior}) | "
        f"{frequencia_absoluta} | "
        f"{frequencia_relativa_percentual:.2f}% | "
        f"{frequencia_absoluta_acumulada} | "
        f"{frequencia_relativa_acumulada_percentual:.2f}%"
    )

# Confere o total de observações e valida a distribuição das classes.
print(f"Total de observações: {total_observacoes}")
print(
    "Validação da distribuição: "
    f"{frequencia_absoluta_acumulada} == {total_observacoes} -> "
    f"{frequencia_absoluta_acumulada == total_observacoes}"
)

# Histograma da distribuição do faturamento diário da loja Alphaville

faturamentos_alphaville = [1800, 2400, 3200, 4600, 2800, 3500, 4200, 3100, 5400, 2600, 3800, 2900, 1500, 4800, 3300, 5700, 3600, 2200, 4100, 3400]

limites_classes = [(1000, 2000), (2000, 3000), (3000, 4000), (4000, 5000), (5000, 6000)]

plt.hist(faturamentos_alphaville, bins=[limite[0] for limite in limites_classes] + [limites_classes[-1][1]], edgecolor='black')
plt.title('Distribuição do Faturamento Diário - Alphaville')
plt.xlabel('Faturamento diário (R$)')
plt.ylabel('Frequência absoluta(dias)')
plt.xticks([limite[0] for limite in limites_classes] + [limites_classes[-1][1]])
plt.show()

# Boxplot da distribuição do faturamento diário da loja Barueri

faturamentos_barueri = [3200, 2800, 4200, 3600, 1800, 4800, 3400, 4000, 2600, 3800, 3000, 4400, 2200, 4600, 8400]

plt.figure(figsize=(8, 5))

plt.boxplot(
    faturamentos_barueri,
    whis=1.5,
    showfliers=True,
    patch_artist=True,
)
plt.title("Distribuição do faturamento diário — Barueri")
plt.ylabel("Faturamento diário (R$)")
plt.xticks([1], ["Barueri"])
plt.show()

# Análise do coeficiente de assimetria do faturamento das unidades comerciais

# Dados simulados de faturamento diário de cada unidade comercial.
faturamentos_lojas = {
    "Alphaville": [1800, 2400, 3000, 3600, 4200, 4800, 5400],
    "Barueri": [2200, 2400, 2600, 2800, 3000, 3200, 12000],
    "Osasco": [400, 4200, 4400, 4600, 4800, 5000, 5200]
}

# Percorre cada unidade junto à sua lista de faturamentos.
for unidade, faturamentos in faturamentos_lojas.items():
    # Calcula as medidas de posição e o coeficiente de assimetria amostral.
    media_faturamento = mean(faturamentos)
    mediana_faturamento = median(faturamentos)
    coeficiente_assimetria = skew(faturamentos, bias=False)

    # Classifica a distribuição conforme os limites de -0,5 e 0,5.
    if coeficiente_assimetria > 0.5:
        classificacao = "Assimetria positiva (à direita)"
    elif coeficiente_assimetria < -0.5:
        classificacao = "Assimetria negativa (à esquerda)"
    else:
        classificacao = "Aproximadamente simétrica"

    # Exibe os indicadores com a precisão solicitada.
    print(f"Unidade: {unidade}")
    print(f"Média: R$ {media_faturamento:.2f}")
    print(f"Mediana: R$ {mediana_faturamento:.2f}")
    print(f"Coeficiente de assimetria: {coeficiente_assimetria:.4f}")
    print(f"Classificação: {classificacao}")