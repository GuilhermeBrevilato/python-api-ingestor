import asyncio

import httpx

from ingestor.cliente_http import extrair_varios

URLS = [
    "https://api.exemplo.test/a",
    "https://api.exemplo.test/b",
    "https://api.exemplo.test/c",
]


async def nao_esperar(segundos):
    pass

def escolher_limite_superior(minimo, maximo):
    return maximo

def simular_api(request):
    return httpx.Response(200, json={"origem": str(request.url)})

def simular_api_com_falha_em_b(request):
    if str(request.url) == "https://api.exemplo.test/b":
        return httpx.Response(404)

    return httpx.Response(200, json={"origem": str(request.url)})

async def cenario(api):
    transporte = httpx.MockTransport(api)
    async with httpx.AsyncClient(transport=transporte) as client:
        return await extrair_varios(
            client,
            URLS,
            limite=2,
            aguardar=nao_esperar,
            sortear=escolher_limite_superior,
        )

def test_todas_as_urls_voltam_com_o_seu_dado():
    # Executar
    sucessos, falhas = asyncio.run(cenario(simular_api))

    # Conferir
    assert sucessos == {
        "https://api.exemplo.test/a": {"origem": "https://api.exemplo.test/a"},
        "https://api.exemplo.test/b": {"origem": "https://api.exemplo.test/b"},
        "https://api.exemplo.test/c": {"origem": "https://api.exemplo.test/c"},
    }
    assert falhas == {} # 1. só a b falhou?

def test_uma_url_falhando_nao_derruba_as_outras():
    # executar
    sucessos, falhas = asyncio.run(cenario(simular_api_com_falha_em_b))

    # conferir
    assert sucessos == {
        "https://api.exemplo.test/a": {"origem": "https://api.exemplo.test/a"},
        "https://api.exemplo.test/c": {"origem": "https://api.exemplo.test/c"},
    }

    assert list(falhas) == ["https://api.exemplo.test/b"]
    assert isinstance(falhas["https://api.exemplo.test/b"], httpx.HTTPStatusError)
    assert falhas["https://api.exemplo.test/b"].response.status_code == 404

def test_nunca_passa_do_limite_de_concorrencia():
    # Preparar
    placar = {"agora": 0, "pico": 0}

    async def simular_api_lenta(request):
        placar["agora"] += 1
        placar["pico"] = max(placar["pico"], placar["agora"])
        await asyncio.sleep(0.01)
        placar["agora"] -= 1
        return httpx.Response(200, json={"origem": str(request.url)})

    # Executar
    asyncio.run(cenario(simular_api_lenta))

    # Conferir
    assert placar["pico"] == 2
