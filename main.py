# Menu do (Jogo em Velha) usuario:
while True:

    jogadores = [{
    "nome" : "",
    "marcador" : "X",
    "pontos" : 0
    }, {
    "nome" : "",
    "marcador" : "O",
    "pontos" : 0
    }]

    print("1 - Iniciar Jogo")
    print("2 - Sair do jogo")

    escolha = int(input("-> "))

    match escolha:
        case 1:
            print("Iniciando...")
            for indice, jogador in enumerate(jogadores):
                nome_jogador = input(f"Digite o nome do jogador {indice + 1}: ")
                jogadores[indice]["nome"] = nome_jogador

            print(f"Partida iniciada: {jogadores[0]["nome"]} x {jogadores[1]["nome"]}")
            print("Boa sorte")

        case 2:
            print("Saindo do jogo, Aguarde.")
            break
        case _:
            print("Opção inválida, por favor escolha uma opção válida.")