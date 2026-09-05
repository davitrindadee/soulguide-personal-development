def cadastrar_missao(missoes):
    print("\n CADASTRAR MISSÃO ")

    try:
        codigo = int(input("Digite o código da missão: "))
    except ValueError:
        print("O código deve ser um número.")
        return

    for missao in missoes:
        if missao["codigo"] == codigo:
            print("Já existe uma missão com esse código.")
            return

    nome = input("Digite o nome da missão: ")
    descricao = input("Digite a descrição da missão: ")

    try:
        pontos = int(input("Digite a quantidade de pontos: "))
    except ValueError:
        print("Os pontos devem ser um número.")
        return

    if nome == "" or descricao == "":
        print("Nome e descrição são obrigatórios.")
        return

    if pontos < 0:
        print("A pontuação não pode ser negativa.")
        return

    missao = {
        "codigo": codigo,
        "nome": nome,
        "descricao": descricao,
        "pontos": pontos
    }

    missoes.append(missao)

    print("Missão cadastrada com sucesso.")

def listar_missoes(missoes):
    print("\n LISTA DE MISSÕES ")

    if len(missoes) == 0:
        print("Nenhuma missão cadastrada.")
        return
    for missao in missoes:
        print(f"Código: {missao['codigo']}, Nome: {missao['nome']}, Descrição: {missao['descricao']}, Pontos: {missao['pontos']}")

def alterar_missao(missoes):
    print("\n ALTERAR MISSÃO ")

    try:
        codigo = int(input("Digite o código da missão que deseja alterar: "))
    except ValueError:
        print("O código deve ser um número.")
        return

    for missao in missoes:
        if missao["codigo"] == codigo:
            nome = input("Digite o novo nome da missão: ")
            descricao = input("Digite a nova descrição da missão: ")

            try:
                pontos = int(input("Digite a nova quantidade de pontos: "))
            except ValueError:
                print("Os pontos devem ser um número.")
                return

            if nome == "" or descricao == "":
                print("Nome e descrição são obrigatórios.")
                return

            if pontos < 0:
                print("A pontuação não pode ser negativa.")
                return

            missao["nome"] = nome
            missao["descricao"] = descricao
            missao["pontos"] = pontos

            print("Missão alterada com sucesso.")
            return

    print("Missão não encontrada.")

def excluir_missao(missoes):
    print("\n EXCLUIR MISSÃO ")

    try:
        codigo = int(input("Digite o código da missão que deseja excluir: "))
    except ValueError:
        print("O código deve ser um número.")
        return

    for missao in missoes:
        if missao["codigo"] == codigo:
            missoes.remove(missao)
            print("Missão excluída com sucesso.")
            return

    print("Missão não encontrada.")
