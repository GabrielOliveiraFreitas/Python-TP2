tentativas_conexao = [False, False, False, True, True]
tentativas = 0
limite_tentativas = 3

while tentativas < limite_tentativas:
    print("Tentando conectar...")
    resultado = tentativas_conexao[tentativas]
    tentativas += 1

    if resultado:
        print("Conectado com sucesso!")
        break

    if tentativas >= limite_tentativas:
        print("Conexão interrompida após limite de tentativas")
        break