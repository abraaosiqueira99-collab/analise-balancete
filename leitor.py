import pandas as pd
import pdfplumber


def ler_balancete(caminho):
    if not caminho.lower().endswith(".pdf"):
        return pd.read_excel(caminho, dtype={"Codigo": str})
    linhas = []
    with pdfplumber.open(caminho) as pdf:
        for pagina in pdf.pages:
            for tabela in pagina.extract_tables():
                linhas.extend(tabela)
    cabecalho = linhas[0]
    dados = [linha for linha in linhas[1:] if linha != cabecalho]
    df = pd.DataFrame(dados, columns=cabecalho)
    df[["Debito", "Credito"]] = df[["Debito", "Credito"]].astype(int)
    return df
