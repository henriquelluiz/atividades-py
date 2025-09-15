i = 0
maior = 0
menor = 0

while i < 3:
    valor = int(input("Digite um número: "))

    if i == 0:
        maior = valor
        menor = valor

    if valor > maior:
        maior = valor

    if valor < menor:
        menor = valor
    i += 1

print(f"Maior: {maior}")
print(f"Menor: {menor}")