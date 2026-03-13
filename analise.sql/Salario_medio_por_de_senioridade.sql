SELECT nivel_experiencia,
       ROUND(AVG(usd), 2) AS salario_medio_usd
FROM vagas_dados.arquivo_limpo
GROUP BY nivel_experiencia
ORDER BY salario_medio_usd DESC;
