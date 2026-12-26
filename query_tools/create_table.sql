CREATE TABLE IF NOT EXISTS public.resultados (
    id_resultado SERIAL PRIMARY KEY,
    ano INTEGER,
    colocacao INTEGER,
    categoria VARCHAR(20),
    numero_peito INTEGER,
    nome VARCHAR(70),
    equipe VARCHAR(50),
    pace VARCHAR(10),
    tempo VARCHAR(10),
    genero CHAR(1)
);

--checando criacao
select count(*) from  public.resultados;
SELECT *
FROM public.resultados
LIMIT 10;