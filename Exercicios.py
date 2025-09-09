# 1. Saudacao simples
# Peca o nome do usuario e mostre uma mensagem de boas-vindas.
nome = input("Digite seu nome: ")
print("Ola,", nome, "! Bem-vindo ao Python!")

#2. Soma de dois números
#Peça dois números e mostre a soma deles.
a=int(input("Digite o primeiro numero: "))
b=int(input("Digite o segundo numero: "))
print("A soma dos numeros é =" ,a+b)

#3. Descobrir o tipo de dado
#Receba uma entrada do usuário e mostre o tipo do dado
valor = input("Digite algo: ")
print("O que você digitou é do tipo:", type(valor))

#4. Contar letras de uma palavra
#Peça uma palavra e mostre quantas letras ela tem
palavra = input("Digite uma palavra: ")
print("Essa palavra tem:", len(palavra), "letras.")
