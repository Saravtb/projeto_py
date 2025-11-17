"""Script CLI para calcular IRPF mensal."""

import argparse
import json
import sys
from calculator_irpf.calculator import calculate_irpf


def format_currency(value: float, locale: str = "pt") -> str:
    """Formata valor monetário para `pt` (pt-BR) ou `en` (en-US)."""
    if locale == "en":
        return f"$ {value:,.2f}"
    # pt-BR
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    parser = argparse.ArgumentParser(description="Calculadora de IRPF mensal")
    parser.add_argument(
        "salario",
        type=float,
        nargs="?",
        default=None,
        help="Salário bruto mensal (ex: 4000.00)",
    )
    parser.add_argument(
        "dependentes",
        type=int,
        nargs="?",
        default=0,
        help="Número de dependentes (inteiro)",
    )
    parser.add_argument(
        "--no-simplificado",
        dest="simplificado",
        action="store_false",
        help="Não usar desconto simplificado (usar desconto por dependente sempre)",
    )
    parser.add_argument(
        "--json",
        dest="as_json",
        action="store_true",
        help="Imprimir resultado em JSON (útil para automação)",
    )
    parser.add_argument(
        "--locale",
        dest="locale",
        choices=["pt", "en"],
        default="pt",
        help="Formato de moeda/output: 'pt' para pt-BR (padrão) ou 'en' para en-US",
    )
    args = parser.parse_args()

    # Se nenhum salário foi passado, entrar em modo interativo
    if args.salario is None:
        try:
            raw = input("Salário bruto (ex: 4000.00): ").strip()
            raw = raw.replace(",", ".")
            salario = float(raw)
            raw_dep = input("Número de dependentes (enter = 0): ").strip()
            num_dependentes = int(raw_dep) if raw_dep != "" else 0
            use_simplificado = args.simplificado
        except KeyboardInterrupt:
            print("\nOperação cancelada pelo usuário.")
            return
        except Exception:
            print("Entrada inválida. Encerrando.")
            return
    else:
        salario = args.salario
        num_dependentes = args.dependentes
        use_simplificado = args.simplificado

    # Validação básica
    try:
        if salario is None:
            raise ValueError("salario ausente")
        salario = float(salario)
    except Exception:
        print("Salário inválido. Informe um número (ex: 4000 ou 4000.00).", file=sys.stderr)
        sys.exit(1)

    try:
        num_dependentes = int(num_dependentes)
    except Exception:
        print("Número de dependentes inválido. Informe um inteiro >= 0.", file=sys.stderr)
        sys.exit(1)

    if salario < 0 or num_dependentes < 0:
        print("Salário e número de dependentes devem ser não-negativos.", file=sys.stderr)
        sys.exit(1)

    res = calculate_irpf(salario, num_dependentes, use_simplificado=use_simplificado)

    if args.as_json:
        # Serializa apenas valores primitivos; arredonda valores monetários a 2 casas
        res_serial = res.copy()
        for k in ("salario_bruto", "desconto_aplicado", "salario_base", "imposto_bruto", "ir_devido", "salario_liquido"):
            if k in res_serial:
                res_serial[k] = round(res_serial[k], 2)
        print(json.dumps(res_serial, ensure_ascii=False, indent=2))
        return

    print("\nResultados:")
    print(f"Salário bruto: {format_currency(res['salario_bruto'], locale=args.locale)}")
    print(f"Número de dependentes: {res['num_dependentes']}")
    print(f"Desconto aplicado: {format_currency(res['desconto_aplicado'], locale=args.locale)}")
    print(f"Salário base: {format_currency(res['salario_base'], locale=args.locale)}")
    aliquota_pct = f"{res['aliquota']*100:.1f}%" if res["aliquota"] > 0 else "isento"
    print(f"Alíquota: {aliquota_pct}")
    if res["ir_devido"] == 0:
        print("IR devido: isento")
    else:
        print(f"IR devido: {format_currency(res['ir_devido'], locale=args.locale)}")
    print(f"Salário líquido: {format_currency(res['salario_liquido'], locale=args.locale)}")
    if res["aliquota_efetiva"] == 0:
        print("Alíquota efetiva: isento")
    else:
        print(f"Alíquota efetiva: {res['aliquota_efetiva']*100:.2f}%")


if __name__ == "__main__":
    main()
