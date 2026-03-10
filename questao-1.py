import os

os.system("cls || clear")

a = int(input("Digite o valor de A: "))
b = int(input("Digite o valor de B: "))
c = int(input("Digite o valor de C: "))

print("Valor de A: ", a)
print("Valor de B: ", b)
print("Valor de C: ", c)

if a + b < c:
    print("A + B < C")
else:
    print("A + B > C")
