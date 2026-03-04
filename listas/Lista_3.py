# 1. Identidade e Atribuição
saldo_inicial = 1000.0
checkpoint = saldo_inicial
saldo_atual = saldo_inicial

# O operador 'is' verifica se apontam para o mesmo objeto na memória
print(f"Checkpoint é o mesmo objeto que saldo_inicial? {checkpoint is saldo_inicial}")

# 2. Repetição e Associação (Auditor)
while True:
    auditor = input("\nDigite o nome do auditor: ")
    if '*' in auditor or '#' in auditor:
        print("Erro: Nome contém caracteres proibidos (* ou #). Tente novamente.")
    else:
        print(f"Autor {auditor} autenticado.")
        break

# 3. Processamento de Lote (FOR)
print("\nIniciando processamento de 4 transações...")
for i in range(4):
    valor = float(input(f"Valor da transação {i+1}: "))

    # 4. Condicionais e Lógica
    # a. Alerta de alto valor
    if valor > 500.0:
        print("--- ALERTA: Transação de alto valor! ---")

    # b. Verificação de saldo para débitos
    if valor < 0 and abs(valor) > saldo_atual:
        print(f"ERRO: Saldo insuficiente ({saldo_atual}). Transação de {valor} ignorada.")
    else:
        saldo_atual += valor
        print(f"Transação de {valor} processada. Saldo atual: {saldo_atual:.2f}")

# 5. Resultado Final
print("\n" + "="*30)
print(f"Saldo Final: R$ {saldo_atual:.2f}")

# Verificação de identidade final
print(f"O saldo final ainda é o mesmo objeto que o checkpoint? {saldo_atual is checkpoint}")
print("="*30)