"""Módulo para cálculo do IRPF mensal.

Tabela mensal (valores compatíveis com exemplos fornecidos):
- até 1.903,98: isento
- 1.903,99 a 2.826,65: 7,5% - parcela a deduzir 142,80
- 2.826,66 a 3.751,05: 15%  - parcela a deduzir 354,80
- 3.751,06 a 4.664,68: 22,5% - parcela a deduzir 636,13
- acima de 4.664,68: 27,5% - parcela a deduzir 869,36

Desconto por dependente: 189.59 (por dependente)
Desconto simplificado: 528.00

Fornece a função `calculate_irpf(salario_bruto, num_dependentes, use_simplificado=True)`
que retorna um dicionário com os resultados.
"""

from typing import Dict

# Constantes
DESCONTO_POR_DEPENDENTE = 189.59
DESCONTO_SIMPLIFICADO = 528.00

# Tabela: cada entrada é (limite_inferior, limite_superior, aliquota, parcela_deduzir)
TAX_TABLE = [
    (0.00, 1903.98, 0.0, 0.0),
    (1903.99, 2826.65, 0.075, 142.80),
    (2826.66, 3751.05, 0.15, 354.80),
    (3751.06, 4664.68, 0.225, 636.13),
    (4664.69, float("inf"), 0.275, 869.36),
]


def _find_tax_bracket(salario_base: float):
    for low, high, rate, ded in TAX_TABLE:
        if low <= salario_base <= high:
            return rate, ded
    # fallback (não deve ocorrer)
    return 0.0, 0.0


def calculate_irpf(
    salario_bruto: float, num_dependentes: int, use_simplificado: bool = True
) -> Dict[str, float]:
    """Calcula IRPF mensal.

    Args:
        salario_bruto: salário bruto mensal (float)
        num_dependentes: inteiro >= 0
        use_simplificado: se True, aplica regra de desconto simplificado:
            usa o desconto por dependentes se for maior que o simplificado;
            caso contrário usa o valor simplificado.
            Se False, sempre usa o desconto por dependente.

    Returns:
        dict com chaves: salario_bruto, num_dependentes, desconto_aplicado,
        salario_base, aliquota, imposto_bruto, parcela_deduzir, ir_devido,
        salario_liquido, aliquota_efetiva
    """
    if salario_bruto < 0:
        raise ValueError("salario_bruto deve ser não-negativo")
    if num_dependentes < 0:
        raise ValueError("num_dependentes deve ser não-negativo")

    desconto_dependentes = round(num_dependentes * DESCONTO_POR_DEPENDENTE, 2)

    if use_simplificado:
        desconto_aplicado = (
            desconto_dependentes
            if desconto_dependentes > DESCONTO_SIMPLIFICADO
            else DESCONTO_SIMPLIFICADO
        )
    else:
        desconto_aplicado = desconto_dependentes

    salario_base = round(salario_bruto - desconto_aplicado, 2)

    aliquota, parcela_deduzir = _find_tax_bracket(salario_base)

    if aliquota == 0.0:
        imposto_bruto = 0.0
        ir_devido = 0.0
    else:
        imposto_bruto = round(salario_base * aliquota, 2)
        ir_devido = round(max(imposto_bruto - parcela_deduzir, 0.0), 2)

    salario_liquido = round(salario_bruto - ir_devido, 2)

    aliquota_efetiva = round(
        (ir_devido / salario_bruto) if salario_bruto > 0 else 0.0, 4
    )

    return {
        "salario_bruto": round(salario_bruto, 2),
        "num_dependentes": int(num_dependentes),
        "desconto_aplicado": round(desconto_aplicado, 2),
        "salario_base": salario_base,
        "aliquota": aliquota,
        "imposto_bruto": imposto_bruto,
        "parcela_deduzir": parcela_deduzir,
        "ir_devido": ir_devido,
        "salario_liquido": salario_liquido,
        "aliquota_efetiva": aliquota_efetiva,
    }


if __name__ == "__main__":
    # Teste rápido
    print(calculate_irpf(4000.0, 2))
