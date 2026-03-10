import os

os.system("cls || clear")

nome_produto = str(input("Digite a descrição do produto: "))
quantidade = int(input(f"Quantidade adquirida de {nome_produto}: "))
preco_unitario = float(input("Preço unitário: R$ "))

total_bruto = quantidade * preco_unitario

if quantidade <= 5:
    desconto = 0.02  
elif quantidade <= 10:
    desconto = 0.03  
else:
    desconto = 0.05 

valor_desconto = total_bruto * desconto
total_a_pagar = total_bruto - valor_desconto

print(f"\nNome do produto: {nome_produto}")
print(f"Total Bruto: R$ {total_bruto:.2f}")
print(f"Desconto aplicado ({desconto*100:.0f}%): R$ {valor_desconto:.2f}")
print(f"Total a Pagar: R$ {total_a_pagar:.2f}")
