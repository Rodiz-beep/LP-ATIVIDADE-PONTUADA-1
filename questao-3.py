import os

os.system("cls || clear")

a = int(input("Digite o valor de A: "))
b = int(input("Digite o valor de B: "))

if a == b:
    c = a + b
    print(f"Soma: {a} + {b}")
else:
    c = a * b
    print(f"Multiplicação: {a} * {b}")

print(f"O valor de C é: {c}")