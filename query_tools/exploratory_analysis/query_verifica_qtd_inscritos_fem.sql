select genero,ano,count(id_resultado)
from resultados
where genero = 'F' and ano between '2016' and  '2025'
Group by genero,ano
order by ano