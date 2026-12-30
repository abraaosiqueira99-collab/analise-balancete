import sys
from leitor import ler_balancete
import pandas as pd

df = ler_balancete(sys.argv[1] if len(sys.argv) > 1 else "balancete.xlsx")
df["Saldo"] = df["Debito"] - df["Credito"]

ac = df[df["Codigo"].str.startswith("1.1")]["Saldo"].sum()
pc = -df[df["Codigo"].str.startswith("2.1")]["Saldo"].sum()
estoques = df[df["Conta"] == "Estoques"]["Saldo"].sum()
disponivel = df[df["Conta"].isin(["Caixa", "Bancos"])]["Saldo"].sum()

print(f"Liquidez Corrente: {ac / pc:.2f}")
print(f"Liquidez Seca: {(ac - estoques) / pc:.2f}")
print(f"Liquidez Imediata: {disponivel / pc:.2f}")

ativo = df[df["Codigo"].str.startswith("1")]["Saldo"].sum()
passivo = -df[df["Codigo"].str.startswith("2")]["Saldo"].sum()
print(f"Endividamento Geral: {passivo / ativo:.1%}")
