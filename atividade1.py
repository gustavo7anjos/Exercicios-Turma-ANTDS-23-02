# Criando listas vazias
produtos = []
precos = []

# Pedindo 4 produtos
for i in range(4):
    nome = input("Digite o nome do produto: ")
    produtos.append(nome)

    preco = float(input("Digite o preço do produto: "))
    precos.append(preco)

# Mostrando as listas
print("Produtos:", produtos)
print("Preços:", precos)

# Primeiro e último
print("Primeiro produto:", produtos[0], "- R$", precos[0])
print("Último produto:", produtos[3], "- R$", precos[3])

# Total
total = precos[0] + precos[1] + precos[2] + precos[3]
print("Total da compra: R$", total)

# Alterando posição 1
novo = input("Digite um novo produto para a posição 1: ")
produtos[1] = novo

print("Lista atualizada:", produtos)