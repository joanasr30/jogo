import database
import historia

def mostrar_pistas(jogador_id):
    pistas = database.buscar_pistas(jogador_id)
    print("\n--- PISTAS ENCONTRADAS ---")
    if not pistas:
        print("Nenhuma pista encontrada.")
    else:
        for numero, pista in enumerate(pistas, start=1):
            print(f"{numero}. {pista.replace('_', ' ').title()}")

def jogar(jogador_id, nome):
    cenas = historia.carregar_historia()
    progresso = database.buscar_progresso(jogador_id)
    cena_atual = progresso[0]

    print("\n" + "=" * 52)
    print("             ENTRE LINHAS E SEGREDOS")
    print("Investigadora: Clara Mendes | Jogador(a):", nome)
    print("=" * 52)

    # WHILE: mantém a história ativa até o jogador sair ou chegar a um final.
    while cena_atual in cenas:
        cena = cenas[cena_atual]
        print("\n---", cena["titulo"].upper(), "---")
        print(cena["texto"])
        opcoes = cena.get("opcoes", [])

        if cena.get("final", False):
            database.atualizar_progresso(jogador_id, cena_atual, True)
            print("\nFim da investigação!")
            break

        mostrar_pistas(jogador_id)
        print("\nEscolha uma ação:")

        # FOR: percorre as opções da cena.
        for numero, opcao in enumerate(opcoes, start=1):
            print(f"{numero} - {opcao['texto']}")
        print("0 - Sair e salvar")

        escolha = input("\nSua escolha: ").strip()
        if escolha == "0":
            print("Progresso salvo!")
            break
        if not escolha.isdigit():
            print("Digite um número.")
            continue

        numero = int(escolha)
        if numero < 1 or numero > len(opcoes):
            print("Opção inválida.")
            continue

        selecionada = opcoes[numero - 1]
        database.registrar_escolha(jogador_id, cena_atual, selecionada["texto"])
        database.registrar_pista(jogador_id, selecionada.get("pista"))
        cena_atual = selecionada["destino"]
        database.atualizar_progresso(jogador_id, cena_atual)

    jogador = {"id": jogador_id, "nome": nome}
    arquivo = historia.exportar_historico(
        jogador,
        database.buscar_escolhas(jogador_id),
        database.buscar_pistas(jogador_id)
    )
    print("Histórico exportado para:", arquivo)

def mostrar_historico(jogador_id, nome):
    escolhas = database.buscar_escolhas(jogador_id)
    pistas = database.buscar_pistas(jogador_id)
    print("\nHISTÓRICO DE", nome.upper())

    if not escolhas:
        print("Nenhuma escolha registrada.")
    for numero, item in enumerate(escolhas, start=1):
        print(f"{numero}. {item[0]}: {item[1]}")

    print("\nPistas:")
    for pista in pistas:
        print("-", pista.replace("_", " ").title())
