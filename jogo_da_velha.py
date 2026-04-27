
CELULA_VAZIA = " "
SIMBOLOS_VALIDOS = ("X", "O")


def criar_tabuleiro():
    tabuleiro = []
    for _ in range(3):
        linha = [CELULA_VAZIA, CELULA_VAZIA, CELULA_VAZIA]
        tabuleiro.append(linha)
    return tabuleiro


def exibir_tabuleiro(tabuleiro):
    print()
    for indice_linha in range(3):
        linha = tabuleiro[indice_linha]
        print(" " + linha[0] + " | " + linha[1] + " | " + linha[2] + " ")
        if indice_linha < 2:
            print("---+---+---")
    print()


def exibir_mapa_de_posicoes():
    print("Use os números abaixo para escolher a posição da sua jogada:")
    print()
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")
    print()


def exibir_boas_vindas():
    print("=" * 45)
    print("        BEM-VINDO AO JOGO DA VELHA!")
    print("=" * 45)
    print()


def escolher_simbolos():
    while True:
        escolha = input("Jogador 1, escolha o seu símbolo (X ou O): ")
        escolha = escolha.strip().upper()
        if escolha in SIMBOLOS_VALIDOS:
            simbolo_jogador1 = escolha
            if simbolo_jogador1 == "X":
                simbolo_jogador2 = "O"
            else:
                simbolo_jogador2 = "X"
            print()
            print(f"Jogador 1 jogará com: {simbolo_jogador1} ")
            print(f"Jogador 2 jogará com: {simbolo_jogador2} ")
            print()
            return (simbolo_jogador1, simbolo_jogador2)
        else:
            print("Entrada inválida! Digite apenas X ou O.")
            print()


def iniciar_jogo():
    exibir_boas_vindas()
    simbolo_jogador1, simbolo_jogador2 = escolher_simbolos()
    tabuleiro = criar_tabuleiro()

    print("Tabuleiro inicial:")
    exibir_tabuleiro(tabuleiro)
    exibir_mapa_de_posicoes()

    return (tabuleiro, simbolo_jogador1, simbolo_jogador2)

# =============================================================================

def jogada_valida(tabuleiro, linha, coluna):
    if linha < 0 or linha > 2 or coluna < 0 or coluna > 2:
        return False
    return tabuleiro[linha][coluna] == CELULA_VAZIA


def receber_jogada(jogador):
    posicoes_validas = {"1", "2", "3", "4", "5", "6", "7", "8", "9"}
    entrada = ""
    while entrada not in posicoes_validas:
        entrada = input(f"Jogador {jogador} , escolha uma posição (1-9): ").strip()
        if entrada not in posicoes_validas:
            print("Entrada inválida. Digite um numero de 1 a 9.")

    numero = int(entrada)
    linha = (numero - 1) // 3
    coluna = (numero - 1) % 3
    return (linha, coluna)


def marcar_jogada(tabuleiro, linha, coluna, simbolo):
    tabuleiro[linha][coluna] = simbolo


# =============================================================================

def verificar_vencedor(tabuleiro):
    for l in range(3):
        if (tabuleiro[l][0] != CELULA_VAZIA
                and tabuleiro[l][0] == tabuleiro[l][1] == tabuleiro[l][2]):
            return tabuleiro[l][0]

    for c in range(3):
        if (tabuleiro[0][c] != CELULA_VAZIA
                and tabuleiro[0][c] == tabuleiro[1][c] == tabuleiro[2][c]):
            return tabuleiro[0][c]

    if (tabuleiro[0][0] != CELULA_VAZIA
            and tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2]):
        return tabuleiro[0][0]

    if (tabuleiro[0][2] != CELULA_VAZIA
            and tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0]):
        return tabuleiro[0][2]
    return None


def verificar_empate(tabuleiro):
    if verificar_vencedor(tabuleiro) is not None:
        return False
    for linha in range(3):
        for coluna in range(3):
            if tabuleiro[linha][coluna] == CELULA_VAZIA:
                return False
    return True


def jogo_terminou(tabuleiro):
    vencedor = verificar_vencedor(tabuleiro)
    if vencedor is not None:
        return vencedor
    if verificar_empate(tabuleiro):
        return "empate"
    return None

# =============================================================================

def jogar_novamente():
    while True:
        resposta = input("Deseja jogar outra partida? (s/n): ")
        resposta = resposta.strip().lower()
        if resposta == "s":
            return True
        if resposta == "n":
            return False
        print("Resposta inválida. Digite apenas 's' ou 'n'.")


def loop_principal():
    while True:
        tabuleiro, simbolo_jogador1, simbolo_jogador2 = iniciar_jogo()
        jogador_atual = simbolo_jogador1
        numero_da_rodada = 1
        resultado = None

        while resultado is None:
            print(f"Rodada {numero_da_rodada} | Vez do Jogador {jogador_atual}")
            print("-" * 35)
            linha, coluna = receber_jogada(jogador_atual)
            if not jogada_valida(tabuleiro, linha, coluna):
                print("Essa posição já esta ocupada! Tente outra.")
                print()
            else:
                marcar_jogada(tabuleiro, linha, coluna, jogador_atual)
                exibir_tabuleiro(tabuleiro)

                resultado = jogo_terminou(tabuleiro)

                if resultado is None:
                    if jogador_atual == simbolo_jogador1:
                        jogador_atual = simbolo_jogador2
                    else:
                        jogador_atual = simbolo_jogador1
                    numero_da_rodada += 1

        print("=" * 35)
        if resultado == "empate":
            print("  Que partida disputada! Deu empate!")
        else:
            print(f"  Jogador {resultado} venceu a partida!")
        print(f"  Total de rodadas: {numero_da_rodada}")
        print("=" * 35)
        print()

        if not jogar_novamente():
            break

    print()
    print("Obrigado por jogar! Até a próxima.")


if __name__ == "__main__":
    loop_principal()
