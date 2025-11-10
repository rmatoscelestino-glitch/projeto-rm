from services.orcamento_service import gerar_orcamento
from utils.csv_utils import gerar_csv_12_parcelas
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)

MENU_TIPO = {
    "1": "apartamento",
    "2": "casa",
    "3": "estudio"
}

def input_sim_nao(msg: str) -> bool:
    while True:
        v = input(msg).strip().lower()
        if v in ("s", "sim"):
            return True
        if v in ("n", "nao", "não"):
            return False
        print("→ Digite 's' para sim ou 'n' para não.")


def input_int(msg: str, minimo: int = None, maximo: int = None) -> int:
    while True:
        try:
            v = int(input(msg).strip())
            if minimo is not None and v < minimo:
                print(f"→ O valor mínimo é {minimo}.")
                continue
            if maximo is not None and v > maximo:
                print(f"→ O valor máximo é {maximo}.")
                continue
            return v
        except ValueError:
            print("→ Digite um número inteiro válido.")


def escolher_tipo() -> str:
    print("\n=== Sistema de Orçamento R.M ===\n")
    print("Escolha o tipo de imóvel:")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")
    while True:
        op = input("Opção: ").strip()
        if op in MENU_TIPO:
            return MENU_TIPO[op]
        print("→ Opção inválida. Escolha 1, 2 ou 3.")


def formatar_brl(valor: float) -> str:
    """Formata valores para o padrão brasileiro (R$ 1.234,56)."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    tipo = escolher_tipo()

    # Quartos
    if tipo in ("apartamento", "casa"):
        quartos = input_int("Quantidade de quartos (1 ou 2): ", minimo=1, maximo=2)
    else:
        quartos = 1  # Estúdio não varia por quartos

    # Crianças — só perguntar para apartamentos
    if tipo == "apartamento":
        possui_criancas = input_sim_nao("Possui crianças? (s/n): ")
    else:
        possui_criancas = False

    # Garagem / Estacionamento
    vagas = 0
    incluir_garagem = False
    if tipo in ("apartamento", "casa"):
        incluir_garagem = input_sim_nao("Deseja incluir garagem? (s/n): ")
    else:
        print("Para estúdio, estacionamento opcional: R$ 250,00 por 2 vagas; adicionais R$ 60,00 cada.")
        vagas = input_int("Quantas vagas deseja (0 para nenhuma): ", minimo=0)

    # Escolher número de parcelas do contrato
    num_parcelas = input_int("Quantas parcelas do contrato deseja (1 a 5): ", minimo=1, maximo=5)

    # Gera orçamento
    orc = gerar_orcamento(
        tipo_imovel=tipo,
        quartos=quartos,
        possui_criancas=possui_criancas,
        incluir_garagem=incluir_garagem,
        vagas_estudio=vagas
    )

    print("\n--- Orçamento Gerado ---")
    print(f"Tipo do imóvel: {orc['tipo_imovel'].capitalize()}")
    print(f"Valor base: {formatar_brl(orc['valor_mensal_base'])}")
    print(f"Valor final mensal: {formatar_brl(orc['valor_mensal_final'])}")
    print(f"Valor do contrato: {formatar_brl(orc['valor_contrato'])}")

    # Exibe aviso de desconto quando aplicável
    if tipo == "apartamento" and not possui_criancas:
        print(f"Desconto de 5% aplicado por não possuir crianças ({formatar_brl(orc['desconto_apartamento'])}).")

    valor_parcela = orc["valor_contrato"] / num_parcelas
    print(f"\nContrato parcelado em {num_parcelas}x de {formatar_brl(valor_parcela)}")

    if input_sim_nao("\nDeseja gerar CSV com as 12 parcelas (aluguel + contrato)? (s/n): "):
        arquivo = gerar_csv_12_parcelas(orc, pasta=DATA_DIR, num_parcelas=num_parcelas)
        print(f"Arquivo gerado: {arquivo}")

    print("\nObrigado por utilizar o sistema de orçamento R.M!\n")


if __name__ == "__main__":
    main()