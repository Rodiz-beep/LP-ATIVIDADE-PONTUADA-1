import os

os.system("cls || clear")

nome = str(input("Digite seu nome: "))
sexo = str(input("Digite seu sexo(M ou F): "))
estado_civil = str(input("Digite seu estado civil: "))

tempo_casada = None

if sexo == 'F' and estado_civil == 'CASADA':
    tempo_casada = input("Quanto tempo de casada (anos)? ")

print("Nome: ", nome)
print("Sexo: ", sexo)
print("Estado civil: ", estado_civil)    

if tempo_casada:
    print(f"Tempo de casada: {tempo_casada} anos")