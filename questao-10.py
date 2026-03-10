import os

os.system("cls || clear")

a = float(input("Quantos litros de álcool? "))
g = float(input("Quantos litros de gasolina? "))
preco_a = 3.79
preco_g = 6.59

if a <= 25:
    desconto = 0.02
elif a > 25:
    desconto = 0.04
if g <= 25:
    desconto = 0.03
elif g > 25:
    desconto = 0.05

valor_pago = preco_a * a
valor_pagoDois= preco_g * g

print("Valor a pagar do álcool: R$", valor_pago)
print("Valor a pagar da gasolina: R$", valor_pagoDois)
