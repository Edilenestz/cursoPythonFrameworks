from os import system as limptela
limptela ("cls")

# Lê o texto digitado pelo usuário
texto = input()

# Divide a string onde houver hifens ("-") e armazena o resultado em uma lista
lista = texto.split("-")

# Exibe a lista gerada
print(lista)