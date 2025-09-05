data_atual = "2025-08-12"
boletos = ["2025-08-05",  # vencido
           "2025-08-12",  # vence hoje
           "2025-08-15",  # ainda válido
           "2025-08-01"]  # vencido

count = 0

boletos_vencidos = []

for b in boletos:
    count += 1
    if b < data_atual:
        print("Boleto:", count, "| Vencimento:", b, "| Situação: vencido")
        boletos_vencidos.append(b)
    elif b == data_atual:
        print("Boleto:", count, "| Vencimento:", b, "| Situação: vence hoje")
    elif b > data_atual:
        print("Boleto:", count, "| Vencimento:", b, "| Situação: boleto está dentro do prazo")

print("Boletos vencidos", boletos_vencidos)