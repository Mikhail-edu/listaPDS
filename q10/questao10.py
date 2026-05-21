nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2
print(f"Média: {media:.1f}")

if media >= 7.0:
    print("Aprovado")
elif 5.0 <= media <= 6.9:
    print("Recuperação")
else:
    print("Reprovado")
