# exercicio 1
peso = float(input("insira seu peso"))
altura = float(input("ïnsira sua altura"))

imc = peso / altura ** 2 

if imc >= 30.0:
    print(f"baleia")
elif imc >= 18.5 and imc <= 24.9:
    print(f'vc esta no peso normal')
elif imc >= 25.0 and imc <= 29.9:
    print(f"ta gordinho safado")
else: 
    print(f"grilo")

# exercicio 2
vogal = "aeiouAEIOU"
frase = str(input("insira sua frase"))

cont = 0

for i in frase:
    if i in vogal:
        cont += 1

print(f"o numero de vogais e de {cont}")

# exercicio 3
saldo = 500
depositar = 0
sacar = 0
menu = 0
while menu != 3:
    menu = int(input("digite 1 para depositar digite 2 para sacar digite 3 para sair"))
    if menu == 1:
        depositar = float(input("faca o deposito"))
        saldo += depositar
    elif menu == 2:
        sacar = float(input('faca o saque'))
        if sacar > saldo:
            print(f"saldo invalido")
        else:
            saldo -= sacar
print(f"seu saldo final e {saldo}")
# exercicio 4
dados_originais = [10, 20, 30]
dados_referencia = dados_originais
copia = [10, 20, 30]

print( (dados_referencia is dados_originais) * "igual")
print((copia is not dados_originais) * "diferente")
