📊 Análise do Mercado Global de Vagas em Dados

Este projeto tem como objetivo analisar o comportamento do mercado global de trabalho na área de dados, identificando tendências de crescimento, padrões salariais, distribuição por nível de experiência e adoção do modelo remoto.
A análise foi desenvolvida utilizando SQL para tratamento e exploração dos dados e Power BI para modelagem e visualização interativa.

🎯 Problema de Negócio
Quais são as principais tendências do mercado de dados nos últimos anos?
O mercado está crescendo?
Quais níveis de experiência são mais demandados?
Existe diferença salarial significativa entre níveis e países?
O trabalho remoto é predominante?
Onde estão as melhores oportunidades financeiras?

🛠️ Tecnologias Utilizadas
SQL (Data Cleaning e Análises Estruturadas)
Power BI (Dashboard Interativo)
DAX (Métricas e Indicadores)
Modelagem de Dados

🧹 Etapas do Projeto
Tratamento de valores nulos
Padronização de dados
Remoção de inconsistências e outliers
Criação de variáveis derivadas (modelo de trabalho)
Construção de métricas analíticas
Desenvolvimento de dashboard estratégico

📈 Principais Insights
Crescimento consistente do mercado ao longo dos anos analisados
Forte presença de modelos remoto e híbrido
Progressão salarial clara conforme senioridade
Variação salarial significativa entre países
Concentração de vagas em níveis intermediários

🚀 Impacto Analítico
O projeto demonstra domínio de:
Data Cleaning
Análise exploratória
Estruturação de queries SQL
Construção de KPIs estratégicos
Storytelling com dados

## Reprodução e segurança

- Instale as dependências com `python -m pip install -r requirements.txt`.
- Obtenha a base original de uma fonte autorizada e salve-a localmente em `dados/arquivo.csv`. A base original foi obtida no Kaggle, conforme confirmação do autor, e não está neste repositório. Uma possível fonte é [Jobs and Salaries in Data Science — Hummaam Qasim](https://www.kaggle.com/datasets/hummaamqaasim/jobs-in-data), cuja estrutura de colunas é compatível com o código. A identificação exata do dataset, sua versão e sua licença de redistribuição ainda precisam ser confirmadas; a indicação não constitui confirmação de procedência específica.
- Execute `python analise.py/coleta_e_limpeza.py` na raiz do projeto. Também é possível indicar a entrada e a saída com `--entrada` e `--saida`.
- Por padrão, a saída é gravada em `dados/local/arquivo_limpo.csv`, fora do versionamento. O script recusa sobrescrever arquivos existentes. A base tratada publicada em `dados/arquivo_limpo.csv` permanece preservada.
- As consultas SQL utilizam a tabela `vagas_dados.arquivo_limpo`, que deve ser preparada em um banco de testes. Para consultas, utilize permissões apenas de leitura.
- Não versione credenciais, dados privados ou arquivos de configuração locais. Revise alterações em arquivos já rastreados antes de publicar.

## Limitações metodológicas

Os resultados descrevem a amostra analisada, não necessariamente a totalidade do mercado de trabalho. As conclusões e os indicadores publicados precisam ser reavaliados em uma revisão metodológica, incluindo a classificação de senioridade, o tratamento de cargos sem tradução e a comparação salarial entre moedas. A base e os dashboards atuais não foram recalculados nesta atualização.
