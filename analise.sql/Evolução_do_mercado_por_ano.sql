SELECT ano_trabalho,
       COUNT(*) AS total_vagas
FROM vagas_dados.arquivo_limpo
GROUP BY ano_trabalho
ORDER BY ano_trabalho;
