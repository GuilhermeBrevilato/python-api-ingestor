from decimal import Decimal

from ingestor.contrato import TaxaJurosJanela, validar_lote

LINHA_BOA = {
    "InicioPeriodo": "2026-11-30",
    "FimPeriodo": "2026-12-04",
    "Segmento": "PESSOA FÍSICA",
    "Modalidade": "Crédito pessoal consignado privado",
    "Posicao": 1,
    "InstituicaoFinanceira": "BCO DO BRASIL S.A.",
    "TaxaJurosAoMes": 0.39,
    "TaxaJurosAoAno": 4.79,
    "cnpj8": "00000000",
}

def test_taxas_chegam_em_percentual_e_viram_fracao():
    taxa = TaxaJurosJanela(**LINHA_BOA)
    assert taxa.taxa_juros_ao_mes == Decimal("0.0039")
    assert taxa.taxa_juros_ao_ano == Decimal("0.0479")

def test_cnpj8_com_zeros_a_esquerda_fica_intacto():
    taxa = TaxaJurosJanela(**LINHA_BOA)
    assert taxa.cnpj8 == "00000000"

def test_linha_invalida_vai_para_rejeitados_sem_derrubar_o_lote():
    linha_ruim = {**LINHA_BOA, "TaxaJurosAoMes": "erro"}
    outra_boa = {**LINHA_BOA, "cnpj8": "60518222"}

    validos, rejeitados = validar_lote([LINHA_BOA, linha_ruim, outra_boa])

    assert len(validos) == 2
    assert len(rejeitados) == 1
    assert rejeitados[0]["campos_com_problema"] == ["TaxaJurosAoMes"]
