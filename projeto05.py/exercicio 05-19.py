from os import system as limptela
limptela ("cls")

# Pede um número e o converte para float, para aceitar decimais
# numero = float(input("Digite um número: "))

# # Verifica as duas condições com o operador 'and'
# esta_no_intervalo = numero > 10 and numero < 20

# print(f"O número está entre 10 e 20? {esta_no_intervalo}")

numero = float(input("Digite um numero: "))
esta_no_intervalo = numero < 20
print(f"O numero stá entre 10 e 20? {esta_no_intervalo}")