SELECT residencia,
       ROUND(AVG(usd), 2) AS salario_medio_usd
FROM vagas_dados.arquivo_limpo
GROUP BY residencia
ORDER BY salario_medio_usd DESC
LIMIT 10;
