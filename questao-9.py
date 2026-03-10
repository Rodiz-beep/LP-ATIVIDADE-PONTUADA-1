import os

os.system("cls || clear")

renda_mensal = float(input("Digite sua renda mensal: R$ "))
valor_emprestimo = float(input("Digite o valor total do empréstimo: R$ "))
num_prestacoes = int(input("Digite a quantidade de prestações: "))

valor_prestacao = valor_emprestimo / num_prestacoes
limite_emprestimo_total = renda_mensal * 10
limite_prestacao = renda_mensal * 0.30

print("\n--- Análise de Crédito ---")

if valor_emprestimo <= limite_emprestimo_total and valor_prestacao <= limite_prestacao:
    print("Resultado: Empréstimo concedido.")
    print(f"O valor da prestação será de R$ {valor_prestacao:.2f}")
else:
    print("Resultado: Empréstimo negado.")
    
    if valor_emprestimo > limite_emprestimo_total:
        print(f"- O valor total excede 10x a sua renda (Limite: R$ {limite_emprestimo_total:.2f})")
    if valor_prestacao > limite_prestacao:
        print(f"- A prestação excede 30% da sua renda (Limite: R$ {limite_prestacao:.2f})")