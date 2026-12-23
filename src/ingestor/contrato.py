import logging
from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field, ValidationError, field_validator

logger = logging.getLogger(
    __name__,
)


class TaxaJurosJanela(BaseModel):
    """Uma linha da API de taxas diárias do BCB: a taxa de um banco, numa modalidade,
    numa janela de 5 dias úteis. As taxas chegam em % e são guardadas como fração."""

    inicio_periodo: date = Field(alias="InicioPeriodo")
    fim_periodo: date = Field(alias="FimPeriodo")
    segmento: str = Field(alias="Segmento")
    modalidade: str = Field(alias="Modalidade")
    posicao: int = Field(alias="Posicao")
    instituicao_financeira: str = Field(alias="InstituicaoFinanceira")
    taxa_juros_ao_mes: Decimal = Field(alias="TaxaJurosAoMes")
    taxa_juros_ao_ano: Decimal = Field(alias="TaxaJurosAoAno")
    cnpj8: str = Field(alias="cnpj8")

    @field_validator("taxa_juros_ao_mes", "taxa_juros_ao_ano")
    @classmethod
    def percentual_para_fracao(cls, valor):
        return valor / 100

def validar_lote(linhas: list[dict]) -> tuple[list[TaxaJurosJanela], list[dict]]:
    validos = []
    rejeitados = []
    for linha in linhas:
        try:
            validos.append(TaxaJurosJanela(**linha))
        except ValidationError as erro:
            campos = [problema["loc"][0] for problema in erro.errors()]
            rejeitados.append({"linha": linha, "campos_com_problema": campos})

    logger.info(
        "VALIDAÇÃO DO LOTE | recebidos=%d | validos=%d | rejeitados=%d",
        len(linhas), len(validos), len(rejeitados),
    )
    return validos, rejeitados
