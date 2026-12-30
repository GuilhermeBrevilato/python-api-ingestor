from decimal import Decimal

from ingestor.sintetico import TAXAS_OBSERVADAS, gerar_contratos


def test_mesma_seed_gera_os_mesmos_contratos():
    primeira = gerar_contratos(quantidade=100, seed=42)
    segunda = gerar_contratos(quantidade=100, seed=42)

    assert primeira == segunda


def test_seeds_diferentes_geram_contratos_diferentes():
    com_42 = gerar_contratos(quantidade=100, seed=42)
    com_7 = gerar_contratos(quantidade=100, seed=7)

    assert com_42 != com_7


def test_taxa_vem_da_lista_observada_e_esta_em_fracao():
    permitidas = {Decimal(taxa) for taxa in TAXAS_OBSERVADAS}

    for contrato in gerar_contratos(quantidade=100, seed=42):
        assert contrato["taxa_juros_ao_mes"] * 100 in permitidas


def test_lista_observada_bate_com_o_resumo_bcb():
    taxas = sorted(Decimal(taxa) for taxa in TAXAS_OBSERVADAS)

    assert len(taxas) == 50
    assert taxas[0] == Decimal("1.61")
    assert taxas[-1] == Decimal("5.63")
