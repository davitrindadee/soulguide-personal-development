def cadastrar_usuario(usuarios):
    print("\n Cadastro de Usuário ")

    try:
        codigo = int(input("Digite o código do usuário: "))
    except ValueError:
        print("Código inválido. Digite apenas números.")
        return

    for usuario in usuarios:
        if usuario['codigo'] == codigo:
            print("Código de usuário já existe. Tente novamente.")
            return

    nome = input("Digite o nome do usuário: ")
    email = input("Digite o email do usuário: ")

    if nome == "" or email == "":
        print("Nome e email não podem ser vazios.")
        return

    usuario = {
        'codigo': codigo,
        'nome': nome,
        'email': email
    }

    usuarios.append(usuario)
    print("Usuário cadastrado com sucesso!")

def listar_usuarios(usuarios):
    print("\n Lista de Usuários ")

    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
        return
    for usuario in usuarios:
        print(f"Código: {usuario['codigo']}, Nome: {usuario['nome']}, Email: {usuario['email']}")

def alterar_usuario(usuarios):
    print("\n Alterar Usuário ")

    try:
        codigo = int(input("Digite o código do usuário que deseja alterar: "))
    except ValueError:
        print("Código inválido. Digite apenas números.")
        return

    for usuario in usuarios:
        if usuario['codigo'] == codigo:
            nome = input("Digite o novo nome do usuário: ")
            email = input("Digite o novo email do usuário: ")

            if nome == "" or email == "":
                print("Nome e email não podem ser vazios.")
                return

            usuario['nome'] = nome
            usuario['email'] = email
            print("Usuário alterado com sucesso!")
            return

    print("Usuário não encontrado.")

def excluir_usuario(usuarios):
    print("\n Excluir Usuário ")

    try:
        codigo = int(input("Digite o código do usuário que deseja excluir: "))
    except ValueError:
        print("Código inválido. Digite apenas números.")
        return

    for usuario in usuarios:
        if usuario['codigo'] == codigo:
            usuarios.remove(usuario)
            print("Usuário excluído com sucesso!")
            return

    print("Usuário não encontrado.")
    