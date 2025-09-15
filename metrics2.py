quantidade = 0
soma = 0

while True:
    valor = int(input("Digite um número (0 para sair): "))
    if valor == 0:
        break
    quantidade += 1
    soma += valor

if quantidade > 0:
    print(f"Total de números digitados: {quantidade}")
    print(f"Soma: {soma}")
    print(f"Média: {soma / quantidade}")
else:
    print("Nenhum número foi digitado.")
