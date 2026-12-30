import pandas as pd
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table

df = pd.read_excel("balancete.xlsx", dtype={"Codigo": str})
dados = [df.columns.tolist()] + df.astype(str).values.tolist()
tabela = Table(dados, repeatRows=1)
tabela.setStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.black)])
SimpleDocTemplate("balancete.pdf").build([tabela])
print("balancete.pdf criado")
