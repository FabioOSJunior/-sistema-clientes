print("===== SISTEMA DE CLIENTES =====")

nome = input("Digite o nome do cliente: ")
idade = int(input("Digite a idade: "))

print("\nCliente cadastrado!")
print(f"Nome: {nome}")
print(f"Idade: {idade} anos")

if idade >= 18:
    print("Classificação: Maior de idade")
else:
    print("Classificação: Menor de idade")