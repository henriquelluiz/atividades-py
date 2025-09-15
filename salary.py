salario = float(input("Digite o seu salário: "))
referencia = 1250.00
aumento = 0.00
total = 0.00

if salario > referencia:
    aumento = salario * 10 / 100
    total = salario + aumento
else:
    aumento = salario * 15 / 100
    total = salario + aumento

print(f"Salário Base: R$ {salario:.2f}")
print(f"Aumento: R$ {aumento:.2f}")
print(f"Salário com Aumento: R$ {total:.2f}")