import os

os.system("cls || clear")

print("""
    Cor         Preço
    Verde       R$10,00
    Azul        R$20,00
    Amarelo     R$30,00
    Vermelho    R$40,00 
      """)

cor = input("Digite a cor do CD: ")

match cor:
    case "Verde":
        print("Verde: R$10,00")
    case "Azul":
        print("Azul: R$20,00")
    case "Amarelo":
        print("Amarelo: R$30,00")
    case "Vermelho":
        print("Vermelho: R$40,00")