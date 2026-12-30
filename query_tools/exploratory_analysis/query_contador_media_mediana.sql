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
    COUNT(*) FILTER (
        WHERE media_feminina > media_masculina
    ) AS media_feminina_maior,

    COUNT(*) FILTER (
        WHERE media_feminina < media_masculina
    ) AS media_feminina_menor,

    COUNT(*) FILTER (
        WHERE mediana_feminina > mediana_masculina
    ) AS mediana_feminina_maior,

    COUNT(*) FILTER (
        WHERE mediana_feminina < mediana_masculina
    ) AS mediana_feminina_menor

FROM comparacao_media_mediana;

