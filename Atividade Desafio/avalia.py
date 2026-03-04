def superar_obstaculo():
    """Gerencia a lógica de encontrar e passar por uma montanha"""
    while True:
        print("\n[MONTANHA DETECTADA] O caminho está bloqueado!")
        decisao = input("Você deseja (1) Escalar ou (2) Contornar? ")
        
        if decisao == "1":
            print("Tentando escalar a montanha...")
            sucesso = input("A escalada teve sucesso? (s/n): ").lower()
            if sucesso == "s":
                print("Sucesso! A tripulação atravessou o obstáculo.")
                break # Sai do loop da montanha
            else:
                print("Falha na escalada! A equipe escorregou e precisa tentar de novo.")
                # O loop continua e volta para a pergunta de Escalar ou Contornar
        elif decisao == "2":
            print("A equipe contornou a montanha com sucesso.")
            break # Sai do loop da montanha
        else:
            print("Opção inválida! Digite 1 ou 2.")

def coletar_dados(pontos):
    """Soma as descobertas científicas e retorna o novo total"""
    print("\n[DESCOBERTA] Área rica em minerais e sinais de vida encontrados!")
    print("Coletando dados valiosos para a Terra...")
    return pontos + 1

# --- FLUXO PRINCIPAL (Onde a exploração acontece) ---

def iniciar_exploracao():
    conquistas = 0
    explorando = True
    
    print("="*40)
    print("SISTEMA DE EXPLORAÇÃO ALPHARA-7 ATIVO")
    print("="*40)
    print("Tripulação explorando a superfície...")

    while explorando:
        # Passo 2: Obstáculo
        obstaculo = input("\nA tripulação encontrou um obstáculo? (s/n): ").lower()
        if obstaculo == "s":
            superar_obstaculo()

        # Passo 6: Ciência
        achou_algo = input("\nEncontrou minerais ou sinais de vida? (s/n): ").lower()
        if achou_algo == "s":
            conquistas = coletar_dados(conquistas)
            
            # Passo 8: Decisão de continuar
            print(f"\nTotal de descobertas até agora: {conquistas}")
            escolha = input("Deseja (1) Continuar explorando ou (2) Retornar à nave? ")
            if escolha == "2":
                explorando = False
        else:
            print("Nenhum sinal científico nesta região. Continuando...")

    # Passo 9: Fim da Missão
    print("\n" + "="*40)
    print("MISSÃO FINALIZADA")
    print(f"Retornando à Terra com {conquistas} conquistas incríveis!")
    print("="*40)

# --- COMANDO PARA EXECUTAR O PROGRAMA ---
if __name__ == "__main__":
    iniciar_exploracao()