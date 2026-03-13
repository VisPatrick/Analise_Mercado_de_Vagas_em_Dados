SELECT tipo_emprego,
       ROUND(AVG(usd), 2) AS salario_medio_usd
FROM vagas_dados.arquivo_limpo
GROUP BY tipo_emprego
ORDER BY salario_medio_usd DESC;
