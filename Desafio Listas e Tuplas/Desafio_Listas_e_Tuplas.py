vendas_brutas = [(101, "Monitor", 5, 1200.0), (102, "Mouse", 50, 80.0), (103,"Teclado", 8, 150.0), (104, "Case", 3, 50.0)]

for i in vendas_brutas:
    if i[2] < 10:
        print(f"para cada", i[1] + "ha", i[2] ,'em estoque')
print('calculando total')

total = 0
total_inv = 0
for i in vendas_brutas:
    total = i[2] * i[3]
    total_inv += total
print(f"total e igual =" , total_inv)

endas_brutas = [(101, "Monitor", 5, 1500.0), (102, "Mouse", 50, 70.0), (103,"Teclado", 8, 190.0), (104, "Case", 3, 70.0)]

print(f"reajuste = ", endas_brutas)
