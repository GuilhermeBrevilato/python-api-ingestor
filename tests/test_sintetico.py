from ingestor.sintetico import gerar_contratos


def test_mesma_seed_gera_os_mesmos_contratos():
    primeira = gerar_contratos(quantidade=100, seed=42)
    segunda = gerar_contratos(quantidade=100, seed=42)

    assert primeira == segunda


def test_seeds_diferentes_geram_contratos_diferentes():
    com_42 = gerar_contratos(quantidade=100, seed=42)
    com_7 = gerar_contratos(quantidade=100, seed=7)

    assert com_42 != com_7
