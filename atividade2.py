estoque = []

for i in range(4):
    qtd = int(input("Digite a quantidade em estoque: "))
    estoque.append(qtd)

print("Estoque completo:", estoque)
print("Primeiro estoque:", estoque[0])
print("Último estoque:", estoque[3])
print("Quantidade de produtos:", len(estoque))