import database
import jogo

def menu_principal():
    database.criar_tabelas()

    # WHILE: mantém o menu aberto até escolher sair.
    while True:
        print("\n======================================")
        print("       ENTRE LINHAS E SEGREDOS")
        print("======================================")
        print("1 - Novo jogo")
        print("2 - Continuar jogo")
        print("3 - Ver histórico")
        print("4 - Sair")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            nome = input("Digite seu nome: ").strip()
            if not nome:
                print("O nome não pode ficar vazio.")
                continue
            jogador_id = database.criar_jogador(nome)
            jogo.jogar(jogador_id, nome)

        elif opcao == "2":
            jogadores = database.listar_jogadores()
            if not jogadores:
                print("Não existem jogos salvos.")
                continue

            print("\nJogos salvos:")
            for jogador in jogadores:
                status = "Concluído" if jogador[3] else "Em andamento"
                print(f"ID {jogador[0]} | {jogador[1]} | {status}")

            try:
                jogador_id = int(input("ID do jogo: "))
            except ValueError:
                print("Digite um ID numérico.")
                continue

            jogador = database.buscar_jogador(jogador_id)
            progresso = database.buscar_progresso(jogador_id)
            if jogador is None or progresso is None:
                print("Jogo não encontrado.")
            elif progresso[1]:
                print("Esse jogo já foi concluído. Consulte o histórico.")
            else:
                jogo.jogar(jogador[0], jogador[1])

        elif opcao == "3":
            try:
                jogador_id = int(input("ID do jogador: "))
            except ValueError:
                print("Digite um ID numérico.")
                continue

            jogador = database.buscar_jogador(jogador_id)
            if jogador:
                jogo.mostrar_historico(jogador_id, jogador[1])
            else:
                print("Jogador não encontrado.")

        elif opcao == "4":
            print("Obrigado por jogar!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu_principal()
