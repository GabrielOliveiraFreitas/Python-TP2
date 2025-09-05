distancia_km = 350
clima = "chuva"
zona_entrega = "rural"

if (distancia_km > 300 and clima == "chuva") or zona_entrega == "rural":
    print("Risco alto de atraso")
else: print("Entrega dentro do previsto")