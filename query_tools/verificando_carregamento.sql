SELECT
    COUNT(*) AS total_registros,
    COUNT(DISTINCT ano) AS total_anos,
    MIN(ano) AS primeiro_ano,
    MAX(ano) AS ultimo_ano
FROM resultados;