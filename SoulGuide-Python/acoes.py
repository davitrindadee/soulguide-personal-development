def cadastrar_acao(acoes):
    print("\n CADASTRAR AÇÃO ")

    try:
        codigo = int(input("Digite o código da ação: "))
    except ValueError:
        print("O código deve ser um número.")
        return

    for acao in acoes:
        if acao["codigo"] == codigo:
            print("Já existe uma ação com esse código.")
            return

    nome = input("Digite o nome da ação: ")
    categoria = input("Digite a categoria da ação: ")

    try:
        pontos = int(input("Digite os pontos da ação: "))
    except ValueError:
        print("Os pontos devem ser um número.")
        return

    if nome == "" or categoria == "":
        print("Nome e categoria são obrigatórios.")
        return

    if pontos < 0:
        print("Os pontos não podem ser negativos.")
        return

    acao = {
        "codigo": codigo,
        "nome": nome,
        "categoria": categoria,
        "pontos": pontos
    }

    acoes.append(acao)

    print("Ação cadastrada com sucesso.")


def listar_acoes(acoes):
    print("\n LISTA DE AÇÕES ")

    if len(acoes) == 0:
        print("Nenhuma ação cadastrada.")
        return

    for acao in acoes:
        print(
            "Código:", acao["codigo"],
            "| Nome:", acao["nome"],
            "| Categoria:", acao["categoria"],
            "| Pontos:", acao["pontos"]
        )