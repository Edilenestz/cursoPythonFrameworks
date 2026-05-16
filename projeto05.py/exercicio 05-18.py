from os import system as limptela
limptela ("cls")

# Pede um número e o converte para inteiro
# numero = int(input("Digite um número inteiro: "))

# # Calcula o resto da divisão por 2 e compara com 0
# e_par = (numero % 2) == 0

# print(f"O número {numero} é par? {e_par}")

numero = int(input("Digite um número inteiro:"))

e_par = (numero % 2) == 0
print(f"O número {numero} é par? {e_par}")