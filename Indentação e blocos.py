#Indentação é para deixá-lo legível
#Boas práticas deixar 4 espaços para blocos
#def é uma palavra-chave usada para definir funções, ou seja, blocos de código que executam uma tarefa específica e podem ser reutilizados
# 🔹 Se queria sacar várias vezes até acabar o saldo:

def sacar(valor, saldo=500):
    while saldo >= valor:
        print("Valor sacado")
        saldo -= valor
        print("Saldo atual:", saldo)
    print("Saldo insuficiente")

sacar(100)

  