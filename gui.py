"""GUI opcional usando Flet para a Calculadora de IRPF.

Este arquivo tenta importar `flet`. Se não estiver instalado, imprime uma
mensagem com instruções para instalação. Não instala dependências automaticamente.

Uso:
  python gui.py

Requisitos (opcional):
  pip install flet
"""

from pathlib import Path
import argparse
import sys

try:
    import flet as ft
except Exception:  # pragma: no cover - ambiente sem flet
    print("Flet não está instalado. Para usar a GUI, rode: python -m pip install flet")
    raise

from calculator_irpf.calculator import calculate_irpf


def main(page: ft.Page):
    page.title = "Calculadora IRPF - GUI"

    salario = ft.TextField(label="Salário bruto", width=200, value="4000.00")
    dependentes = ft.TextField(label="Dependentes", width=120, value="2")
    simplificado = ft.Checkbox(label="Usar desconto simplificado (528,00)", value=True)

    resultado = ft.Column([], spacing=6)

    def calcular(e):
        try:
            s = float(salario.value.replace(",", "."))
            d = int(dependentes.value) if dependentes.value.strip() != "" else 0
        except Exception:
            page.snack_bar = ft.SnackBar(ft.Text("Entrada inválida"))
            page.snack_bar.open = True
            page.update()
            return

        res = calculate_irpf(s, d, use_simplificado=simplificado.value)

        resultado.controls.clear()
        resultado.controls.append(ft.Text(f"Salário bruto: R$ {res['salario_bruto']:,.2f}"))
        resultado.controls.append(ft.Text(f"Número de dependentes: {res['num_dependentes']}"))
        resultado.controls.append(ft.Text(f"Desconto aplicado: R$ {res['desconto_aplicado']:,.2f}"))
        resultado.controls.append(ft.Text(f"Salário base: R$ {res['salario_base']:,.2f}"))
        aliquota_text = (f"{res['aliquota']*100:.1f}%" if res["aliquota"] > 0 else "isento")
        resultado.controls.append(ft.Text(f"Alíquota: {aliquota_text}"))
        resultado.controls.append(
            ft.Text(
                f"IR devido: R$ {res['ir_devido']:,.2f}" if res["ir_devido"] > 0 else "IR devido: isento"
            )
        )
        resultado.controls.append(ft.Text(f"Salário líquido: R$ {res['salario_liquido']:,.2f}"))
        page.update()

    btn = ft.ElevatedButton(text="Calcular", on_click=calcular)

    page.add(
        ft.Row([salario, dependentes, simplificado, btn], alignment=ft.MainAxisAlignment.START),
        ft.Divider(),
        resultado,
    )


def _run_app(host: str, port: int, view=ft.WEB_BROWSER):
    try:
        ft.app(target=main, view=view, host=host, port=port)
    except OSError as e:
        print(f"Erro ao abrir a GUI: {e}")
        print("Possíveis causas: porta já em uso, permissão insuficiente ou firewall bloqueando a porta.")
        print(f"Tente executar em outra porta, por exemplo: python gui.py --port {port+1}")
        sys.exit(1)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="GUI opcional usando Flet para a Calculadora de IRPF")
    p.add_argument("--host", default="0.0.0.0", help="host para vincular (padrão: 0.0.0.0)")
    p.add_argument("--port", type=int, default=8550, help="porta para a app (padrão: 8550)")
    p.add_argument("--no-browser", action="store_true", help="não abrir o navegador automaticamente")
    p.add_argument("--mode", choices=["web", "desktop"], default="web", help="modo de execução: 'web' (padrão) ou 'desktop' (janela nativa)")
    args = p.parse_args()

    # Escolhe o view apropriado
    if args.mode == "desktop":
        view = getattr(ft, "FLET_APP", ft.WEB_BROWSER)
    else:
        view = ft.WEB_BROWSER

    _run_app(args.host, args.port, view=view)
