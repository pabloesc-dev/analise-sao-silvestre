-- Comparação das médias e medianas dos tempos por gênero,
-- ano e faixa etária

WITH comparacao_media_mediana AS (
    SELECT
        ano,
		--separar genero de categoria
        SUBSTRING(categoria FROM 2) AS faixa_etaria,

        COUNT(id_resultado) AS qtd_pessoas,
        COUNT(tempo) AS total_tempo_resultados,

        PERCENTILE_CONT(0.5)
            WITHIN GROUP (ORDER BY tempo_segundos)
            FILTER (WHERE genero = 'F') AS mediana_feminina,

        PERCENTILE_CONT(0.5)
            WITHIN GROUP (ORDER BY tempo_segundos)
            FILTER (WHERE genero = 'M') AS mediana_masculina,

        ROUND(
            AVG(tempo_segundos)
                FILTER (WHERE genero = 'F'),2) AS media_feminina,
        ROUND(
            AVG(tempo_segundos)
                FILTER (WHERE genero = 'M'),2) AS media_masculina

    FROM public.resultados
    WHERE ano BETWEEN 2016 AND 2025
    GROUP BY
        ano,
        SUBSTRING(categoria FROM 2)
)

SELECT
    ano,
    faixa_etaria,
    qtd_pessoas,
    total_tempo_resultados,
    media_feminina,
    media_masculina,
    mediana_feminina,
    mediana_masculina,

    CASE
        WHEN media_feminina IS NULL
          OR media_masculina IS NULL
            THEN 'Dados insuficientes'
        WHEN media_feminina > media_masculina
            THEN 'Media feminina maior'
        WHEN media_feminina < media_masculina
            THEN 'Media masculina maior'
        ELSE 'Medias iguais'
    END AS resultado_media,

    CASE
        WHEN mediana_feminina IS NULL
          OR mediana_masculina IS NULL
            THEN 'Dados insuficientes'
        WHEN mediana_feminina > mediana_masculina
            THEN 'Mediana feminina maior'
        WHEN mediana_feminina < mediana_masculina
            THEN 'Mediana masculina maior'
        ELSE 'Medianas iguais'
    END AS resultado_mediana

FROM comparacao_media_mediana
ORDER BY ano, faixa_etaria;