# Data Pilot — Análise de Vendas com IA

## Sobre o projeto

Aplicação desenvolvida como desafio prático do bootcamp
Santander — Dados com Python e IA, da DIO.

O Data Pilot combina um dashboard interativo de vendas
com um assistente de inteligência artificial capaz de
consultar indicadores em linguagem natural.

O princípio da aplicação é que o Python realiza os
cálculos, enquanto a IA seleciona as ferramentas
e interpreta os resultados.

## Base de dados

O dataset foi compartilhado por participantes do desafio,
pois o repositório oficial mencionado nas aulas não
estava disponível.

A base didática utilizada contém 30 pedidos, com
informações sobre produtos, categorias, clientes,
cidades, canais de venda, quantidades, preços e status.

## Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly
- OpenRouter
- OpenAI SDK
- Python-dotenv
- Git e GitHub

## Funcionalidades

- Tratamento e padronização dos dados.
- Dashboard interativo com filtro por categoria.
- Visualização da receita mensal.
- Chat com inteligência artificial.
- Function Calling para consulta de métricas.
- Integração dos filtros do dashboard com o chat.
- Tratamento de erros de comunicação com a API.

## Indicadores de vendas

| Indicador | Resultado |
|---|---:|
| Receita total | R$ 64.515,93 |
| Total geral de pedidos | 30 |
| Pedidos concluídos | 27 |
| Pedidos cancelados | 3 |
| Ticket médio | R$ 2.389,48 |
| Clientes únicos | 24 |
| Taxa de cancelamento | 10% |
| Receita média por cliente | R$ 2.688,16 |

## Arquitetura da aplicação

O projeto está organizado em quatro módulos principais:

- `preprocess.py`: preparação e limpeza dos dados.
- `metricas.py`: cálculo dos indicadores de negócio.
- `agente.py`: integração com OpenRouter e Function Calling.
- `app.py`: interface interativa desenvolvida com Streamlit.

## Ferramentas do agente

| Ferramenta | Finalidade |
|---|---|
| `receita_total` | Calcula a receita total |
| `total_pedidos` | Conta todos os pedidos |
| `total_pedidos_concluidos` | Conta os pedidos concluídos |
| `pedidos_cancelados` | Conta os pedidos cancelados |
| `ticket_medio` | Calcula o ticket médio |
| `clientes_unicos` | Conta os clientes distintos |
| `taxa_cancelamento` | Calcula a taxa de cancelamento |
| `receita_media_cliente` | Calcula a receita média por cliente |
| `receita_mensal` | Agrupa a receita por mês |

## Melhorias implementadas

- Inclusão da receita média por cliente.
- Distinção entre pedidos totais, concluídos e cancelados.
- Integração do filtro de categoria com o agente de IA.
- Formatação monetária e percentual dos resultados.
- Mensagens personalizadas de saudação e despedida.
- Exibição dos valores calculados diretamente pelo Python.

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/blximenes/datapilot.git
cd datapilot
```

### 2. Criar e ativar o ambiente virtual

No Windows, utilizando o CMD:

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o OpenRouter

Crie uma chave de API no OpenRouter, copie o arquivo
`.env.example` para `.env` e preencha as informações:

```env
OPENROUTER_API_KEY=sua_chave
OPENROUTER_MODEL=openrouter/free
```

O arquivo `.env` não deve ser versionado.

### 5. Preparar os dados

```bash
python preprocess.py
```

### 6. Executar a aplicação

```bash
streamlit run app.py
```

## Demonstração

### Dashboard

![Dashboard de vendas](prints/dashboard.png)

### Assistente de IA

![Chat com IA, exemplo 1](prints/chat_1.png)
![Chat com IA, exemplo 2](prints/chat_2.png)

## Limitações

A aplicação utiliza uma base de dados didática de
pequeno volume. O modelo gratuito do OpenRouter está
sujeito a limites de utilização, disponibilidade e
variações na qualidade das respostas.

## Autora

Bruna Luiza Ximenes da Silva

[GitHub](https://github.com/blximenes)