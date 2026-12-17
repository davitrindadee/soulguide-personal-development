
"""
Módulo responsável pelo CRUD de ações do SoulGuide AI.
"""

import sqlite3

from banco import conectar


def cadastrar_acao() -> None:
    """
    Solicita os dados de uma ação e registra no banco de dados.

    Returns:
        None: apresenta o resultado do cadastro na tela.
    """
    print("\n--- CADASTRAR AÇÃO ---")

    try:
        codigo: int = int(input("Digite o código da ação: "))
        pontos: int = int(input("Digite os pontos da ação: "))
    except ValueError:
        print("Código e pontos devem ser números inteiros.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    if pontos < 0:
        print("Os pontos não podem ser negativos.")
        return None

    nome: str = input("Digite o nome da ação: ").strip()
    categoria: str = input("Digite a categoria da ação: ").strip()

    if not nome or not categoria:
        print("Nome e categoria são obrigatórios.")
        return None

    try:
        with conectar() as conexao:
            conexao.execute(
                """
                INSERT INTO acoes (codigo, nome, categoria, pontos)
                VALUES (?, ?, ?, ?)
                """,
                (codigo, nome, categoria, pontos)
            )

        print("Ação cadastrada com sucesso.")

    except sqlite3.IntegrityError:
        print("Já existe uma ação com esse código.")

    except sqlite3.Error as erro:
        print(f"Erro ao cadastrar ação: {erro}")


def listar_acoes() -> None:
    """
    Consulta e exibe todas as ações cadastradas no banco de dados.

    Returns:
        None: apresenta os registros ou uma mensagem na tela.
    """
    print("\n--- LISTA DE AÇÕES ---")

    try:
        with conectar() as conexao:
            acoes = conexao.execute(
                """
                SELECT codigo, nome, categoria, pontos
                FROM acoes
                ORDER BY codigo
                """
            ).fetchall()

        if not acoes:
            print("Nenhuma ação cadastrada.")
            return None

        for acao in acoes:
            print(
                f"Código: {acao['codigo']} | "
                f"Nome: {acao['nome']} | "
                f"Categoria: {acao['categoria']} | "
                f"Pontos: {acao['pontos']}"
            )

    except sqlite3.Error as erro:
        print(f"Erro ao consultar ações: {erro}")


def alterar_acao() -> None:
    """
    Atualiza o nome, a categoria e os pontos de uma ação pelo código.

    Returns:
        None: apresenta o resultado da alteração na tela.
    """
    print("\n--- ALTERAR AÇÃO ---")

    try:
        codigo: int = int(input("Digite o código da ação: "))
        pontos: int = int(input("Digite os novos pontos da ação: "))
    except ValueError:
        print("Código e pontos devem ser números inteiros.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    if pontos < 0:
        print("Os pontos não podem ser negativos.")
        return None

    nome: str = input("Digite o novo nome da ação: ").strip()
    categoria: str = input("Digite a nova categoria: ").strip()

    if not nome or not categoria:
        print("Nome e categoria são obrigatórios.")
        return None

    try:
        with conectar() as conexao:
            cursor = conexao.execute(
                """
                UPDATE acoes
                SET nome = ?, categoria = ?, pontos = ?
                WHERE codigo = ?
                """,
                (nome, categoria, pontos, codigo)
            )

            if cursor.rowcount == 0:
                print("Ação não encontrada.")
            else:
                print("Ação alterada com sucesso.")

    except sqlite3.Error as erro:
        print(f"Erro ao alterar ação: {erro}")


def excluir_acao() -> None:
    """
    Exclui uma ação do banco de dados utilizando seu código.

    Returns:
        None: apresenta o resultado da exclusão na tela.
    """
    print("\n--- EXCLUIR AÇÃO ---")

    try:
        codigo: int = int(input("Digite o código da ação: "))
    except ValueError:
        print("O código deve ser um número inteiro.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    try:
        with conectar() as conexao:
            cursor = conexao.execute(
                "DELETE FROM acoes WHERE codigo = ?",
                (codigo,)
            )

            if cursor.rowcount == 0:
                print("Ação não encontrada.")
            else:
                print("Ação excluída com sucesso.")

    except sqlite3.IntegrityError:
        print(
            "Não é possível excluir esta ação, "
            "pois existem pontuações vinculadas a ela."
        )

    except sqlite3.Error as erro:
        print(f"Erro ao excluir ação: {erro}")
