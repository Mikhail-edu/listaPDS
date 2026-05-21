salario = float(input("Digite o salário atual: R$ "))
tempo = float(input("Digite o tempo de empresa (em anos): "))

if tempo < 2:
    aumento = 0.05
elif 2 <= tempo <= 5:
    aumento = 0.10
else:
    aumento = 0.15

novo_salario = salario * (1 + aumento)
print(f"Aumento de {int(aumento * 100)}%")
print(f"Novo salário: R$ {novo_salario:.2f}")
