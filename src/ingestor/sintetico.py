import random
from decimal import Decimal


def gerar_contrato(sorteador):
    return {
        "id_contrato": f"CTR-{sorteador.randint(1, 999999):06d}",
        "valor_liberado": Decimal(sorteador.randint(100_000, 3_000_000)) / 100,
        "prazo_meses": sorteador.choice([12, 24, 36, 48, 60]),
        "taxa_juros_ao_mes": Decimal(sorteador.choice(TAXAS_OBSERVADAS)) / 100,
    }

def gerar_contratos(quantidade: int, seed: int) -> list[dict]:
    sorteador = random.Random(seed)

    return [gerar_contrato(sorteador) for _ in range(quantidade)]

# Taxas ao mês (%) do consignado privado, uma por banco.
# Fonte: API de taxas diárias do BCB, modalidade
# "Crédito pessoal consignado privado - Prefixado", janela de 08/12 a 14/12/2026 (50 bancos).
TAXAS_OBSERVADAS = [
    "1.61", "1.83", "1.91", "2.07", "2.32", "2.34", "2.35", "2.38", "2.51", "2.64",
    "2.72", "2.77", "2.87", "2.88", "2.93", "3.08", "3.12", "3.13", "3.32", "3.33",
    "3.37", "3.39", "3.41", "3.43", "3.51", "3.65", "3.66", "3.72", "3.76", "3.78",
    "3.8", "3.88", "3.92", "3.96", "4.0", "4.01", "4.07", "4.13", "4.21", "4.22",
    "4.32", "4.35", "4.43", "4.44", "4.65", "4.8", "4.96", "4.98", "5.1", "5.63",
]
