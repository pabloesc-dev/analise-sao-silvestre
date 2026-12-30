import requests
import pandas as pd
from bs4 import BeautifulSoup
import time as tm

URL = "https://openresults.run/ajax_resultados_evento.cfm"

Eventos={
    
    2024: (13958,"15k Elite"),
    2025: (28675,"15k ELITE")
}

def coletar_resultados(ano, id_evento, genero,modalidade):

    dados_finais = []

    offset = 0
    limit = 100

    while True:

        params = {
            "id_evento": id_evento,
            "modalidade": modalidade,
            "genero": genero,
            "categoria": "",
            "equipe": "",
            "termo": "",
            "show_modalidade": 0,
            "show_categoria": 0,
            "offset": offset,
            "limit": limit,
            "busca": ""
        }

        try:

            resposta = requests.get(
                URL,
                params=params,
                timeout=30
            )


            if resposta.status_code != 200:
                print(f"Erro HTTP: {resposta.status_code}")
                break


            dados = resposta.json()

        except requests.exceptions.RequestException as erro:

            print("Erro de conexão:", erro)
            print("Tentando novamente...")
            tm.sleep(10)
            continue

        soup = BeautifulSoup(
            dados["html"],
            "html.parser"
        )

        linhas = soup.find_all("tr")


        if len(linhas) == 0:
            break

        for linha in linhas:

            colunas = linha.find_all("td")


            if len(colunas) >= 7:


                atleta = {

                    "ano": ano,

                    "colocacao": int(
                        colunas[0].get_text(strip=True)
                    ),

                    "categoria": colunas[1].get_text(strip=True),

                    "numero_peito": int(
                        colunas[2].get_text(strip=True)
                    ),

                    "nome": colunas[3].get_text(strip=True).removesuffix("Salvar"),

                    "equipe": colunas[4].get_text(strip=True),

                    "pace": colunas[5].get_text(strip=True),

                    "tempo": colunas[6].get_text(strip=True),

                    "genero": genero,

                    "tipo_atleta":"elite"

                }

                dados_finais.append(atleta)

                # MOSTRAR ATLETA NO TERMINAL
                print(
                    f"{atleta['ano']} | "
                    f"{atleta['genero']} | "
                    f"{atleta['colocacao']}º | "
                    f"{atleta['nome']} | "
                    f"Tempo: {atleta['tempo']}"
                )

        offset += limit

        tm.sleep(0.5)

    df = pd.DataFrame(dados_finais)

    print("\nResumo")
    print(
        f"Ano: {ano} | "
        f"Gênero: {genero} | "
        f"Atletas coletados: {len(df)}"
    )
    return df

# EXECUÇÃO PRINCIPAL

todos_os_dados = []


for ano, (id_evento,modalidade) in Eventos.items():

    print("\n==============================")
    print(f"COLETANDO {ano} MASCULINO")
    print("==============================")


    df_m = coletar_resultados(
        ano,
        id_evento,
        "M",
        modalidade

    )

    todos_os_dados.append(df_m)

    print("\n==============================")
    print(f"COLETANDO {ano} FEMININO")
    print("==============================")

    df_f = coletar_resultados(
        ano,
        id_evento,
        "F",
        modalidade
    )

    todos_os_dados.append(df_f)

# juntar tudo

df_final = pd.concat(
    todos_os_dados,
    ignore_index=True
)

print("\n==============================")
print("RESULTADO FINAL")
print("==============================")

print(df_final.head())

print("\nAtletas por gênero:")
print(df_final["genero"].value_counts())


print("\nAtletas por ano:")
print(
    df_final["ano"]
    .value_counts()
    .sort_index()
)

print("\nTotal de registros:")
print(df_final.shape)

# salvar

df_final.to_csv(
    "dados_brutos/elite_2024_2025.csv",
    index=False,
    encoding="utf-8-sig"
)
print("\nArquivo salvo com sucesso!")