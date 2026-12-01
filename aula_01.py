
# MENTORIA EM DADOS
# Modulo 1 - Aula 01
# Empresa: NovaVarejo Brasil

empresa = "NovaVarejo Brasil"

vendas = [1500, 2300, 1800, 3200, 2700, 3500]

# Indicadores comerciais
faturamento_total = sum(vendas)
quantidade_dias = len(vendas)
media_diaria = faturamento_total / quantidade_dias
maior_venda = max(vendas)
menor_venda = min(vendas)
amplitude_vendas = maior_venda - menor_venda

# Relatorio
print("=" * 40)
print(f"RELATORIO COMERCIAL - {empresa}")
print("=" * 40)

'''print(f"Faturamento total: R$ {faturamento_total:.2f}")
print(f"Quantidade de dias: {quantidade_dias}")
print(f"Media diaria: R$ {media_diaria:.2f}")
print(f"Maior venda: R$ {maior_venda:.2f}")
print(f"Menor venda: R$ {menor_venda:.2f}")
print(f"Amplitude das vendas: R$ {amplitude_vendas:.2f}")'''

meta_comercial = 3000

print(f"Meta comercial: R$ {meta_comercial:.2f}")


for venda in vendas:
    if venda < meta_comercial:
        print(f"Abaixo da meta: R$ {venda:.2f}")
    elif venda == meta_comercial:
        print(f"Meta atingida: R$ {venda:.2f}")
    else:
        print(f"Acima da média: R$ {venda:.2f}")