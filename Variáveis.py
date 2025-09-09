nome = "Matheus"
idade = 27
bairro = "Esperança"
print(nome,idade,bairro)
limite_saque_diario = 1000
print(f"Você só pode sacar R$ {limite_saque_diario} por dia")# transformou em string
#chaves {} faz a concatenação das frases
# Também poderia usar
# print("Você só pode sacar R$", limite_saque_diario, "por dia")

# Constantes BRAZIL_STATES
BRASIL_STATES = ["SP","RJ","MG"]
print(BRASIL_STATES)
nome,idade = "Isabelle",29 #parênteses opcionais para setar uma variável
print (nome,idade)

# inteiro para float
preco = 10
print(preco)
preco = float(preco)
print(preco)#agora vai mostrar como 10.0

#float para inteiro
preco=10.30
print(preco)
preco=int(preco)
print(preco)#agora se torna 10

#divisão -convertendo
preco=10
print(preco)
print(preco/2)# vai mostrar 5.0
print(preco//2)# vai mostrar apenas 5

#teste de erro de conversão
#preco="python"
#print(float(preco)) # aparece mensagem de erro e não deixa

#mostrando variável
valor=10
valor_str=str(valor)
print(type(valor))#mostra variável inteiro
print(type(valor_str))#mostra variável string

#não quero ponto flutuante
print(100/2)#mostra 50.0

#retorne o inteiro
print(100//2)#mostra apenas 50