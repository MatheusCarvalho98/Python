#função input
nome = input("Informe o seu nome: ")#recupera valor após entrada e converte em string, deste modo atribuindo uma variável
print("Olá",nome)

#input com idade
idade = int(input("Digite sua idade: "))#como sai como string é necessário transformação
print("Ano que vem você terá", idade + 1,"anos")


#testando a função print
nome="Matheus"
sobrenome="Carvalho"
print(nome,sobrenome)
print(nome,sobrenome,end="...\n")#termina em 3 pontos e quebra a linha
print(nome,sobrenome,sep="#")# separador posso escolher o caracter

