numero = input("Digite o número da conta: ")
nome = input("Digite o nome: ")
saldo = float(input("Digite o saldo: "))

conta = (numero, nome, saldo)

print("Conta completa:", conta)
print("Nome:", conta[1])
print("Saldo:", conta[2])