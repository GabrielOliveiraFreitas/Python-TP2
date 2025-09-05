ANO_2_DIGITOS = 10
VALOR_TRANSACAO = 5000

TIPO_TRANSACAO = "transferência"
calc = 1000 * ANO_2_DIGITOS

transferencia_msg = "Alerta: verificar origem da transferência"
saque_msg =  "Alerta: confirmar com o cliente"
normal_msg = "Transação normal"

if VALOR_TRANSACAO > calc and TIPO_TRANSACAO == "transferência":
    print(transferencia_msg)
elif TIPO_TRANSACAO == "saque":
    print(saque_msg)
else: print(normal_msg)