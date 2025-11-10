import csv
from datetime import date
from pathlib import Path
from typing import Dict


def _brl(v: float) -> str:
    """Formata valores para o padrão brasileiro (R$ 1.234,56)."""
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def gerar_csv_12_parcelas(orcamento: Dict, pasta: Path, num_parcelas: int = 5) -> Path:
    """
    Gera um CSV com 12 linhas (meses 1..12), contendo:
    - Aluguel mensal (valor_mensal_final)
    - Parcela do contrato (somente nos meses até num_parcelas)
    - Total do mês (aluguel + contrato)
    
    Observações:
    - Cabeçalhos sem acentuação para evitar erros no Excel
    - Cria novo arquivo automaticamente se já existir (ex: _1, _2, etc.)
    - Usa codificação UTF-8-SIG para compatibilidade total com Excel
    """

    aluguel = float(orcamento["valor_mensal_final"])
    parcela_contrato = round(float(orcamento["valor_contrato"]) / num_parcelas, 2)

    hoje = date.today()
    base_name = f"orcamento_{hoje.year}_{hoje.month:02d}_{hoje.day:02d}"
    caminho = pasta / f"{base_name}.csv"

    # Evita erro se o arquivo já existir ou estiver aberto no Excel
    contador = 1
    while caminho.exists():
        caminho = pasta / f"{base_name}_{contador}.csv"
        contador += 1

    with open(caminho, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")

        # Cabeçalho sem acentos
        writer.writerow([
            "Mes",
            "Tipo Imovel",
            "Quartos",
            "Aluguel (R$)",
            "Parcela Contrato (R$)",
            "Total Mes (R$)",
        ])

        for mes in range(1, 13):
            parcela = parcela_contrato if mes <= num_parcelas else 0.0
            total_mes = round(aluguel + parcela, 2)
            writer.writerow([
                mes,
                orcamento["tipo_imovel"],
                orcamento["quartos"],
                f"{aluguel:.2f}".replace(".", ","),
                f"{parcela:.2f}".replace(".", ","),
                f"{total_mes:.2f}".replace(".", ","),
            ])

    return caminho