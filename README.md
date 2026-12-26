# Análise da São Silvestre antes e depois da pandemia

Neste projeto eu uso os resultados da Corrida de São Silvestre (15 km) para tentar responder uma pergunta: o desempenho e o perfil dos corredores amadores mudaram depois da pandemia?

A base tem 264.821 resultados de 9 edições, entre 2016 e 2025. Comparo as edições de 2016 a 2019 com as de 2022 a 2025. A de 2021 é tratada como transição, e não há resultados de 2020.

O projeto está em andamento. Os dados já foram coletados, tratados e carregados no PostgreSQL, e agora estou na análise em SQL. Ainda não tenho conclusões. A próxima etapa são os gráficos no Power BI.

## O que quero investigar

- Se a média e a mediana dos tempos aumentaram depois da pandemia
- Se os participantes estão mais velhos
- Se a proporção entre homens e mulheres mudou
- Se o número de participantes caiu

As hipóteses completas estão em [documentacao.md](Documentação/documentacao.md).

## Os dados

Coletei os resultados no site [OpenResults](https://openresults.run). Cada linha é o resultado de um atleta em uma edição, com colocação, categoria, equipe, ritmo, tempo e gênero.

| Ano | Feminino | Masculino | Total |
|---|---:|---:|---:|
| 2016 | 7.329 | 16.466 | 23.795 |
| 2017 | 7.996 | 17.998 | 25.994 |
| 2018 | 8.585 | 17.775 | 26.360 |
| 2019 | 10.138 | 20.017 | 30.155 |
| 2021 | 4.669 | 11.129 | 15.798 |
| 2022 | 3.561 | 18.300 | 21.861 |
| 2023 | 12.162 | 20.384 | 32.546 |
| 2024 | 13.496 | 21.620 | 35.116 |
| 2025 | 24.766 | 28.430 | 53.196 |

O feminino de 2022 está incompleto. A fonte tem 3.561 atletas, mas cerca de 10.600 terminaram a prova. Estou preparando uma nova coleta pelo site da Yescom para corrigir isso, então por enquanto as comparações com 2022 precisam de cuidado.

A base também não tem a idade exata dos atletas, só a faixa etária que vem na categoria.

## Tecnologias

Python (Requests, BeautifulSoup, pandas e SQLAlchemy), PostgreSQL e SQL. O Power BI entra na próxima etapa.

## Pastas

- `dados_brutos`: resultados como foram coletados
- `dados_tratados`: base pronta para carregar no banco
- `Documentação`: problema, hipóteses e observações
- `query_tools`: criação da tabela e consultas SQL
- `src`: scripts de coleta, limpeza e carga no banco

## Como executar

Os dados já estão no repositório, então não precisa refazer a coleta. É necessário ter Python 3 e PostgreSQL.

Instale as bibliotecas:

```bash
pip install pandas sqlalchemy psycopg2-binary
```

Na raiz do projeto, junte as bases e faça a limpeza:

```bash
python src/processamento/juntar_bases.py
python src/processamento/limpeza.py
```

No PostgreSQL, execute [create_table.sql](query_tools/create_table.sql) e depois [adicionado_tabelas.sql](query_tools/adicionado_tabelas.sql).

Defina a variável de ambiente `DATABASE_URL` com a conexão do seu banco, neste formato:

```text
postgresql://usuario:senha@localhost:5432/nome_do_banco
```

Carregue os dados. Rode só uma vez, porque o script acrescenta linhas à tabela:

```bash
python src/banco/load.py
```

As consultas da análise estão em [exploratory_analysis](query_tools/exploratory_analysis).

## Autor

Pablo Escobar, estudante de Sistemas de Informação na UEMS.

[Portfólio](https://pabloesc-dev.github.io/Portifolio/) e [LinkedIn](https://www.linkedin.com/in/pablo-escobar-bb2418358/)
