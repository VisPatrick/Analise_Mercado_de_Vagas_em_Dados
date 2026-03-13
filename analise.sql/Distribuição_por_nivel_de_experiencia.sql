SELECT nivel_experiencia,
       COUNT(*) AS total_vagas
FROM vagas_dados.arquivo_limpo
GROUP BY nivel_experiencia
ORDER BY total_vagas DESC;
