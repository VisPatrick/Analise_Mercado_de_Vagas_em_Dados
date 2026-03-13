import pandas as pd

# Obtendo os dados
ENDERECO_DADOS = r"C:\Users\Patrick Nascimento\Desktop\Portfólio de Analista de Dados\Projeto_02_Vagas_Dados\dados\arquivo.csv"
df = pd.read_csv(ENDERECO_DADOS)

df.columns

# Renomeando colunas para facilitar o acesso
traducoes = {
    'work_year': 'ano_trabalho',
    'job_title': 'vaga',
    'job_category': 'categoria_vaga',
    'salary_currency': 'moeda_salario',
    'salary': 'salario',
    'salary_in_usd': 'usd',
    'employee_residence': 'residencia',
    'experience_level': 'nivel_experiencia',
    'employment_type': 'tipo_emprego',
    'work_setting': 'remoto',
    'company_location': 'local_empresa',
    'company_size': 'tamanho_empresa'
}
df.rename(columns=traducoes, inplace=True)

# subistituindo os codigos por palavras em portugues
nivel_experiencia = {
    'Senior': 'Senior',
    'Mid-level': 'Pleno',
    'Entry-level': 'Estagio',
    'EX': 'Executivo'
}
df['nivel_experiencia'] = df['nivel_experiencia'].map(nivel_experiencia)

tipo_emprego = {
    'Full-time': 'Tempo Integral',
    'Contract': 'Contrato',
    'Part-time': 'Meio Periodo',
    'Freelance': 'Freelance'
}
df['tipo_emprego'] = df['tipo_emprego'].map(tipo_emprego)
remoto = {
    'In-person': 'Presencial',
    'Remote': 'Remoto',
    'Hybrid': 'Híbrido'
}
df['remoto'] = df['remoto'].map(remoto)

tamanho_empresa = {
    'M': 'Media',
    'L': 'Grande',
    'S': 'Pequena'
}
df['tamanho_empresa'] = df['tamanho_empresa'].map(tamanho_empresa)

vagas_traducao = {
    'Data Scientist': 'Cientista de Dados', 
    'Data Analyst': 'Analista de Dados',
    'Data Engineer': 'Engenheiro de Dados',
    'Data Architect': 'Arquiteto de Dados',
    'Data Analyst': 'Analista de Dados',
    'Data Engineer': 'Engenheiro de Dados',
    'Data Architect': 'Arquiteto de Dados',
    'Data Scientist': 'Cientista de Dados',
    'Data Analyst': 'Analista de Dados',
    'Data Engineer': 'Engenheiro de Dados',
    'Data Architect': 'Arquiteto de Dados',
    'Data Scientist': 'Cientista de Dados',
    'Data Analyst': 'Analista de Dados',
    'Data Engineer': 'Engenheiro de Dados',
    'Data Architect': 'Arquiteto de Dados',
    'Data Scientist': 'Cientista de Dados',
    'Data Analyst': 'Analista de Dados',
    'Data Engineer': 'Engenheiro de Dados',
    'Data Architect': 'Arquiteto de Dados',
    'Data Scientist': 'Cientista de Dados',
    'Data Analyst': 'Analista de Dados',
    'Data Engineer': 'Engenheiro de Dados',
    'Data Architect': 'Arquiteto de Dados',
    'Data Scientist': 'Cientista de Dados',
    'Data Analyst': 'Analista de Dados',
    'Data Engineer': 'Engenheiro de Dados',
    'Data Architect': 'Arquiteto de Dados',
    'Data Scientist': 'Cientista de Dados',
    'Data Analyst': 'Analista de Dados',
    'Data Engineer': 'Engenheiro de Dados',
    'Data Architect': 'Arquiteto de Dados',
}
df['vaga'] = df['vaga'].map(vagas_traducao)
df.head()

# removendo valores nulos
df_limpo = df.dropna()

# Analise exploratória

# Quais cargos aparecem com mais frequência?
print('\nVagas por cargo:')
print(df_limpo['vaga'].value_counts())

# Quais tecnologias são mais pedidas?
print('\nVagas por categoria:')
print(df_limpo['categoria_vaga'].value_counts())

# Qual o nível mais comum? (estágio, júnior, pleno)
print('\nNíveis de experiência:')
print(df_limpo['nivel_experiencia'].value_counts())

# Quantas vagas são remotas?
print('\nVagas por remoto:')
print(df_limpo['remoto'].value_counts())

# Qual o tipo de emprego mais comum? (tempo integral, contrato, meio período)
print('\nVagas por tipo de emprego:')
print(df_limpo['tipo_emprego'].value_counts())

# removendo valores nulos
df_limpo = df.dropna()

# mostrar duplicatas e remove
print('\nNúmero de linhas duplicadas:', df_limpo.duplicated().sum())
df_limpo = df_limpo.drop_duplicates()

# removendo outliers do salário
q1 = df_limpo['salario'].quantile(0.25)
q3 = df_limpo['salario'].quantile(0.75)
iqr = q3 - q1
limite_inferior = q1 - 1.5 * iqr
limite_superior = q3 + 1.5 * iqr
df_limpo = df_limpo[(df_limpo['salario'] >= limite_inferior) & (df_limpo['salario'] <= limite_superior)]


# Salvar o arquivo limpo
ENDERECO_SALVAR = r"C:\Users\Patrick Nascimento\Desktop\Portfólio de Analista de Dados\Projeto_02_Vagas_Dados\dados\arquivo_limpo.csv"
df_limpo.to_csv(ENDERECO_SALVAR, index=False)
print('Arquivo salvo com sucesso!')