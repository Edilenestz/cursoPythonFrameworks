from os import system as limptela
limptela ("cls")


# # Pede a idade e a converte para inteiro
# idade = int(input("Digite a idade: "))

# # Monta a condição composta para verificar se a idade está no intervalo inclusivo
# esta_na_faixa_permitida = idade >= 18 and idade <= 65

# print(f"A participação no evento é permitida? {esta_na_faixa_permitida}")

idade = int(input("Digite a idade: "))
esta_na_faixa_permitida = idade >= 18 and idade <= 65 
print(f"A participação no evento é permitida? {esta_na_faixa_permitida}")