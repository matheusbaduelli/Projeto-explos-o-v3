import pandas as pd

import os

leitura1 = pd.read_excel("Estrutura_Produtos_30_06_2025.xls")
leitura2 = pd.read_excel("Estrutura_Produtos_30_06_20251.xlsx")


leitura_pedido = pd.read_excel("Lista de pedidos.xlsx")


lista_concatenada = pd.concat([leitura1,leitura2])


pedido_estrutura = pd.merge(leitura_pedido[["Pedido","Codigo Prod","Qtd"]],lista_concatenada[["Código do Produto","Grupo N1","Código N1","Descrição N1","Qtde","Grupo N2","Código N2"]],left_on="Codigo Prod",right_on="Código do Produto",how="left",left_index=False)

fomatar_numeros = ["Qtd","Qtde"]

for col in fomatar_numeros:
    pedido_estrutura[col] = pedido_estrutura[col].astype(str).str.replace(",", ".").astype(float)


pedido_estrutura["Qtd_pedido"] = pedido_estrutura["Qtd"] * pedido_estrutura["Qtde"]


explosao = pd.DataFrame(pedido_estrutura)

grupos = [float(75),float(77),float(76),float(80)]

explosao = explosao[explosao["Grupo N1"].isin(grupos)]

explosao["grupo_concatenado"] = (
explosao["Grupo N1"].apply(lambda x: str(int(x)) if pd.notna(x) else "") +
explosao["Código N1"].apply(lambda x: str(int(x)) if pd.notna(x) else "")
)
explosao["grupo_concatenado_2"] = (
explosao["Grupo N2"].apply(lambda x: str(int(x)) if pd.notna(x) else "") +
explosao["Código N2"].apply(lambda x: str(int(x)) if pd.notna(x) else "")
)

explosao = explosao.drop(columns=["Código do Produto","Qtd","Qtde"])

explosao = explosao.drop_duplicates(subset=["Pedido","Codigo Prod","Grupo N1","Código N1"])

explosao = explosao.drop(columns=["Código N1","Grupo N1"])

explosao = explosao[["Pedido","Codigo Prod","grupo_concatenado","Qtd_pedido","Descrição N1","grupo_concatenado_2"]]



explosao.to_excel("dados.xlsx",index=False)

os.startfile("dados.xlsx")


