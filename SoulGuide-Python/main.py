from usuarios import (
    cadastrar_usuario,
    listar_usuarios,
    alterar_usuario,
    excluir_usuario,
)

from missoes import (
    cadastrar_missao,
    listar_missoes,
    alterar_missao,
    excluir_missao,
)

from acoes import (
    cadastrar_acao,
    listar_acoes,
)

from sugestoes import mostrar_sugestoes
usuarios = []
missoes = []
acoes = []
pontuacoes = []

def menu_usuarios():
    while True:
        print("\n Menu de Usuários ")
        print("1. Cadastrar usuário")
        print("2. Listar usuários")
        print("3. Alterar usuário")
        print("4. Excluir usuário")
        print("5. Voltar ao menu principal")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        if opcao == 1:
            cadastrar_usuario(usuarios)

        elif opcao == 2:
            listar_usuarios(usuarios)

        elif opcao == 3:
            alterar_usuario(usuarios)

        elif opcao == 4:
            excluir_usuario(usuarios)

        elif opcao == 0:
            break

        else:
            print("Opção inválida.")

def menu_missoes():
    while True:
        print("\n Menu de Missões ")
        print("1. Cadastrar missão")
        print("2. Listar missões")
        print("3. Alterar missão")
        print("4. Excluir missão")
        print("5. Voltar ao menu principal")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        if opcao == 1:
            cadastrar_missao(missoes)

        elif opcao == 2:
            listar_missoes(missoes)

        elif opcao == 3:
            alterar_missao(missoes)

        elif opcao == 4:
            excluir_missao(missoes)

        elif opcao == 0:
            break

        else:
            print("Opção inválida.")

def menu_acoes():
    while True:
        print("\n Menu de Ações ")
        print("1. Cadastrar ação")
        print("2. Listar ações")
        print("3. Voltar ao menu principal")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        if opcao == 1:
            cadastrar_acao(acoes)

        elif opcao == 2:
            listar_acoes(acoes)

        elif opcao == 0:
            break

        else:
            print("Opção inválida.")

def menu_pontuacao():
    while True:
        print("\n PONTUAÇÃO ")
        print("1 - Registrar pontuação")
        print("2 - Listar pontuações")
        print("0 - Voltar")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        if opcao == 1:
            cadastrar_pontuacao(pontuacoes, usuarios, acoes)

        elif opcao == 2:
            listar_pontuacoes(pontuacoes)

        elif opcao == 0:
            break

        else:
            print("Opção inválida.")

def menu_principal(): 
    
    while True:
        print("\n SOULGUIDE AI")
        print("1 - Gerenciar Usuários")
        print("2 - Gerenciar Missões")
        print("3 - Gerenciar Ações")
        print("4 - Gerenciar Pontuação")
        print("5 - Mostrar Sugestões")
        print("0 - Sair")

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        if opcao == 1:
            menu_usuarios()

        elif opcao == 2:
            menu_missoes()

        elif opcao == 3:
            menu_acoes()

        elif opcao == 4:
            menu_pontuacao()

        elif opcao == 5:
            mostrar_sugestoes(usuarios, missoes, acoes, pontuacoes)

        elif opcao == 0:
            print("Saindo do programa...")
            break

        else:
            print("Opção inválida.")

menu_principal()