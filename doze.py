nomes = ["jobisvaldo", "clodovico", "teresa", "antonio", "Bruna"]
nome = input("Digite um nome: ")

if nome in nomes:
    print(f"{nome} está na lista!")
else:
    print(f"{nome} não foi encontrado.")
