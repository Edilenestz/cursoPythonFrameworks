from os import system as limptela
limptela ("cls")

# Define o resultado correto
resultado_correto = 12 * 5

# Pede um palpite ao usuário e converte para inteiro
palpite_usuario = int(input("Quanto é 12 * 5? Digite sua resposta: "))

# Compara o palpite com o resultado correto
acertou = palpite_usuario == resultado_correto

print(f"O resultado correto é {resultado_correto}.")
print(f"Você acertou a resposta? {acertou}")