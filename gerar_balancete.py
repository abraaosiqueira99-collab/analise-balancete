import pandas as pd

# (código, conta, grupo, natureza esperada, saldo devedor, saldo credor)
contas = [
    ('1.1.01', 'Caixa',                  'Ativo',   'D',      0,   2000),
    ('1.1.02', 'Bancos',                 'Ativo',   'D',  48000,      0),
    ('1.1.03', 'Clientes',               'Ativo',   'D',  80000,      0),
    ('1.1.04', 'Estoques',               'Ativo',   'D', 120000,      0),
    ('1.2.01', 'Imobilizado',            'Ativo',   'D',  90000,      0),
    ('1.2.02', 'Depreciação Acumulada',  'Ativo',   'C',      0,  10000),
    ('2.1.01', 'Fornecedores',           'Passivo', 'C',      0,  45000),
    ('2.1.02', 'Salários a Pagar',       'Passivo', 'C',      0,  12000),
    ('2.1.03', 'Impostos a Recolher',    'Passivo', 'C',      0,   9000),
    ('3.1.01', 'Capital Social',         'PL',      'C',      0, 200000),
    ('4.1.01', 'Receita de Vendas',      'Receita', 'C',      0, 150000),
    ('5.1.01', 'CMV',                    'Despesa', 'D',  60000,      0),
    ('5.2.01', 'Despesas com Salários',  'Despesa', 'D',  22000,      0),
    ('5.2.02', 'Despesas Administrativas', 'Despesa', 'D', 8000,      0),
]

colunas = ['Codigo', 'Conta', 'Grupo', 'Natureza', 'Debito', 'Credito']
balancete = pd.DataFrame(contas, columns=colunas)
balancete.to_excel('balancete.xlsx', index=False)

print(f"Arquivo criado com {len(balancete)} contas.")
