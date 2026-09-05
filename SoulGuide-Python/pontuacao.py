def cadastrar_pontuacao(pontuacoes, usuarios, acoes):
    print("\n REGISTRAR PONTUAÇÃO ")

    if len(usuarios) == 0:
        print("Cadastre pelo menos um usuário primeiro.")
        return

    if len(acoes) == 0:
        print("Cadastre pelo menos uma ação primeiro.")
        return

    try:
        codigo_usuario = int(input("Digite o código do usuário: "))
    except ValueError:
        print("O código deve ser um número.")
        return

    usuario_encontrado = None

    for usuario in usuarios:
        if usuario["codigo"] == codigo_usuario:
            usuario_encontrado = usuario
            break

    if usuario_encontrado is None:
        print("Usuário não encontrado.")
        return

    try:
        codigo_acao = int(input("Digite o código da ação: "))
    except ValueError:
        print("O código deve ser um número.")
        return

    acao_encontrada = None

    for acao in acoes:
        if acao["codigo"] == codigo_acao:
            acao_encontrada = acao
            break

    if acao_encontrada is None:
        print("Ação não encontrada.")
        return

    pontuacao = {
        "usuario": usuario_encontrado["nome"],
        "acao": acao_encontrada["nome"],
        "pontos": acao_encontrada["pontos"]
    }

    pontuacoes.append(pontuacao)

    print("Pontuação registrada com sucesso.")
    print("Usuário:", usuario_encontrado["nome"])
    print("Ação:", acao_encontrada["nome"])
    print("Pontos recebidos:", acao_encontrada["pontos"])


def listar_pontuacoes(pontuacoes):
    print("\n LISTA DE PONTUAÇÕES ")

    if len(pontuacoes) == 0:
        print("Nenhuma pontuação registrada.")
        return

    for pontuacao in pontuacoes:
        print(
            "Usuário:", pontuacao["usuario"],
            "| Ação:", pontuacao["acao"],
            "| Pontos:", pontuacao["pontos"]
        )