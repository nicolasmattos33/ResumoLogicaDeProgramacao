nome = input("Nome: ")
renda = float(input("Renda: "))
gastos = float(input("Gastos: "))
coragem = int(input("Coragem (1-10): "))

if gastos > renda:
    print("EMERGÊNCIA FINANCEIRA!")
else:
    reserva = gastos * 6
    print(f"Sua reserva deve ser de: R$ {reserva:.2f}")

if coragem < 4:
    print("Invista em: Tesouro Direto")
elif 4 <= coragem <= 7:
    print("Invista em: Fundos Imobiliários")
else:
    print("Invista em: Ações de Tecnologia")

anos = int(input("Anos de investimento: "))
sobra = renda - gastos
total = (sobra * 12) * anos

print(f"Em {anos} anos, você terá guardado: R$ {total:.2f}")

