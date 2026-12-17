
"""
Arquivo principal do sistema SoulGuide AI.

Responsável por apresentar o menu principal e
integrar os módulos do projeto.
"""

from integracao_java import menu_api_java
from clima import consultar_clima
from banco import inicializar_banco

from usuarios import (
    cadastrar_usuario,
    listar_usuarios,
    alterar_usuario,
    excluir_usuario
)

from missoes import (
    cadastrar_missao,
    listar_missoes,
    alterar_missao,
    excluir_missao
)

from acoes import (
    cadastrar_acao,
    listar_acoes,
    alterar_acao,
    excluir_acao
)

from pontuacao import (
    cadastrar_pontuacao,
    listar_pontuacoes,
    alterar_pontuacao,
    excluir_pontuacao
)

from sugestoes import mostrar_sugestao
from exportar_json import menu_exportacao


def ler_opcao() -> int:
    """
    Solicita uma opção numérica ao usuário.

    Returns:
        int: número da opção escolhida ou -1 se for inválida.
    """
    try:
        opcao: int = int(input("Escolha uma opção: "))
        return opcao
    except ValueError:
        print("Digite apenas números.")
        return -1


def menu_usuarios() -> None:
    """
    Apresenta o submenu de gerenciamento de usuários.

    Permite cadastrar, listar, alterar e excluir usuários.

    Returns:
        None: executa as operações escolhidas pelo usuário.
    """
    while True:
        print("\n========== USUÁRIOS ==========")
        print("1. Cadastrar usuário")
        print("2. Listar usuários")
        print("3. Alterar usuário")
        print("4. Excluir usuário")
        print("0. Voltar")

        opcao: int = ler_opcao()

        if opcao == 1:
            cadastrar_usuario()
        elif opcao == 2:
            listar_usuarios()
        elif opcao == 3:
            alterar_usuario()
        elif opcao == 4:
            excluir_usuario()
        elif opcao == 0:
            break
        else:
            print("Opção inválida.")


def menu_missoes() -> None:
    """
    Apresenta o submenu de gerenciamento de missões.

    Permite cadastrar, listar, alterar e excluir missões.

    Returns:
        None: executa as operações escolhidas pelo usuário.
    """
    while True:
        print("\n========== MISSÕES ==========")
        print("1. Cadastrar missão")
        print("2. Listar missões")
        print("3. Alterar missão")
        print("4. Excluir missão")
        print("0. Voltar")

        opcao: int = ler_opcao()

        if opcao == 1:
            cadastrar_missao()
        elif opcao == 2:
            listar_missoes()
        elif opcao == 3:
            alterar_missao()
        elif opcao == 4:
            excluir_missao()
        elif opcao == 0:
            break
        else:
            print("Opção inválida.")


def menu_acoes() -> None:
    """
    Apresenta o submenu de gerenciamento de ações.

    Permite cadastrar, listar, alterar e excluir ações.

    Returns:
        None: executa as operações escolhidas pelo usuário.
    """
    while True:
        print("\n========== AÇÕES ==========")
        print("1. Cadastrar ação")
        print("2. Listar ações")
        print("3. Alterar ação")
        print("4. Excluir ação")
        print("0. Voltar")

        opcao: int = ler_opcao()

        if opcao == 1:
            cadastrar_acao()
        elif opcao == 2:
            listar_acoes()
        elif opcao == 3:
            alterar_acao()
        elif opcao == 4:
            excluir_acao()
        elif opcao == 0:
            break
        else:
            print("Opção inválida.")


def menu_pontuacoes() -> None:
    """
    Apresenta o submenu de gerenciamento de pontuações.

    Permite cadastrar, listar, alterar e excluir pontuações.

    Returns:
        None: executa as operações escolhidas pelo usuário.
    """
    while True:
        print("\n========== PONTUAÇÕES ==========")
        print("1. Cadastrar pontuação")
        print("2. Listar pontuações")
        print("3. Alterar pontuação")
        print("4. Excluir pontuação")
        print("0. Voltar")

        opcao: int = ler_opcao()

        if opcao == 1:
            cadastrar_pontuacao()
        elif opcao == 2:
            listar_pontuacoes()
        elif opcao == 3:
            alterar_pontuacao()
        elif opcao == 4:
            excluir_pontuacao()
        elif opcao == 0:
            break
        else:
            print("Opção inválida.")


def menu_principal() -> None:
    """
    Apresenta o menu principal do SoulGuide AI.

    Direciona o usuário para os módulos e funcionalidades
    disponíveis no sistema.

    Returns:
        None: mantém o menu ativo até o usuário escolher sair.
    """
    while True:
        print("\n========== SOULGUIDE AI ==========")
        print("1. Gerenciar usuários")
        print("2. Gerenciar missões")
        print("3. Gerenciar ações")
        print("4. Gerenciar pontuações")
        print("5. Mostrar sugestões sustentáveis")
        print("6. Exportar dados para JSON")
        print("7. Consultar clima e dicas sustentáveis")
        print("8. Consultar API Java SoulCode")
        print("0. Sair")

        opcao: int = ler_opcao()

        if opcao == 1:
            menu_usuarios()
        elif opcao == 2:
            menu_missoes()
        elif opcao == 3:
            menu_acoes()
        elif opcao == 4:
            menu_pontuacoes()
        elif opcao == 5:
            mostrar_sugestao()
        elif opcao == 6:
            menu_exportacao()
        elif opcao == 7:
            consultar_clima()
        elif opcao == 8:
            menu_api_java()
        elif opcao == 0:
            print("Encerrando o SoulGuide AI. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")


def main() -> None:
    """
    Inicializa o banco de dados e executa o sistema.

    Returns:
        None: inicia o funcionamento do programa.
    """
    inicializar_banco()
    menu_principal()


if __name__ == "__main__":
    main()
