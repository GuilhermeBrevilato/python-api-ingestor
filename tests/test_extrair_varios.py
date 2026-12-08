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

async def cenario():
    transporte = httpx.MockTransport(simular_api)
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
    sucessos, falhas = asyncio.run(cenario())

    # Conferir
    assert sucessos == {
        "https://api.exemplo.test/a": {"origem": "https://api.exemplo.test/a"},
        "https://api.exemplo.test/b": {"origem": "https://api.exemplo.test/b"},
        "https://api.exemplo.test/c": {"origem": "https://api.exemplo.test/c"},
    }
    assert falhas == {}
