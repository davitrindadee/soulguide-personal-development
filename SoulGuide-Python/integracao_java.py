
"""
Módulo responsável pela integração entre o SoulGuide Python
e a API Java do projeto SoulCode.
"""

import json
import requests


URL_BASE: str = "https://soulcode-api.onrender.com"

ENDPOINTS: dict[int, tuple[str, str]] = {
    1: ("Status da API", "/api/status"),
    2: ("Usuários", "/api/usuarios"),
    3: ("Avatares", "/api/avatares"),
    4: ("Missões", "/api/missoes"),
    5: ("Ações", "/api/acoes"),
    6: ("Pontuações", "/api/pontuacoes"),
    7: ("Interações", "/api/interacoes")
}


def exibir_resposta(resposta: requests.Response) -> None:
    """
    Apresenta o conteúdo de uma resposta da API em formato JSON.

    Args:
        resposta: resposta HTTP recebida da API Java.
    """
    try:
        dados = resposta.json()
        print(json.dumps(dados, ensure_ascii=False, indent=4))
    except ValueError:
        print(resposta.text[:1000] or "A API não retornou conteúdo.")


def ler_dados_usuario() -> dict[str, str | int] | None:
    """
    Solicita e valida os dados necessários para cadastrar ou alterar
    um usuário na API Java.

    Returns:
        Dicionário com os dados válidos ou None se houver erro.
    """
    nome: str = input("Nome: ").strip()
    email: str = input("E-mail: ").strip()
    senha: str = input("Senha (mínimo 6 caracteres): ")
    idade_texto: str = input("Idade: ").strip()
    cidade: str = input("Cidade: ").strip()
    interesse: str = input("Interesse: ").strip()

    if not nome or not email or not senha or not cidade or not interesse:
        print("Todos os campos são obrigatórios.")
        return None

    if len(senha) < 6:
        print("A senha deve ter pelo menos 6 caracteres.")
        return None

    if "@" not in email or "." not in email:
        print("Informe um e-mail válido.")
        return None

    try:
        idade: int = int(idade_texto)
    except ValueError:
        print("A idade deve ser um número inteiro.")
        return None

    if idade < 12:
        print("A idade mínima permitida é 12 anos.")
        return None

    return {
        "nome": nome,
        "senha": senha,
        "email": email,
        "idade": idade,
        "cidade": cidade,
        "interesse": interesse
    }


def consultar_endpoint(nome: str, caminho: str) -> None:
    """
    Consulta um endpoint da API Java e apresenta o resultado.

    Args:
        nome: nome do recurso consultado.
        caminho: caminho do endpoint da API.
    """
    url: str = f"{URL_BASE}{caminho}"

    print(f"\nConsultando {nome}...")

    try:
        resposta = requests.get(url, timeout=90)
        resposta.raise_for_status()

        print(f"\nStatus HTTP: {resposta.status_code}")
        print(f"Resultado de {nome}:")
        exibir_resposta(resposta)

    except requests.Timeout:
        print("A API demorou muito para responder.")

    except requests.HTTPError as erro:
        print(f"Erro HTTP: {erro}")
        print(f"Resposta: {resposta.text[:1000]}")

    except requests.RequestException as erro:
        print(f"Erro de conexão: {erro}")


def cadastrar_usuario_java() -> None:
    """
    Cadastra um novo usuário diretamente na API Java utilizando POST.
    """
    print("\n========== CADASTRAR USUÁRIO NA API JAVA ==========")

    dados = ler_dados_usuario()

    if dados is None:
        return

    try:
        resposta = requests.post(
            f"{URL_BASE}/api/usuarios",
            json=dados,
            timeout=90
        )

        if resposta.status_code == 201:
            print("\nUsuário cadastrado com sucesso!")
            exibir_resposta(resposta)

        elif resposta.status_code == 400:
            print("\nA API rejeitou os dados enviados.")
            print(resposta.text[:1000])

        elif resposta.status_code == 409:
            print("\nJá existe um cadastro com esses dados.")
            print(resposta.text[:1000])

        else:
            print(f"\nCadastro não concluído. HTTP {resposta.status_code}")
            print(resposta.text[:1000])

    except requests.Timeout:
        print("A API demorou muito para responder.")

    except requests.RequestException as erro:
        print(f"Erro ao cadastrar usuário: {erro}")


