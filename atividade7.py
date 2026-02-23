lista = []

nome = input("Nome do produto: ")
preco = float(input("Preço: "))
quantidade = int(input("Quantidade: "))

produto = (nome, preco)
estoque = {"quantidade": quantidade}

lista.append(produto)
lista.append(estoque)

print("Dados completos:", lista)