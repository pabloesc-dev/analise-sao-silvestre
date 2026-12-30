# =============================================================
# Coleta do resultado Masculino da São Silvestre 2022 - Yescom
# -------------------------------------------------------------
# Por que este script existe:
#   A fonte antiga (openresults) tinha só 3.561 mulheres em 2022
#   e parava em 1h54 de prova: faltavam as 7.177 mais lentas.
#   A Yescom (organizadora) tem 10.712 atletas, sem a elite.
#   Coletamos todas daqui e depois SUBSTITUÍMOS as amadoras de
#   2022 na base, mantendo as 26 atletas de elite que já estão lá.
# =============================================================

import math         
import re          
import time as tm    
import pandas as pd
import requests
from bs4 import BeautifulSoup


URL = "https://www.yescom.com.br/codigo_comum/classificacao/codigo/p_classificacao03_v1.asp"

PARAMS_FIXOS = {
    "evento_yescom_id": 2219,
    "tipo": 3,
    "tipo_do_evento_id": 8137,
    "faixa": "",
    "sexo": "M",
    "campo": "",
    "pesquisa": "-0Z",
}

ATLETAS_POR_PAGINA = 10      
PAUSA_ENTRE_PAGINAS = 0.5       
MAX_TENTATIVAS = 5          
SALVAR_A_CADA = 100         

LIMITE_PAGINAS_TESTE = None

ARQUIVO_FINAL = "dados_brutos/yescom_2022_masculino.csv"
ARQUIVO_PARCIAL = "dados_brutos/yescom_2022_masculino_PARCIAL.csv"

COLUNAS = [
    "ano", "colocacao", "categoria", "numero_peito", "nome",
    "idade", "equipe", "tempo", "tempo_liquido", "genero",
]

def buscar_pagina(numero_pagina):

    
    params = {**PARAMS_FIXOS, "PaginaAtual": numero_pagina}

    for tentativa in range(1, MAX_TENTATIVAS + 1):
        try:
            resposta = requests.get(URL, params=params, timeout=30)

            if resposta.status_code == 200:
                # O site NÃO usa UTF-8.
                resposta.encoding = "ISO-8859-1"
                return resposta.text

            print(f"  Página {numero_pagina}: erro HTTP {resposta.status_code}"f"(tentativa {tentativa}/{MAX_TENTATIVAS})")

        except requests.exceptions.RequestException as erro:
            print(f"  Página {numero_pagina}: erro de conexão {erro} "
                  f"(tentativa {tentativa}/{MAX_TENTATIVAS})")
        tm.sleep(5 * tentativa)

    return None   


# -------------------------------------------------------------
# 3. DESCOBRIR QUANTAS PÁGINAS EXISTEM
# -------------------------------------------------------------

def descobrir_total(html):

    texto = BeautifulSoup(html, "html.parser").get_text(" ")


    achado = re.search(r"ENCONTRADOS:\s*(\d+)", texto)

    if achado is None:
        raise ValueError("Não achei o total 'ENCONTRADOS' na página 1. "
                         "O site mudou? Confira no navegador.")

    total_registros = int(achado.group(1))

    total_paginas = math.ceil(total_registros / ATLETAS_POR_PAGINA)

    return total_registros, total_paginas


# -------------------------------------------------------------
# 4. EXTRAIR AS ATLETAS DE UMA PÁGINA
# -------------------------------------------------------------


def extrair_atletas(html):

    soup = BeautifulSoup(html, "html.parser")

    atletas = []
    sem_classificacao = 0

    for linha in soup.find_all("tr"):

        colunas = linha.find_all("td")

        if len(colunas) != 8:
            continue   # não é linha da tabela de resultados

        # get_text(strip=True) tira espaços e o "&nbsp;" das pontas
        textos = [c.get_text(strip=True) for c in colunas]

        primeira = textos[0]

        if primeira.upper().startswith("CLASSIFICA"):
            continue   # é o cabeçalho da tabela

        if primeira.endswith("º"):
            colocacao = int(primeira.replace("º", ""))   # "11º" -> 11
        else:
            colocacao = None                              # sem classificação
            sem_classificacao += 1

        atletas.append({
            "ano": 2022,
            "colocacao": colocacao,
            "numero_peito": textos[1],
            "nome": textos[2],
            "idade": textos[3],
            "categoria": textos[4],
            "equipe": textos[5],
            "tempo": textos[6],
            "tempo_liquido": textos[7],
            "genero": "M",
        })

    return atletas, sem_classificacao


# -------------------------------------------------------------
# 5. EXECUÇÃO PRINCIPAL
# -------------------------------------------------------------

def salvar(dados, caminho):
    pd.DataFrame(dados, columns=COLUNAS).to_csv(
        caminho, index=False, encoding="utf-8-sig"
    )

html_pagina_1 = buscar_pagina(1)

if html_pagina_1 is None:
    raise SystemExit("Não consegui abrir nem a página 1. Site fora do ar?")

total_registros, total_paginas = descobrir_total(html_pagina_1)

print(f"O site informa {total_registros} registros em {total_paginas} páginas.")

if LIMITE_PAGINAS_TESTE is not None:
    total_paginas = min(total_paginas, LIMITE_PAGINAS_TESTE)
    print(f"MODO TESTE: coletando só {total_paginas} página(s).")

todos = []
paginas_com_falha = []
total_sem_classificacao = 0

for pagina in range(1, total_paginas + 1):

    # A página 1 já foi baixada acima
    html = html_pagina_1 if pagina == 1 else buscar_pagina(pagina)

    if html is None:
        print(f"  Página {pagina}: FALHOU de vez. Anotada para recoletar.")
        paginas_com_falha.append(pagina)
        continue

    atletas, sem_class = extrair_atletas(html)
    todos.extend(atletas)
    total_sem_classificacao += sem_class

    
    if len(atletas) != ATLETAS_POR_PAGINA and pagina != total_paginas:
        print(f"  ATENÇÃO: página {pagina} trouxe {len(atletas)} atletas (esperado 10).")

    print(f"Página {pagina}/{total_paginas} | acumulado: {len(todos)}")

    # 5.3 Salva o progresso de tempos em tempos.
    # Se a internet cair na página 800, você não perde tudo.
    if pagina % SALVAR_A_CADA == 0:
        salvar(todos, ARQUIVO_PARCIAL)
        print(f"  (progresso salvo em {ARQUIVO_PARCIAL})")

    tm.sleep(PAUSA_ENTRE_PAGINAS)


# -------------------------------------------------------------
# 6. SALVAR E CONFERIR
# -------------------------------------------------------------

salvar(todos, ARQUIVO_FINAL)

print("\n==============================")
print("RESUMO DA COLETA")
print("==============================")
print(f"Registros que o site informa: {total_registros}")
print(f"Registros coletados:          {len(todos)}")
print(f"  - com classificação:        {len(todos) - total_sem_classificacao}")
print(f"  - sem classificação:        {total_sem_classificacao}")
print(f"Páginas que falharam:         {paginas_com_falha if paginas_com_falha else 'nenhuma'}")
print(f"Arquivo salvo em:             {ARQUIVO_FINAL}")

if paginas_com_falha:
    print("\nATENÇÃO: a coleta está INCOMPLETA. Recolete as páginas acima "
          "antes de usar o arquivo.")
