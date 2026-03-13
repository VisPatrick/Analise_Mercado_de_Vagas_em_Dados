SELECT categoria_vaga,
       COUNT(*) AS total_vagas
FROM vagas_dados.arquivo_limpo
GROUP BY categoria_vaga
ORDER BY total_vagas DESC;
