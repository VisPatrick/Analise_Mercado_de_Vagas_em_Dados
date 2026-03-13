SELECT COUNT(*) AS registros_com_null
FROM vagas_dados.arquivo_limpo
WHERE ano_trabalho IS NULL
   OR vaga IS NULL
   OR categoria_vaga IS NULL
   OR moeda_salario IS NULL
   OR salario IS NULL
   OR usd IS NULL
   OR residencia IS NULL
   OR nivel_experiencia IS NULL
   OR tipo_emprego IS NULL
   OR remoto IS NULL
   OR local_empresa IS NULL
   OR tamanho_empresa IS NULL;
