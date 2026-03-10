import os

os.system("cls || clear")

primeira_nota = float(input("Digite sua primeira nota: "))
segunda_nota = float(input("Digite sua segunda nota: "))

media = (primeira_nota + segunda_nota) / 2

print("Média: ", media)

if media < 4:
    print("Reprovado.")
if media == 4 and 5:
    print("Em recuperação.")
if media >= 6:
    print("Parabéns, aprovado.")