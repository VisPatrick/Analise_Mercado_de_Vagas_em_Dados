SELECT 
    CASE 
        WHEN remoto = 100 THEN 'Remoto'
        WHEN remoto = 50 THEN 'Híbrido'
        ELSE 'Presencial'
    END AS modelo_trabalho,
    COUNT(*) AS total_vagas
FROM vagas_dados.arquivo_limpo
GROUP BY modelo_trabalho
ORDER BY total_vagas DESC;
