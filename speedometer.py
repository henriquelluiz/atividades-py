velocidade = float(input("Digite a velocidade do carro em km/h: "))

if velocidade > 80:
    excesso = velocidade - 80
    multa = excesso * 7
    print(f"Você foi multado! Excedeu {excesso:.0f} km/h do limite.")
    print(f"Valor da multa: R$ {multa:.2f}")
else:
    print("Velocidade permitida. Boa viagem!")