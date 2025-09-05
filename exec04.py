codigo = "F1"
temperatura = 50

if codigo == "F1" and temperatura < 40:
    print("Reiniciar máquina")
elif codigo == "F2" and temperatura < 60:
    print("Verificar conexão elétrica e sistema de refrigeração")
elif codigo == "F3" and (temperatura <= 45 or temperatura <= 55):
    print("Ajustar temperatura da esteira")
elif codigo == "F4":
    print("Realizar diagnóstico dos sensores ópticos")
else: print("Falha não reconhecida pelo sistema de alarme. Acionar engenheiro responsável")