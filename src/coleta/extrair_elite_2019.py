import os
import re

import pandas as pd
import pdfplumber
from rapidocr import RapidOCR

ARQUIVOS = [
    "dados_brutos/95th_SaoSilvestreIntl_RoadRace_MAN-RESULTS-2019-Elite-Masculina.pdf",
    "dados_brutos/Elite_feminina_2019.pdf",
]
ARQUIVO_FINAL = "dados_brutos/elite_2019.csv"
IMAGEM = "pagina.png"

# Peito, nome, gênero, (idade), categoria e o último tempo da linha
PADRAO = r"(\d+) ([A-Z ]+) ([MF]) \d+ ([MF]\d{4}) .*(\d\d:\d\d:\d\d)"

# Atletas esperados, contados nos PDFs
ESPERADO = {"M": 72, "F": 35}

leitor = RapidOCR()
atletas = []

for arquivo in ARQUIVOS:
    with pdfplumber.open(arquivo) as pdf:
        for pagina in pdf.pages:

            pagina.to_image(resolution=300).save(IMAGEM)
            resultado = leitor(IMAGEM)

            itens = []
            for caixa, texto in zip(resultado.boxes, resultado.txts):
                x = caixa[0][0]
                y = caixa[0][1]
                itens.append((y, x, texto))
            itens.sort()

            # 2. Textos na mesma altura pertencem à mesma linha
            linhas = []
            for item in itens:
                if linhas and item[0] - linhas[-1][0][0] < 20:
                    linhas[-1].append(item)
                else:
                    linhas.append([item])

            # 3. Só as linhas com o formato de um atleta são guardadas
            for linha in linhas:
                linha.sort(key=lambda item: item[1])
                texto_linha = " ".join([item[2] for item in linha])
                achou = re.search(PADRAO, texto_linha)
                if achou:
                    atletas.append(achou.groups())

os.remove(IMAGEM)

df = pd.DataFrame(
    atletas,
    columns=["numero_peito", "nome", "genero", "categoria", "tempo"],
)


df["colocacao"] = df.groupby("genero").cumcount() + 1

# O OCR errou alguns paces, então calculamos: tempo / 15 km
segundos = (pd.to_timedelta(df["tempo"]).dt.total_seconds() / 15).round().astype(int)
df["pace"] = [f"{s // 60:02d}:{s % 60:02d}" for s in segundos]

df["ano"] = 2019
df["equipe"] = ""
df["tipo_atleta"] = "elite"

df = df[[
    "ano", "colocacao", "categoria", "numero_peito", "nome",
    "equipe", "pace", "tempo", "genero", "tipo_atleta",
]]

quantidade = df["genero"].value_counts().to_dict()
print("Atletas por gênero:", quantidade)

if quantidade != ESPERADO:
    raise ValueError(f"Esperado {ESPERADO}, mas foram lidos {quantidade}")

df.to_csv(ARQUIVO_FINAL, index=False, encoding="utf-8-sig")
print(f"Arquivo salvo: {ARQUIVO_FINAL} {df.shape}")