def alterar_usuario_java() -> None:
    """
    Atualiza os dados de um usuário na API Java utilizando PUT.
    """
    print("\n========== ALTERAR USUÁRIO NA API JAVA ==========")

    id_texto: str = input(
        "ID do usuário que deseja alterar: "
    ).strip()

    try:
        usuario_id: int = int(id_texto)
    except ValueError:
        print("O ID deve ser um número inteiro.")
        return

    if usuario_id <= 0:
        print("Informe um ID válido.")
        return

    print("\nInforme os novos dados do usuário:")

    dados = ler_dados_usuario()

    if dados is None:
        return

    try:
        resposta = requests.put(
            f"{URL_BASE}/api/usuarios/{usuario_id}",
            json=dados,
            timeout=90
        )

        if resposta.status_code == 200:
            print("\nUsuário atualizado com sucesso!")
            exibir_resposta(resposta)

        elif resposta.status_code == 404:
            print("Usuário não encontrado.")

        elif resposta.status_code == 400:
            print("A API rejeitou os dados enviados.")
            print(resposta.text[:1000])

        else:
            print(f"Atualização não concluída. HTTP {resposta.status_code}")
            print(resposta.text[:1000])

    except requests.Timeout:
        print("A API demorou muito para responder.")

    except requests.RequestException as erro:
        print(f"Erro ao alterar usuário: {erro}")


def excluir_usuario_java() -> None:
    """
    Exclui um usuário da API Java utilizando DELETE,
    após confirmação do usuário.
    """
    print("\n========== EXCLUIR USUÁRIO DA API JAVA ==========")

    id_texto: str = input(
        "ID do usuário que deseja excluir: "
    ).strip()

    try:
        usuario_id: int = int(id_texto)
    except ValueError:
        print("O ID deve ser um número inteiro.")
        return

    if usuario_id <= 0:
        print("Informe um ID válido.")
        return

    confirmacao: str = input(
        f"Tem certeza que deseja excluir o usuário {usuario_id}? (s/n): "
    ).strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    try:
        resposta = requests.delete(
            f"{URL_BASE}/api/usuarios/{usuario_id}",
            timeout=90
        )

        if resposta.status_code == 204:
            print("\nUsuário excluído com sucesso!")

        elif resposta.status_code == 404:
            print("Usuário não encontrado.")

        else:
            print(f"Exclusão não concluída. HTTP {resposta.status_code}")
            print(resposta.text[:1000])

    except requests.Timeout:
        print("A API demorou muito para responder.")

    except requests.RequestException as erro:
        print(f"Erro ao excluir usuário: {erro}")


def menu_api_java() -> None:
    """
    Apresenta as opções de consulta e gerenciamento da API Java.
    """
    while True:
        print("\n========== INTEGRAÇÃO SOULCODE JAVA ==========")

        for numero, (nome, _) in ENDPOINTS.items():
            print(f"{numero}. Consultar {nome}")

        print("8. Cadastrar usuário na API Java")
        print("9. Alterar usuário na API Java")
        print("10. Excluir usuário na API Java")
        print("0. Voltar")

        try:
            opcao: int = int(input("Escolha uma opção: ").strip())
        except ValueError:
            print("Digite apenas números.")
            continue

        if opcao == 0:
            return

        elif opcao in ENDPOINTS:
            nome, caminho = ENDPOINTS[opcao]
            consultar_endpoint(nome, caminho)

        elif opcao == 8:
            cadastrar_usuario_java()

        elif opcao == 9:
            alterar_usuario_java()

        elif opcao == 10:
            excluir_usuario_java()

        else:
            print("Opção inválida.")
