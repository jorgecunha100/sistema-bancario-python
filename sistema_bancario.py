menu = """
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
"""

saldo = 0
SAQUE_MAXIMO = 500
QUANTIDADE_MAXIMA_SAQUES = 3
quantidade_saques = 0
extrato = []

opcao = ""
while opcao != "q":
    opcao = input(menu).strip().lower()
    if opcao == "d":
        valor = float(input("Digite o valor do deposito: "))
        if valor > 0:
            saldo += valor
            extrato.append(valor)
            print(f"Seu saldo atual é de R$ {saldo:.2f} reais")
        else:
            print("Valor inválido")

    elif opcao == "s":
        saque = float(input("Informe o valor do saque: "))
        if saque > SAQUE_MAXIMO or saque <= 0:
            print("Valores não permitidos")
        elif saque > saldo:
            print("Saldo insuficiente")
        elif quantidade_saques >= QUANTIDADE_MAXIMA_SAQUES:
            print("Não é possível realizar novos saque hoje")
        else:
            quantidade_saques += 1
            saldo -= saque
            extrato.append(-saque)
            print(f"Seu saldo atual é de R$ {saldo:.2f} reais")

    elif opcao == "e":
        if not extrato == 0:
            print("Não foram realizadas movimentações.")
        for movimentacao in extrato:
            if movimentacao > 0:
                print(f"Depósito de R$ {movimentacao:.2f} reais")
            else:
                print(f"Saque de R$ {abs(movimentacao):.2f} reais")

        print(f"Seu saldo atual é de R$ {saldo:.2f} reais")

    elif opcao != "q":
        print("Opção inválida")

    else:
        print("Obrigado e até a próxima")