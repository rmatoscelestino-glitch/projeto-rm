from models.imovel import Apartamento, Casa, Estudio
from typing import Dict, List

VALOR_CONTRATO = 2000.0
MAX_PARCELAS_CONTRATO = 5


def _instanciar_imovel(tipo: str):
    """Cria a instância do imóvel de acordo com o tipo informado."""
    if tipo == "apartamento":
        return Apartamento()
    if tipo == "casa":
        return Casa()
    if tipo == "estudio":
        return Estudio()
    raise ValueError("Tipo de imóvel inválido.")


def _acrescimo_quartos(tipo: str, quartos: int) -> float:
    """Aplica acréscimo conforme o tipo e quantidade de quartos."""
    if tipo == "apartamento" and quartos == 2:
        return 200.0
    if tipo == "casa" and quartos == 2:
        return 250.0
    return 0.0


def _acrescimo_garagem(tipo: str, incluir_garagem: bool) -> float:
    """Aplica acréscimo para garagem em casa ou apartamento."""
    if tipo in ("apartamento", "casa") and incluir_garagem:
        return 300.0
    return 0.0


def _estacionamento_estudio(vagas: int) -> float:
    """
    Calcula acréscimo para estúdio conforme número de vagas.
    - 0 vagas = sem acréscimo
    - até 2 vagas = R$ 250,00 (pacote)
    - acima de 2 vagas = R$ 250 + 60 por vaga adicional
    """
    if vagas <= 0:
        return 0.0
    if vagas <= 2:
        return 250.0
    return 250.0 + 60.0 * (vagas - 2)


def _desconto_apartamento(tipo: str, possui_criancas: bool, valor: float) -> float:
    """Desconto de 5% apenas para apartamento sem crianças."""
    if tipo == "apartamento" and not possui_criancas:
        return round(valor * 0.05, 2)
    return 0.0


def _parcelas_contrato(valor: float, max_parcelas: int) -> List[float]:
    """Cria lista com valores das parcelas do contrato até o limite definido."""
    return [round(valor / n, 2) for n in range(1, max_parcelas + 1)]


def gerar_orcamento(
    tipo_imovel: str,
    quartos: int,
    possui_criancas: bool,
    incluir_garagem: bool,
    vagas_estudio: int = 0
) -> Dict:
    """
    Gera o orçamento completo do imóvel com base nas regras de negócio.
    Retorna um dicionário contendo todos os detalhes e valores.
    """

    # Validação: estúdio não pode ter 2 quartos
    if tipo_imovel == "estudio" and quartos > 1:
        raise ValueError("Estúdio não pode ter mais de 1 quarto.")

    imovel = _instanciar_imovel(tipo_imovel)

    # Cálculos de acréscimos
    acrescimo_quartos = _acrescimo_quartos(tipo_imovel, quartos)
    acrescimo_garagem = _acrescimo_garagem(tipo_imovel, incluir_garagem)

    estacionamento_estudio = 0.0
    if tipo_imovel == "estudio":
        estacionamento_estudio = _estacionamento_estudio(vagas_estudio)

    # Valor base e desconto
    valor_mensal_base = imovel.base + acrescimo_quartos + acrescimo_garagem + estacionamento_estudio
    desconto = _desconto_apartamento(tipo_imovel, possui_criancas, valor_mensal_base)
    valor_mensal_final = round(valor_mensal_base - desconto, 2)

    # Monta retorno
    return {
        "tipo_imovel": tipo_imovel,
        "quartos": quartos,
        "possui_criancas": possui_criancas,
        "incluir_garagem": incluir_garagem,
        "vagas_estudio": vagas_estudio if tipo_imovel == "estudio" else 0,
        "valor_mensal_base": round(valor_mensal_base, 2),
        "acrescimo_quartos": round(acrescimo_quartos, 2),
        "acrescimo_garagem": round(acrescimo_garagem, 2),
        "desconto_apartamento": round(desconto, 2),
        "valor_mensal_final": valor_mensal_final,
        "valor_contrato": VALOR_CONTRATO,
        "parcelas_contrato": _parcelas_contrato(VALOR_CONTRATO, MAX_PARCELAS_CONTRATO),
    }