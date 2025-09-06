#operador lógico E
saldo=1000
saque=500
limite=300
saldo>=saque and saque<=limite
print(saldo >= saque and saque <= limite) 

#operador ou
saldo=1000
saque=500
limite=300
saldo>=saque or saque<=limite
print(saldo >= saque or saque <= limite) 

#operador de negação
not 1900<1000
print(not saldo<saque)#vai dar true pois 1900>1000

#if and else
saldo = 1000
saque = 500
limite = 300

if saldo >= saque and saque <= limite:
    print("Saque permitido")
else:
    print("Saque negado")

if saldo >= saque or saque <= limite:
    print("Saque permitido.")
else:
    print("Saque negado")

