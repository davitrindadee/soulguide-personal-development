
"""
Módulo responsável pelo CRUD de usuários do SoulGuide AI.
"""

import sqlite3

from banco import conectar


def cadastrar_usuario() -> None:
    """
    Solicita os dados de um usuário e salva o cadastro no banco.

    Returns:
        None: apresenta o resultado do cadastro na tela.
    """
    print("\n--- CADASTRAR USUÁRIO ---")

    try:
        codigo: int = int(input("Digite o código do usuário: "))
    except ValueError:
        print("Código inválido. Digite apenas números.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    nome: str = input("Digite o nome do usuário: ").strip()
    email: str = input("Digite o email do usuário: ").strip()

    if not nome or not email:
        print("Nome e email são obrigatórios.")
        return None

    try:
        with conectar() as conexao:
            conexao.execute(
                """
                INSERT INTO usuarios (codigo, nome, email)
                VALUES (?, ?, ?)
                """,
                (codigo, nome, email)
            )

        print("Usuário cadastrado com sucesso.")

    except sqlite3.IntegrityError:
        print("Já existe um usuário com esse código.")

    except sqlite3.Error as erro:
        print(f"Erro ao cadastrar usuário: {erro}")


def listar_usuarios() -> None:
    """
    Consulta e exibe todos os usuários cadastrados no banco.

    Returns:
        None: apresenta os registros ou uma mensagem na tela.
    """
    print("\n--- LISTA DE USUÁRIOS ---")

    try:
        with conectar() as conexao:
            usuarios = conexao.execute(
                """
                SELECT codigo, nome, email
                FROM usuarios
                ORDER BY codigo
                """
            ).fetchall()

        if not usuarios:
            print("Nenhum usuário cadastrado.")
            return None

        for usuario in usuarios:
            print(
                f"Código: {usuario['codigo']} | "
                f"Nome: {usuario['nome']} | "
                f"Email: {usuario['email']}"
            )

    except sqlite3.Error as erro:
        print(f"Erro ao consultar usuários: {erro}")


def alterar_usuario() -> None:
    """
    Localiza um usuário pelo código e atualiza seu nome e email.

    Returns:
        None: apresenta o resultado da alteração na tela.
    """
    print("\n--- ALTERAR USUÁRIO ---")

    try:
        codigo: int = int(
            input("Digite o código do usuário que deseja alterar: ")
        )
    except ValueError:
        print("Código inválido. Digite apenas números.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    nome: str = input("Digite o novo nome: ").strip()
    email: str = input("Digite o novo email: ").strip()

    if not nome or not email:
        print("Nome e email são obrigatórios.")
        return None

    try:
        with conectar() as conexao:
            cursor = conexao.execute(
                """
                UPDATE usuarios
                SET nome = ?, email = ?
                WHERE codigo = ?
                """,
                (nome, email, codigo)
            )

            if cursor.rowcount == 0:
                print("Usuário não encontrado.")
            else:
                print("Usuário alterado com sucesso.")

    except sqlite3.Error as erro:
        print(f"Erro ao alterar usuário: {erro}")


def excluir_usuario() -> None:
    """
    Exclui um usuário do banco de dados utilizando seu código.

    Returns:
        None: apresenta o resultado da exclusão na tela.
    """
    print("\n--- EXCLUIR USUÁRIO ---")

    try:
        codigo: int = int(
            input("Digite o código do usuário que deseja excluir: ")
        )
    except ValueError:
        print("Código inválido. Digite apenas números.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    try:
        with conectar() as conexao:
            cursor = conexao.execute(
                "DELETE FROM usuarios WHERE codigo = ?",
                (codigo,)
            )

            if cursor.rowcount == 0:
                print("Usuário não encontrado.")
            else:
                print("Usuário excluído com sucesso.")

    except sqlite3.IntegrityError:
        print(
            "Não é possível excluir este usuário, "
            "pois existem pontuações vinculadas a ele."
        )

    except sqlite3.Error as erro:
        print(f"Erro ao excluir usuário: {erro}")
