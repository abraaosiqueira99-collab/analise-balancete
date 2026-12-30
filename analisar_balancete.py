import sys
from leitor import ler_balancete
import pandas as pd

balancete = ler_balancete(sys.argv[1] if len(sys.argv) > 1 else "balancete.xlsx")

# 1. Débitos e créditos fecham?
total_debito = balancete['Debito'].sum()
total_credito = balancete['Credito'].sum()

print(f"Total de débitos:  {total_debito:,.2f}")
print(f"Total de créditos: {total_credito:,.2f}")
print("Fechou!" if total_debito == total_credito else "Não fechou!")

# 2. Alguma conta está com o saldo invertido?
devedora_com_credito = (balancete['Natureza'] == 'D') & (balancete['Credito'] > 0)
credora_com_debito = (balancete['Natureza'] == 'C') & (balancete['Debito'] > 0)
invertidas = balancete[devedora_com_credito | credora_com_debito]

print(f"\nContas com saldo invertido: {len(invertidas)}")
if len(invertidas) > 0:
    print(invertidas[['Codigo', 'Conta', 'Debito', 'Credito']].to_string(index=False))

# 3. Resumo por grupo
import matplotlib.pyplot as plt

balancete['Saldo'] = balancete['Debito'] - balancete['Credito']
grupos = balancete.groupby('Grupo')['Saldo'].sum()

ativo = grupos['Ativo']
passivo = -grupos['Passivo']
pl = -grupos['PL']
resultado = -grupos['Receita'] - grupos['Despesa']

print(f"\nAtivo:     {ativo:,.2f}")
print(f"Passivo:   {passivo:,.2f}")
print(f"PL:        {pl:,.2f}")
print(f"Resultado: {resultado:,.2f}")
print("Ativo = Passivo + PL + Resultado?", ativo == passivo + pl + resultado)

# 4. Gráfico
resumo = pd.DataFrame(
    {'Ativo': [ativo, 0], 'Passivo': [0, passivo],
     'PL': [0, pl], 'Resultado': [0, resultado]},
    index=['Ativo', 'Passivo + PL + Resultado'])
resumo.plot(kind='bar', stacked=True, rot=0, figsize=(8, 6),
            title='Balanço resumido')
plt.tight_layout()
plt.savefig('grafico.png')
plt.show()