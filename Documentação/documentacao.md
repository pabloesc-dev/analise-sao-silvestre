**Projeto de Análise de Dados – Corrida São Silvestre**

A Corrida Internacional de São Silvestre sofreu interrupção presencial nos anos de 2020 e 2021 devido à pandemia. Esse evento configura uma ruptura provocada por fator externo, potencialmente capaz de alterar o padrão de performance e o perfil demográfico dos atletas amadores.

**Problema central**

Houve mudança estrutural na performance dos atletas amadores após a retomada da prova?

**Objetivo principal**

Investigar se ocorreu alteração significativa na performance e na composição demográfica dos atletas amadores no período pós-pandemia, comparando os anos de 2016–2019 com 2022–2025.

A análise será conduzida em quatro dimensões: performance geral, faixa etária, composição por sexo e dinâmica de participação. Para cada dimensão, serão investigadas possíveis alterações estruturais entre o período pré e pós-pandemia.

**Parte 1 - Definição do Problema Analítico e Formulação de Hipóteses**

**Dimensão 1 – Performance geral**

* Comparação da média e a mediana dos tempos (todos ao anos)
* Análise de distribuição dos resultados (dispersão e assimetria)
* Avaliação do desempenho do topo da distribuição

**Hipóteses:**

* H1a: A média e a mediana dos tempos aumentaram no período pós-pandemia.
* H1b: A dispersão dos tempos aumentou após a pandemia, indicando maior heterogeneidade competitiva.
* H1c: O desempenho do topo da distribuição (ex.: percentil 90) manteve estabilidade relativa.

**Dimensão 2 – Faixa etária**

* Mudança na idade média dos participantes
* Houve envelhecimento dos atletas que participaram?
* Qual o impacto for diferente por faixa etária?

**Hipóteses:**

* H2a: A idade média dos participantes aumentou no período pós-pandemia.
* H2b: A proporção de atletas em faixas etárias superiores aumentou após a pandemia.
* H2c: A variação de performance foi mais acentuada em faixas etárias mais elevadas.

**Dimensão 3 - Sexo**

* Alteração na proporção de participantes por sexo
* Mudança no diferencial técnico de desempenho dos atletas masculino de femininos

**Hipóteses:**

* H3a: A proporção de participação por sexo sofreu alteração após a pandemia.
* H3b: O diferencial médio de desempenho entre masculino e feminino apresentou mudança significativa.

**Dimensão 4 – Participação**

* Variação no volume total inscritos
* Alteração no nível de competitividade
* Possível mudança no perfil do atleta amador pós-pandemia

**Hipóteses:**

* H4a: O volume total de inscritos apresentou redução no período pós-pandemia.
* H4b: O nível de competitividade, medido pela dispersão e concentração dos tempos, sofreu alteração estrutural.
* H4c: O perfil médio do atleta amador no período pós-pandemia é estatisticamente diferente do período pré-pandemia.

Observações desta etapa:

A análise compara os resultados das edições de 2016 a 2019, anteriores à pandemia, com as edições de 2022 a 2025, após a retomada da prova presencial. Como a base contém apenas o ano de cada edição, não é possível realizar uma segmentação temporal mais precisa dentro de cada ano.

A mediana foi calculada pensando em 50% do tempo dos corredores, ou seja a metade de tudo, a mediana.

50% = 0.5 no sql

Como foi visto que a uma dispersão referente a média e mediana, categorizei por sexo para ver se influenciou.

Sendo assim, ficou uma consulta para ano, média e mediana, e outra para categorizar a o gênero e categoria para ver se influenciou.