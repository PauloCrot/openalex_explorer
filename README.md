# OpenAlex Explorer

Protótipo desenvolvido no âmbito de Iniciação Científica para extração, normalização e análise exploratória de metadados científicos da **América Latina e Caribe (ALC)** utilizando a API REST do OpenAlex.

> **Status:** Etapa 2 concluída — mapeamento de metadados, padronização de identificadores curtos (`W...`, `A...`, `I...`, `T...`), expansão do recorte para os 33 países da ALC, integração completa de *Works*, *Authors* e *Institutions* no menu CLI e implementação do módulo analítico de Volumetria e Série Histórica (`2023–2026`).  


---

## Recorte Geográfico e Critérios Metodológicos

* **Cobertura Regional (33 Estados Soberanos):** Adota o padrão internacional **CEPAL / CELAC** (América do Sul, América Central e Caribe, incluindo nações do CARICOM, Guiana, Suriname e Haiti), definidos explicitamente via códigos ISO 3166-1 alpha-2 em `src/config.py`.
* **Justificativa Técnica na API:** Filtros nativos de continente da OpenAlex fragmentam a região (`Mexico`, América Central e Caribe são classificados em `north_america`). A lista explícita de 33 códigos garante precisão geográfica sem exceder limites de URL. Territórios ultramarinos ou não-incorporados (ex.: `PR`, `GF`) são excluídos por vinculação estatística a jurisdições externas.
* **Comportamento do Denominador Global:** Registros recentes de repositórios, *datasets* e *preprints* sem país de afiliação mapeado (`authorships.countries` vazio) compõem o total global da API, mas não entram nos filtros geográficos — fator documentado na interpretação do *share* regional na série histórica.

---

## Arquitetura do Projeto

O repositório separa a ingestão genérica de dados (`src/etl/`) do cálculo de indicadores analíticos (`src/analytics/`), seguindo o princípio de Responsabilidade Única (SRP):

```text
openalex_explorer/
├── docs/                           # Mapeamento de esquemas e documentação técnica das entidades
├── output/                         # CSVs gerados por consulta (ignorado no versionamento)
├── scripts/                        # Scripts auxiliares de inspeção e validação de esquemas
│   ├── schemas/                    # Definições de campos (author.py, institution.py, work.py)
│   └── utils/                      # Utilitários de formatação e diagnóstico
├── src/
│   ├── analytics/                  # Lógica de indicadores e métricas da plataforma
│   │   └── volumetry/              # Dimensionamento LatAm + série histórica (2023–2026)
│   │       ├── collector.py        # Coleta de agregações brutas (meta.count e group_by)
│   │       ├── metrics.py          # Cálculos puros de Share, variação YoY e ranking por país
│   │       └── service.py          # Orquestração entre coleta, métricas e exportação CSV
│   ├── api/                        # Cliente HTTP OpenAlex (Polite Pool e tratamento de requisições)
│   ├── cli/                        # Interface interativa de linha de comando
│   │   ├── handlers/               # Controladores por domínio (geo, topic, authors, institutions, volumetry, info)
│   │   ├── menu.py                 # Menu principal unificado
│   │   └── utils.py                # Leitura segura de inputs, cancelamento e execução padronizada
│   ├── etl/                        # Fluxo padrão de ingestão de obras (extract, transform, load, pipeline)
│   ├── filters/                    # Construtores de filtros (geográficos, temáticos, autores e instituições)
│   ├── parsers/                    # Normalizadores de entidades (author.py, institution.py)
│   └── config.py                   # Configurações globais, diretório de saída e lista dos 33 países
├── main.py                         # Ponto de entrada da aplicação CLI
└── requirements.txt                # Dependências do projeto
```

---

## Funcionalidades do Painel CLI

Ao executar `python main.py`, o menu interativo disponibiliza as seguintes consultas (todas com suporte a cancelamento via `c` ou `cancelar` e exportação automática em `output/`):

1. **[Works] Coautoria direta entre 2 países (`AND`):** Extrai obras assinadas simultaneamente por pesquisadores de dois países.
2. **[Works] Consultar obras por lista de países (`OR`):** Busca publicações vinculadas a qualquer um dos países informados.
3. **[Works] Consultar obras por tópico/área:** Filtra publicações por tema específico dentro do recorte regional.
4. **[Authors] Consultar pesquisadores:** Busca autores por país ou ID de instituição (`I...`), com opção de filtrar apenas a última afiliação conhecida ou o histórico completo.
5. **[Institutions] Consultar instituições:** Lista organizações de pesquisa por um ou mais países, incluindo tópico principal e contagem de instituições associadas.
6. **[Analytics] Volumetria e Histórico ALC (`2023–2026`):** Gera três relatórios consolidados em `output/volumetry/`:
   * `latam_total_volumetry.csv`: Volume total e *share* global de *Works*, *Authors* e *Institutions*.
   * `latam_works_historical.csv`: Evolução anual (`2023–2026`), *share* global e crescimento ano a ano (*YoY*).
   * `latam_works_by_country.csv`: Ranking de produção científica entre os 33 países no período.
7. **Listar códigos ISO da América Latina e Caribe:** Exibe a tabela completa de siglas configuradas em `src/config.py`.

---

## Como Executar

1. **Clonar o repositório e criar o ambiente virtual:**
   ```bash
   git clone [https://github.com/PauloCrot/openalex_explorer.git](https://github.com/PauloCrot/openalex_explorer.git)
   cd openalex_explorer
   python -m venv .venv
   ```

2. **Ativar o ambiente e instalar as dependências:**
   ```bash
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1

   # Linux / macOS
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Configurar o e-mail do Polite Pool:**
   Verifique se a variável `EMAIL` em `src/config.py` contém um endereço válido para identificação nas requisições à API OpenAlex.

4. **Iniciar o painel interativo:**
   ```bash
   python main.py
   ```