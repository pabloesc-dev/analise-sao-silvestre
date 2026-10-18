
--•	H1a: A média e a mediana dos tempos aumentaram no período pós-pandemia.
-- ordernando pr ano,categoria e genero
select 
	ano,categoria,genero,
	count(id_resultado) as qtd_pessoas,
	percentile_cont(0.5)
		within  GROUP(order by  tempo_segundos) as mediana,
	round(avg(tempo_segundos),2) as media_tempo_segundos,
	count(tempo) as total_tempo_resultados
From Resultados
	where ano between 2016 and  2025
group by ano,categoria,genero
order by ano,categoria,genero;