
"""
Módulo responsável por exportar os dados do SoulGuide AI
para arquivos no formato JSON.
"""

import json
import sqlite3

from datetime import datetime
from pathlib import Path

from banco import conectar


PASTA_EXPORTACAO: Path = Path(__file__).resolve().parent / "exportacoes"

TABELAS: dict[int, str] = {
    1: "usuarios",
    2: "missoes",
    3: "acoes",
    4: "pontuacoes"
}


def buscar_dados(tabela: str) -> list[dict[str, object]] | None:
    """
    Consulta os registros de uma tabela permitida no banco.

    Args:
        tabela: nome da tabela que será consultada.

    Returns:
        Lista de registros encontrados ou None em caso de erro.
    """
    if tabela not in TABELAS.values():
        print("Tabela não permitida para exportação.")
        return None

    try:
        with conectar() as conexao:
            cursor = conexao.execute(f"SELECT * FROM {tabela}")
            registros = cursor.fetchall()

            return [dict(registro) for registro in registros]

    except sqlite3.Error as erro:
        print(f"Erro ao consultar dados: {erro}")
        return None


def salvar_json(nome_arquivo: str, dados: list[dict[str, object]]) -> None:
    """
    Salva uma lista de registros em um arquivo JSON.

    Args:
        nome_arquivo: nome do arquivo que será criado.
        dados: registros que serão exportados.
    """
    try:
        PASTA_EXPORTACAO.mkdir(parents=True, exist_ok=True)

        caminho = PASTA_EXPORTACAO / nome_arquivo

        with caminho.open("w", encoding="utf-8") as arquivo:
            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

        print(f"Arquivo exportado com sucesso: {caminho}")

    except (OSError, TypeError) as erro:
        print(f"Erro ao salvar o arquivo JSON: {erro}")


def exportar_tabela(tabela: str) -> None:
    """
    Consulta uma tabela e exporta seus registros para JSON.

    Args:
        tabela: nome da tabela que será exportada.
    """
    dados = buscar_dados(tabela)

    if dados is None:
        return

    if not dados:
        print("Não existem registros para exportar.")
        return

    nome_arquivo = (
        f"{tabela}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    )

    salvar_json(nome_arquivo, dados)


def exportar_todos() -> None:
    """
    Consulta todas as tabelas e exporta os dados para um único JSON.
    """
    dados_completos: dict[str, list[dict[str, object]]] = {}

    for tabela in TABELAS.values():
        dados = buscar_dados(tabela)

        if dados is None:
            print("Não foi possível concluir a exportação.")
            return

        dados_completos[tabela] = dados

    try:
        PASTA_EXPORTACAO.mkdir(parents=True, exist_ok=True)

        nome_arquivo = (
            f"soulguide_completo_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )

        caminho = PASTA_EXPORTACAO / nome_arquivo

        with caminho.open("w", encoding="utf-8") as arquivo:
            json.dump(
                dados_completos,
                arquivo,
                ensure_ascii=False,
                indent=4
            )

        print(f"Todos os dados foram exportados: {caminho}")

    except (OSError, TypeError) as erro:
        print(f"Erro ao exportar os dados: {erro}")


def menu_exportacao() -> None:
    """
    Apresenta as opções de exportação dos dados para JSON.
    """
    while True:
        print("\n--- EXPORTAÇÃO DE DADOS JSON ---")
        print("1. Exportar usuários")
        print("2. Exportar missões")
        print("3. Exportar ações")
        print("4. Exportar pontuações")
        print("5. Exportar todos os dados")
        print("0. Voltar")

        try:
            opcao: int = int(input("Escolha uma opção: ").strip())
        except ValueError:
            print("Digite apenas números.")
            continue

        if opcao in TABELAS:
            exportar_tabela(TABELAS[opcao])

        elif opcao == 5:
            exportar_todos()

        elif opcao == 0:
            return

        else:
            print("Opção inválida.")
