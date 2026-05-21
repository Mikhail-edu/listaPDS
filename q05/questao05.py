temperatura = float(input("Digite a temperatura da caldeira (°C): "))

if temperatura < 100:
    print("Baixa")
elif 100 <= temperatura <= 150:
    print("Normal")
else:
    print("Alerta: Temperatura Alta")
