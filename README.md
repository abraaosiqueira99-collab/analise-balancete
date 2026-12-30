# Análise de balancete com Pandas

## Problema
Um balancete pode fechar (débitos = créditos) e ainda assim ter erros.

## Solução
O script lê o balancete em Excel, confere os totais, aponta contas com
saldo invertido e resume os saldos por grupo.

## Resultado
Nos dados fictícios, os totais fecham, mas o Caixa aparece com saldo
credor (estouro de caixa).

![Balanço resumido](grafico.png)

## Como usar (Windows)

    py -3.13 -m venv venv
    .\venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python gerar_balancete.py
    python analisar_balancete.py

## Indicadores

Execute `python indicadores.py` para calcular:

- Liquidez Corrente: 3,73
- Liquidez Seca: 1,91
- Liquidez Imediata: 0,70
- Endividamento Geral: 20,2%

Os dados são fictícios e incluem um erro proposital no Caixa, que afeta os indicadores.

## Leitura de PDF

A análise e os indicadores também aceitam um balancete em PDF com tabela:

1. `python gerar_pdf.py` cria um PDF fictício
2. `python analisar_balancete.py balancete.pdf`
3. `python indicadores.py balancete.pdf`

PDFs com outro layout ou valores com centavos exigem adaptação.
