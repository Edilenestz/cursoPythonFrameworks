# Aqui, misturamos escapes de formatação com escapes de emoji na mesma string.
from os import system as limptela
limptela ("cls")

# '\t' -> Empurra o título "Feliz Aniversário!" para o centro.
# '\n' -> Separa o título, a mensagem e a assinatura em linhas diferentes.
# '\U0001F382' -> Adiciona um emoji de bolo de aniversário.
# '\U0001F389' -> Adiciona um emoji de comemoração.
print("\t--- Feliz Aniversário! ---\n\nParabéns, Maria!\nQue seu dia seja repleto de alegria e bolo! \U0001F382\U0001F389\n\nCom carinho,\nSeu amigo Robô-Py")