from os import system as limptela
limptela ("cls")

# Lê a entrada, separa os valores, converte para float e transforma tudo em uma lista
numeros = list(map(float, input().split()))
# este exercicio vai colocar as casas decimais nos numeros que a pessoa digitar
# Exibe a lista de números decimais
print(numeros)