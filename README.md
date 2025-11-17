# Calculadora de IRPF Mensal

Pequeno projeto em Python para calcular o IRPF mensal com base na tabela mensal e nas regras de desconto por dependente e desconto simplificado.

Como usar:

- Executar via CLI:

  python cli.py <salario> [dependentes] [--no-simplificado]

  Exemplo:
  python cli.py 4000 2

- Rodar testes:

  python -m unittest discover -v

Recomendações de ambiente
-------------------------

- Crie e ative um virtualenv (recomendado):

  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install -r requirements.txt
  ```

Regras implementadas:

- Desconto por dependente: R$ 189,59 por dependente.
- Desconto simplificado (flat): R$ 528,00. Se o total de desconto por dependentes for maior que 528, usará o desconto por dependentes; caso contrário usa 528.
- Tabela mensal de IR usada conforme exemplos do enunciado.

Opções do CLI
-------------

- `--json`: imprime o resultado em JSON (útil para automação). Valores monetários são arredondados a 2 casas.
- `--locale pt|en`: formata a saída em `pt` (pt-BR, padrão) ou `en` (en-US). Ex.: `--locale en` usa `$`.

Exemplos de uso e saída
# Calculadora de IRPF Mensal

Pequeno projeto em Python para calcular o IRPF mensal com base na tabela mensal e nas regras de desconto por dependente e desconto simplificado.

Como usar:

- Executar via CLI:

  ```powershell
  python cli.py <salario> [dependentes] [--no-simplificado] [--json] [--locale pt|en]
  ```

  Exemplo:
  ```powershell
  python cli.py 4000 2
  ```

- Rodar testes:

  ```powershell
  python -m unittest discover -v
  ```

Recomendações de ambiente
-------------------------

- Crie e ative um virtualenv (recomendado):

  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  python -m pip install -r requirements.txt
  ```

Regras implementadas
--------------------

- Desconto por dependente: R$ 189,59 por dependente.
- Desconto simplificado (flat): R$ 528,00. O código aplica o desconto mais vantajoso conforme a configuração (`--no-simplificado` força usar apenas desconto por dependente).

Opções do CLI
-------------

- `--json`: imprime o resultado em JSON (útil para automação). Valores monetários são arredondados a 2 casas.
- `--locale pt|en`: formata a saída em `pt` (pt-BR, padrão) ou `en` (en-US).
- `--no-simplificado`: não usar o desconto simplificado; aplica apenas o desconto por dependentes.

Exemplo de saída
----------------

```text
Resultados:
Salário bruto: R$ 4.000,00
Número de dependentes: 2
Desconto aplicado: R$ 528,00
Salário base: R$ 3.472,00
Alíquota: 15.0%
IR devido: R$ 150,40
Salário líquido: R$ 3.849,60
Alíquota efetiva: 3.76%
```

Este repositório não depende de bibliotecas externas; `requirements.txt` está vazio por padrão.

Se quiser que eu remova também arquivos temporários (ex.: `gui.py`, `make_qr.py`, `qr.png`) e caches (`__pycache__`), confirme e eu procedo com as exclusões e rodarei os testes novamente.
