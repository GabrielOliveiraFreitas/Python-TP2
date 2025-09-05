pedidos = ["P123", "P456", "P789"]
pedido_a_substituir = "P456"
prioridade_urgente = True
pedido_urgente = "P999"

if prioridade_urgente == True:
    pedidos.insert(0, pedido_urgente)
else:
    for p in pedidos:
        if p == pedido_a_substituir:
            p = pedido_urgente

print(pedidos)
print("Fila final (Cenário A): [...]")
print()

pedidos = ["P123", "P456", "P789"]
pedido_a_substituir = "P456"
prioridade_urgente = False
pedido_urgente = "P999"

if prioridade_urgente == True:
    pedidos.insert(0, pedido_urgente)
else:
    for p in pedidos:
        if p == pedido_a_substituir:
            p = pedido_urgente

print(pedidos)
print("Fila final (Cenário B): [...]")
print()

pedidos = ["P123", "P456", "P789"]
pedido_a_substituir = "P456000000"
prioridade_urgente = False
pedido_urgente = "P999"

if prioridade_urgente == True:
    pedidos.insert(0, pedido_urgente)
else:
    for p in pedidos:
        if p == pedido_a_substituir:
            p = pedido_urgente

print(pedidos)
print("Fila final (Cenário C): [...]")
print()