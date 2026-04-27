import os
import re
import csv


def limpar_arquivo_para_csv(entrada_txt, saida_txt=None, saida_csv=None):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    entrada_txt = os.path.join(base_dir, entrada_txt)
    saida_txt = saida_txt or os.path.join(base_dir, "saida.txt")
    saida_csv = saida_csv or os.path.join(base_dir, "saida.csv")

    with open(entrada_txt, "r", encoding="utf-8") as f:
        linhas = [l.strip() for l in f if l.strip()]

    itens_brutos = []   

    for i, linha in enumerate(linhas):
        if linha.isdigit():
            codigo_numerico = int(linha)

            produto_linha = linhas[i - 1]

            produto = re.split(r'\s+\d+\.?\d*%', produto_linha)[0].strip()

            itens_brutos.append((codigo_numerico, produto))

    # Ordena pelo código numérico
    itens_brutos.sort(key=lambda x: x[0])

    produtos_processados = [
        (produto, f"item_{codigo}")
        for codigo, produto in itens_brutos
    ]

    # TXT
    with open(saida_txt, "w", encoding="utf-8") as f:
        for produto, codigo in produtos_processados:
            f.write(f"{produto} {codigo}\n")

    # CSV
    with open(saida_csv, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["Produto", "Codigo"])
        writer.writerows(produtos_processados)

    print(f"TXT salvo em: {saida_txt}")
    print(f"CSV salvo em: {saida_csv}")
    print(f"Total de itens:", len(produtos_processados))
