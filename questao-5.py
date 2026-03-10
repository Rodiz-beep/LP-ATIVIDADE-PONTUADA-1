import os 

os.system("cls || clear")

operacao = input("Digite o código da operação (+, -, * ou /): ")
a = int(input("Digite o valor de A: "))
b = int(input("Digite o valor de B: "))

resultado = 0
operacao_valida = True

if operacao == '+':
    resultado = a + b
elif operacao == '-':
    resultado = a - b
elif operacao == '*':
    resultado = a * b
elif operacao == '/':

    if b != 0:
        resultado = a / b
    else:
        print("Divisão por zero não é permitida.")
        operacao_valida = False
else:
    print("Operação inválida.")
    operacao_valida = False

print(f"\nOperação: {operacao}")
if operacao_valida:
    print(f"Resultado de {a} {operacao} {b} = {resultado}")