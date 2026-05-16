from os import system as limptela
limptela ("cls")

# # Pede o dia da semana e converte para minúsculas para evitar erros de digitação
# dia_da_semana = input("Digite o dia da semana: ").lower()

# # Verifica se o dia é um dos dois com o operador 'or'
# e_fim_de_semana = dia_da_semana == "sábado" or dia_da_semana == "domingo"

# print(f"É fim de semana? {e_fim_de_semana}")

dia_da_semana = input("Digite o dia da semana: ").lower()
e_fim_de_semana = dia_da_semana == "sábado" or dia_da_semana == "domingo"
print(f"É fim de semana? {e_fim_de_semana}")