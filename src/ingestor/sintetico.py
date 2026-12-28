import random
from decimal import Decimal


def gerar_contrato(sorteador):
    return {
        "id_contrato": f"CTR-{sorteador.randint(1, 999999):06d}",
        "valor_liberado": Decimal(sorteador.randint(100_000, 3_000_000)) / 100,
        "prazo_meses": sorteador.choice([12, 24, 36, 48, 60]),
    }

def gerar_contratos(quantidade: int, seed: int) -> list[dict]:
    sorteador = random.Random(seed)

    return [gerar_contrato(sorteador) for _ in range(quantidade)]
