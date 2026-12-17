
"""
Módulo responsável pelo CRUD de pontuações do SoulGuide AI.
"""

import sqlite3

from banco import conectar


def cadastrar_pontuacao() -> None:
    """
    Registra uma pontuação vinculando um usuário a uma ação cadastrada.

    Os pontos são obtidos automaticamente a partir da ação escolhida.

    Returns:
        None: apresenta o resultado do cadastro na tela.
    """
    print("\n--- REGISTRAR PONTUAÇÃO ---")

    try:
        codigo_usuario: int = int(input("Digite o código do usuário: "))
        codigo_acao: int = int(input("Digite o código da ação: "))
    except ValueError:
        print("Os códigos devem ser números inteiros.")
        return None

    if codigo_usuario <= 0 or codigo_acao <= 0:
        print("Os códigos devem ser maiores que zero.")
        return None

    try:
        with conectar() as conexao:
            usuario = conexao.execute(
                "SELECT codigo, nome FROM usuarios WHERE codigo = ?",
                (codigo_usuario,)
            ).fetchone()

            acao = conexao.execute(
                "SELECT codigo, nome, pontos FROM acoes WHERE codigo = ?",
                (codigo_acao,)
            ).fetchone()

            if usuario is None:
                print("Usuário não encontrado.")
                return None

            if acao is None:
                print("Ação não encontrada.")
                return None

            conexao.execute(
                """
                INSERT INTO pontuacoes
                (codigo_usuario, codigo_acao, pontos)
                VALUES (?, ?, ?)
                """,
                (codigo_usuario, codigo_acao, acao["pontos"])
            )

        print("Pontuação registrada com sucesso.")
        print(f"Usuário: {usuario['nome']}")
        print(f"Ação: {acao['nome']}")
        print(f"Pontos recebidos: {acao['pontos']}")

    except sqlite3.Error as erro:
        print(f"Erro ao registrar pontuação: {erro}")


def listar_pontuacoes() -> None:
    """
    Consulta as pontuações e exibe os nomes dos usuários e das ações.

    Returns:
        None: apresenta os registros ou uma mensagem na tela.
    """
    print("\n--- LISTA DE PONTUAÇÕES ---")

    try:
        with conectar() as conexao:
            pontuacoes = conexao.execute(
                """
                SELECT
                    p.codigo,
                    u.nome AS usuario,
                    a.nome AS acao,
                    p.pontos
                FROM pontuacoes p
                INNER JOIN usuarios u
                    ON p.codigo_usuario = u.codigo
                INNER JOIN acoes a
                    ON p.codigo_acao = a.codigo
                ORDER BY p.codigo
                """
            ).fetchall()

        if not pontuacoes:
            print("Nenhuma pontuação registrada.")
            return None

        for pontuacao in pontuacoes:
            print(
                f"Código: {pontuacao['codigo']} | "
                f"Usuário: {pontuacao['usuario']} | "
                f"Ação: {pontuacao['acao']} | "
                f"Pontos: {pontuacao['pontos']}"
            )

    except sqlite3.Error as erro:
        print(f"Erro ao consultar pontuações: {erro}")


def alterar_pontuacao() -> None:
    """
    Altera o usuário ou a ação vinculada a uma pontuação.

    Atualiza automaticamente os pontos conforme a ação escolhida.

    Returns:
        None: apresenta o resultado da alteração na tela.
    """
    print("\n--- ALTERAR PONTUAÇÃO ---")

    try:
        codigo: int = int(input("Digite o código da pontuação: "))
        codigo_usuario: int = int(
            input("Digite o novo código do usuário: ")
        )
        codigo_acao: int = int(
            input("Digite o novo código da ação: ")
        )
    except ValueError:
        print("Os códigos devem ser números inteiros.")
        return None

    if codigo <= 0 or codigo_usuario <= 0 or codigo_acao <= 0:
        print("Todos os códigos devem ser maiores que zero.")
        return None

    try:
        with conectar() as conexao:
            pontuacao = conexao.execute(
                "SELECT codigo FROM pontuacoes WHERE codigo = ?",
                (codigo,)
            ).fetchone()

            usuario = conexao.execute(
                "SELECT codigo FROM usuarios WHERE codigo = ?",
                (codigo_usuario,)
            ).fetchone()

            acao = conexao.execute(
                "SELECT codigo, pontos FROM acoes WHERE codigo = ?",
                (codigo_acao,)
            ).fetchone()

            if pontuacao is None:
                print("Pontuação não encontrada.")
                return None

            if usuario is None:
                print("Usuário não encontrado.")
                return None

            if acao is None:
                print("Ação não encontrada.")
                return None

            conexao.execute(
                """
                UPDATE pontuacoes
                SET codigo_usuario = ?,
                    codigo_acao = ?,
                    pontos = ?
                WHERE codigo = ?
                """,
                (codigo_usuario, codigo_acao, acao["pontos"], codigo)
            )

        print("Pontuação alterada com sucesso.")

    except sqlite3.Error as erro:
        print(f"Erro ao alterar pontuação: {erro}")


def excluir_pontuacao() -> None:
    """
    Exclui um registro de pontuação utilizando seu código.

    Returns:
        None: apresenta o resultado da exclusão na tela.
    """
    print("\n--- EXCLUIR PONTUAÇÃO ---")

    try:
        codigo: int = int(input("Digite o código da pontuação: "))
    except ValueError:
        print("O código deve ser um número inteiro.")
        return None

    if codigo <= 0:
        print("O código deve ser maior que zero.")
        return None

    try:
        with conectar() as conexao:
            cursor = conexao.execute(
                "DELETE FROM pontuacoes WHERE codigo = ?",
                (codigo,)
            )

            if cursor.rowcount == 0:
                print("Pontuação não encontrada.")
            else:
                print("Pontuação excluída com sucesso.")

    except sqlite3.Error as erro:
        print(f"Erro ao excluir pontuação: {erro}")
