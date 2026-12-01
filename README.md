# Mineração de Regras de Associação em Dados de Dengue

## Informações acadêmicas

- Universidade Federal de Ouro Preto (UFOP)
- Curso: Sistemas de Informação
- Disciplina: CSI605 - Sistemas de Apoio à Decisão
- Projeto Prático II
- Grupo: 11
- Integrantes: Camille Silva Oliveira e Yuri Lima Ribeiro

## 1. Introdução

Este projeto apresenta uma análise de dados epidemiológicos de dengue utilizando técnicas de mineração de regras de associação.

Foram utilizados os algoritmos Apriori e FP-Growth para identificar padrões entre sintomas, comorbidades e características epidemiológicas dos casos de dengue em Minas Gerais, referentes ao ano de 2025.

## 2. Objetivos

- Identificar associações entre sintomas e comorbidades.
- Caracterizar o perfil epidemiológico dos registros.
- Aplicar os algoritmos Apriori e FP-Growth.
- Avaliar as regras por suporte, confiança e lift.
- Comparar o desempenho computacional dos algoritmos.
- Produzir informações que possam subsidiar a tomada de decisão na área da saúde.

## 3. Base de dados

Os dados foram obtidos por meio do DATASUS, provenientes do Sistema de Informação de Agravos de Notificação (SINAN).

Fonte: https://datasus.saude.gov.br/transferencia-de-arquivos/

- Arquivo original: DENGBR25.parquet
- Ano: 2025
- Recorte geográfico: residentes de Minas Gerais
- Registros originais: 1.643.215
- Atributos originais: 121
- Registros após filtragem geográfica e temporal: 161.139
- Registros após seleção da classificação final: 121.214
- Atributos após transformação: 25
- Transações utilizadas na mineração: 120.952
- Itens utilizados na mineração: 27

## 4. Metodologia

O desenvolvimento foi dividido nas seguintes etapas:

1. Obtenção da base de dados e do dicionário.
2. Análise exploratória.
3. Filtragem dos registros.
4. Tratamento dos valores ausentes.
5. Transformação das variáveis.
6. Aplicação do algoritmo Apriori.
7. Aplicação do algoritmo FP-Growth.
8. Validação e comparação dos resultados.
9. Geração de visualizações.
10. Interpretação dos resultados.

## 5. Parâmetros da mineração

| Parâmetro                    | Valor        |
| ---------------------------- | ------------ |
| Suporte mínimo               | 1%           |
| Confiança mínima             | 50%          |
| Lift                         | Superior a 1 |
| Tamanho máximo dos conjuntos | 3 itens      |
| Repetições por algoritmo     | 5            |

## 6. Resultados

| Indicador            | Apriori  | FP-Growth |
| -------------------- | -------- | --------- |
| Conjuntos frequentes | 854      | 854       |
| Regras selecionadas  | 817      | 817       |
| Tempo médio          | 0,2819 s | 0,9627 s  |
| Desvio padrão        | 0,0415 s | 0,0764 s  |
| Tempo mínimo         | 0,2399 s | 0,8435 s  |
| Tempo máximo         | 0,3479 s | 1,0285 s  |

Os algoritmos apresentaram regras de associação idênticas e métricas numericamente equivalentes.

Nas condições experimentais utilizadas, o Apriori apresentou um tempo médio de execução aproximadamente 70,72% menor que o FP-Growth.

## 7. Principais regras de associação

| Antecedente                         | Consequente    | Suporte | Confiança | Lift |
| ----------------------------------- | -------------- | ------- | --------- | ---- |
| Diabetes e idade de 60 anos ou mais | Hipertensão    | 1,56%   | 74,79%    | 7,46 |
| Diabetes e dor nas costas           | Hipertensão    | 1,12%   | 64,68%    | 6,45 |
| Sexo feminino e diabetes            | Hipertensão    | 1,81%   | 64,42%    | 6,43 |
| Diabetes                            | Hipertensão    | 2,80%   | 61,96%    | 6,18 |
| Artralgia e artrite                 | Dor nas costas | 2,01%   | 77,37%    | 2,65 |

## 8. Tecnologias utilizadas

- Python 3.13
- Pandas
- NumPy
- PyArrow
- Mlxtend
- Matplotlib
- Seaborn
- Visual Studio Code

## 9. Estrutura do projeto

    ProjetoII_Grupo11/
    ├── 01_exploracao.py
    ├── 02_preprocessamento.py
    ├── 03_transformacao.py
    ├── 04_apriori.py
    ├── 05_fpgrowth.py
    ├── 06_comparacao.py
    ├── 07_graficos.py
    ├── DENGBR25.parquet
    ├── dic_dados_dengue.pdf
    ├── base_tratada.csv
    ├── regras_apriori.csv
    ├── regras_fpgrowth.csv
    ├── comparacao_algoritmos.csv
    ├── tempos_execucao.csv
    ├── requirements.txt
    ├── README.md
    └── graficos/

## 10. Como executar

Crie um ambiente virtual:

    py -3.13 -m venv .venv

Ative o ambiente virtual no Windows:

    .\.venv\Scripts\Activate.ps1

Instale as dependências:

    python -m pip install -r requirements.txt

Execute os arquivos na seguinte ordem:

    python 01_exploracao.py
    python 02_preprocessamento.py
    python 03_transformacao.py
    python 04_apriori.py
    python 05_fpgrowth.py
    python 06_comparacao.py
    python 07_graficos.py

Os resultados serão armazenados em arquivos CSV e os gráficos serão gerados na pasta graficos, nos formatos PNG e PDF.

Os tempos de execução podem variar conforme o equipamento e as condições de processamento.

Antes de executar o projeto, obtenha o arquivo DENGBR25.parquet no portal do DATASUS e coloque-o na pasta raiz do projeto.

A base original e a base tratada não estão disponibilizadas neste repositório público. A base tratada será gerada automaticamente durante a execução do código 03_transformacao.py.

## 11. Aplicação em Sistemas de Apoio à Decisão

As regras identificadas podem auxiliar gestores e profissionais de saúde na compreensão dos padrões clínicos e epidemiológicos, no planejamento de recursos e na identificação de perfis de pacientes com múltiplas comorbidades.

## 12. Limitações

- A análise está restrita a Minas Gerais e ao ano de 2025.
- Os dados dependem da qualidade do preenchimento das notificações.
- Registros com idade ou sexo desconhecidos foram excluídos da mineração.
- Hospitalização e evolução não foram utilizadas na mineração devido à presença de informações ausentes.
- Os parâmetros selecionados influenciam as regras encontradas.
- As associações identificadas não implicam causalidade.
- Os resultados de desempenho não podem ser generalizados para todas as bases de dados.

## 13. Conclusão

A aplicação dos algoritmos Apriori e FP-Growth permitiu identificar padrões relevantes entre sintomas, comorbidades e características epidemiológicas dos registros de dengue.

Os resultados demonstram o potencial da mineração de dados como ferramenta de apoio à tomada de decisão na área da saúde.

## 14. Referências

AGRAWAL, R.; SRIKANT, R. Fast Algorithms for Mining Association Rules. Proceedings of the 20th International Conference on Very Large Data Bases, 1994.

HAN, J.; PEI, J.; YIN, Y. Mining Frequent Patterns without Candidate Generation. Proceedings of the ACM SIGMOD International Conference on Management of Data, 2000.

BRASIL. Ministério da Saúde. Departamento de Informática do Sistema Único de Saúde (DATASUS). Sistema de Informação de Agravos de Notificação (SINAN).

MLXTEND. Frequent Patterns. Disponível em: https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/apriori/
