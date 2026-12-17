
"""
Módulo responsável pelo CRUD de missões do SoulGuide AI.
"""

import sqlite3

from banco import conectar


def cadastrar_missao() -> None:
    """
    Solicita os dados de uma missão e registra no banco de dados.

    Returns:
        None: apresenta o resultado do cadastro na tela.
    """
    print("\n--- CADASTRAR MISSÃO ---")

    try:
        codigo: int = int(input("Digite o código da missão: "))
        pontos: int = int(input("Digite a quantidade de pontos: "))
    except ValueError:
        print("Código e pontos devem ser números inteiros.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    if pontos < 0:
        print("A pontuação não pode ser negativa.")
        return None

    nome: str = input("Digite o nome da missão: ").strip()
    descricao: str = input("Digite a descrição da missão: ").strip()

    if not nome or not descricao:
        print("Nome e descrição são obrigatórios.")
        return None

    try:
        with conectar() as conexao:
            conexao.execute(
                """
                INSERT INTO missoes (codigo, nome, descricao, pontos)
                VALUES (?, ?, ?, ?)
                """,
                (codigo, nome, descricao, pontos)
            )

        print("Missão cadastrada com sucesso.")

    except sqlite3.IntegrityError:
        print("Já existe uma missão com esse código.")

    except sqlite3.Error as erro:
        print(f"Erro ao cadastrar missão: {erro}")


def listar_missoes() -> None:
    """
    Consulta e exibe todas as missões cadastradas no banco de dados.

    Returns:
        None: apresenta os registros ou uma mensagem na tela.
    """
    print("\n--- LISTA DE MISSÕES ---")

    try:
        with conectar() as conexao:
            missoes = conexao.execute(
                """
                SELECT codigo, nome, descricao, pontos
                FROM missoes
                ORDER BY codigo
                """
            ).fetchall()

        if not missoes:
            print("Nenhuma missão cadastrada.")
            return None

        for missao in missoes:
            print(
                f"Código: {missao['codigo']} | "
                f"Nome: {missao['nome']} | "
                f"Descrição: {missao['descricao']} | "
                f"Pontos: {missao['pontos']}"
            )

    except sqlite3.Error as erro:
        print(f"Erro ao consultar missões: {erro}")


def alterar_missao() -> None:
    """
    Atualiza o nome, a descrição e os pontos de uma missão pelo código.

    Returns:
        None: apresenta o resultado da alteração na tela.
    """
    print("\n--- ALTERAR MISSÃO ---")

    try:
        codigo: int = int(input("Digite o código da missão: "))
        pontos: int = int(input("Digite a nova quantidade de pontos: "))
    except ValueError:
        print("Código e pontos devem ser números inteiros.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    if pontos < 0:
        print("A pontuação não pode ser negativa.")
        return None

    nome: str = input("Digite o novo nome: ").strip()
    descricao: str = input("Digite a nova descrição: ").strip()

    if not nome or not descricao:
        print("Nome e descrição são obrigatórios.")
        return None

    try:
        with conectar() as conexao:
            cursor = conexao.execute(
                """
                UPDATE missoes
                SET nome = ?, descricao = ?, pontos = ?
                WHERE codigo = ?
                """,
                (nome, descricao, pontos, codigo)
            )

            if cursor.rowcount == 0:
                print("Missão não encontrada.")
            else:
                print("Missão alterada com sucesso.")

    except sqlite3.Error as erro:
        print(f"Erro ao alterar missão: {erro}")


def excluir_missao() -> None:
    """
    Exclui uma missão do banco de dados utilizando seu código.

    Returns:
        None: apresenta o resultado da exclusão na tela.
    """
    print("\n--- EXCLUIR MISSÃO ---")

    try:
        codigo: int = int(input("Digite o código da missão: "))
    except ValueError:
        print("O código deve ser um número inteiro.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    try:
        with conectar() as conexao:
            cursor = conexao.execute(
                "DELETE FROM missoes WHERE codigo = ?",
                (codigo,)
            )

            if cursor.rowcount == 0:
                print("Missão não encontrada.")
            else:
                print("Missão excluída com sucesso.")

    except sqlite3.IntegrityError:
        print(
            "Não é possível excluir esta missão, "
            "pois existem registros vinculados a ela."
        )

    except sqlite3.Error as erro:
        print(f"Erro ao excluir missão: {erro}")
