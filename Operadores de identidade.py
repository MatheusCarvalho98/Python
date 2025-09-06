#compara se o A ocupa o mesmo espaço de memória do B
saldo=1000
limite=500
print(saldo is limite)#vai dar falso
#Para dar verdadeiro
print(saldo is not limite)#porque são diferentes
