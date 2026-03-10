import os

os.system("cls || clear")

morango = float(input("Digite quanto você quer de morango: "))
maca = float(input("Digite quanto você quer de maçã: "))

preco_morango = 2.5 if morango <= 5 else 2.2
preco_maca = 1.8 if maca <= 5 else 1.5

total = morango * preco_morango + maca * preco_maca
desconto = total * 0.1 if morango + maca >= 10 or total >= 15 else 0

print("Quantidade de Morangos: ", morango, "kg")
print("Quantidade maçãs: ", maca, "kg")
print("Desconto: R$", desconto)
print("Total da compra: R$", total)