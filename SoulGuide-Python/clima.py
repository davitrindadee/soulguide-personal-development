
"""
Módulo responsável por consultar informações climáticas
utilizando a API pública Open-Meteo.
"""

import requests

URL_GEOCODING: str = "https://geocoding-api.open-meteo.com/v1/search"
URL_PREVISAO: str = "https://api.open-meteo.com/v1/forecast"


def buscar_coordenadas(cidade: str) -> dict[str, object] | None:
    """
    Busca latitude e longitude de uma cidade utilizando a API Open-Meteo.

    Args:
        cidade: nome da cidade informada pelo usuário.

    Returns:
        Dados da cidade encontrada ou None se ocorrer algum erro.
    """
    parametros: dict[str, object] = {
        "name": cidade,
        "count": 1,
        "language": "pt",
        "format": "json"
    }

    try:
        resposta = requests.get(
            URL_GEOCODING,
            params=parametros,
            timeout=10
        )

        resposta.raise_for_status()
        dados = resposta.json()

        resultados = dados.get("results", [])

        if not resultados:
            print("Cidade não encontrada.")
            return None

        return resultados[0]

    except requests.RequestException as erro:
        print(f"Erro ao buscar cidade: {erro}")
        return None

    except (ValueError, AttributeError, TypeError) as erro:
        print(f"Erro ao interpretar os dados da cidade: {erro}")
        return None


def consultar_clima() -> None:
    """
    Consulta as condições climáticas de uma cidade e apresenta
    informações e dicas sustentáveis ao usuário.

    Returns:
        None: os resultados são apresentados diretamente na tela.
    """
    print("\n========== CONSULTA CLIMÁTICA ==========")

    cidade: str = input("Digite o nome da cidade: ").strip()

    if not cidade:
        print("Informe uma cidade válida.")
        return

    dados_cidade = buscar_coordenadas(cidade)

    if dados_cidade is None:
        return

    latitude = dados_cidade.get("latitude")
    longitude = dados_cidade.get("longitude")

    if latitude is None or longitude is None:
        print("Não foi possível localizar as coordenadas da cidade.")
        return

    parametros: dict[str, object] = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,relative_humidity_2m,"
            "precipitation,weather_code"
        ),
        "timezone": "auto"
    }

    try:
        resposta = requests.get(
            URL_PREVISAO,
            params=parametros,
            timeout=10
        )

        resposta.raise_for_status()
        dados = resposta.json()

        clima = dados.get("current")

        if not isinstance(clima, dict):
            print("Não foi possível obter os dados climáticos.")
            return

        temperatura = clima.get("temperature_2m")
        umidade = clima.get("relative_humidity_2m")
        precipitacao = clima.get("precipitation")

        if temperatura is None or umidade is None or precipitacao is None:
            print("A API não retornou todas as informações necessárias.")
            return

        print("\n========== RESULTADO ==========")
        print(f"Cidade: {dados_cidade.get('name', cidade)}")
        print(f"País: {dados_cidade.get('country', 'Não informado')}")
        print(f"Temperatura: {temperatura} °C")
        print(f"Umidade: {umidade}%")
        print(f"Precipitação: {precipitacao} mm")

        print("\n--- DICA SUSTENTÁVEL ---")

        if precipitacao > 0:
            print(
                "Está chovendo! Aproveite para captar água da chuva "
                "e utilizá-la na limpeza ou rega de plantas."
            )
        else:
            print(
                "Não há precipitação registrada neste momento. "
                "Economize água e evite desperdícios."
            )

    except requests.RequestException as erro:
        print(f"Erro ao consultar previsão do tempo: {erro}")

    except (ValueError, TypeError, AttributeError) as erro:
        print(f"Erro ao interpretar os dados climáticos: {erro}")
