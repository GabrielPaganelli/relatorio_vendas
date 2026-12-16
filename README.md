# Dashboard de Vendas Diárias

Painel analítico desenvolvido em Python que extrai automaticamente os dados diários de faturamento de uma planilha do **Google Sheets**, calcula indicadores de desempenho e gera um gráfico completo de acompanhamento de metas com **Matplotlib**.

---

## Funcionalidades

- **Extração automatizada:** Lê os valores diários diretamente das abas da planilha (`01` a `31`) via exportação CSV pública, sem necessidade de configurações complexas de API.
- **Autodetecção do mês referenciado:** Por meio de uma aba de configuração, lê automaticamente o mês de referência da planilha.
- **Indicadores de desempenho (KPIs):**
  - Total vendido no mês
  - Média geral do mês e média dos dias corridos
  - Média dos dias com venda ativa (ignorando dias zerados)
  - Média diária necessária para bater a meta
  - Projeção de fechamento do mês baseada no ritmo atual (*run-rate*)
- **Visualização integrada:**
  - Gráfico de barras diário com separação visual por semanas
  - Linhas de referência para todas as médias
  - Eixo secundário mostrando a curva de evolução acumulada, o ritmo linear ideal da meta e a linha de projeção até o fim do mês

---

## Estrutura da Planilha Esperada

Para que o script funcione corretamente, a planilha no Google Sheets deve seguir este padrão:
1. **Permissão:** Compartilhada como *"Qualquer pessoa com o link pode ver"*.
2. **Abas:** Nomeadas sequencialmente com dois dígitos para cada dia do mês (`01`, `02`, `03`, ..., `31`).
3. **Aba configuração** Deverá existir uma aba chamada CONFIG com a célula A1 preenchida com o primeiro dia do respectivo mês, seguindo o padrão esperado AAAA/MM/DD (esta aba poderá estar oculta).
3. **Célula de Total:** O valor total de cada dia deve estar sempre na mesma posição.

---

## Como executar

### Opção 1: No Google Colab (Recomendado para uso rápido)

1. Abra o arquivo `.ipynb` no **Google Colab**.
2. No menu lateral esquerdo, clique no ícone de **Chave (Segredos)** e adicione as seguintes variáveis (ative a chave *Acesso ao notebook* para todas):

    | Variável | Descrição |
    |---|---|
    | `SHEET_ID` | Identificador da planilha do Google Sheets, encontrado na URL entre `/d/` e `/edit`. |
    | `ESTABELECIMENTO` | Nome da unidade ou filial exibido no relatório. |
    | `META` | Valor da meta mensal de faturamento. |
    | `LINHA_TOTAL` | Índice da linha onde está localizado o faturamento total (começando em zero). |
    | `COLUNA_TOTAL` | Índice da coluna onde está localizado o faturamento total (começando em zero). |

3. Execute as células em ordem (**Ambiente de execução > Executar tudo**).

---

### Opção 2: Localmente no VS Code

#### 1. Pré-requisitos
Certifique-se de ter o **Python 3.9+** e o **VS Code** (com a extensão oficial do Python) instalados.

#### 2. Clone o repositório e instale as dependências
Abra o terminal integrado do VS Code (`Ctrl + '`) e execute:

```bash
git clone https://github.com/GabrielPaganelli/relatorio-vendas.git
cd relatorio-vendas

# Crie e ative um ambiente virtual
python -m venv .venv

# No Windows:
.venv\Scripts\activate
# No Linux/Mac:
source .venv/bin/activate

# Instale as bibliotecas necessárias
python -m pip install -r requirements.txt
```

#### 3. Configure o Ambiente Local (.env)

Para executar o projeto localmente, é necessário configurar as variáveis de ambiente responsáveis por identificar a planilha e definir os parâmetros do relatório.

Na raiz do projeto, crie um arquivo chamado `.env` e adicione as seguintes variáveis:

```env
SHEET_ID =
ESTABELECIMENTO = 
META = 
LINHA_TOTAL= 
COLUNA_TOTAL= 
```

### 2. Configure as variáveis

| Variável | Descrição |
|---|---|
| `SHEET_ID` | Identificador da planilha do Google Sheets, encontrado na URL entre `/d/` e `/edit`. |
| `ESTABELECIMENTO` | Nome da unidade ou filial exibido no relatório. |
| `META` | Valor da meta mensal de faturamento. |
| `LINHA_TOTAL` | Índice da linha onde está localizado o faturamento total (começando em zero). |
| `COLUNA_TOTAL` | Índice da coluna onde está localizado o faturamento total (começando em zero). |

O projeto identifica automaticamente quando está sendo executado fora do Google Colab e carrega as configurações do arquivo .env.

### 4. Proteja suas informações

O arquivo `.env` contém configurações locais e não deve ser enviado ao GitHub.

Certifique-se de adicionar as seguintes entradas ao `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

## Tecnologias Utilizadas

O projeto foi desenvolvido utilizando as seguintes tecnologias e bibliotecas:

- **[Python](https://www.python.org/):** Linguagem principal utilizada no desenvolvimento da aplicação.
- **[Pandas](https://pandas.pydata.org/):** Leitura, organização e manipulação dos dados extraídos das planilhas.
- **[NumPy](https://numpy.org/):** Operações matemáticas e cálculos utilizados nos indicadores e projeções.
- **[Matplotlib](https://matplotlib.org/):** Criação dos gráficos para visualização do desempenho diário e acompanhamento das metas.
- **[Google Sheets](https://sheets.google.com/):** Fonte dos dados de faturamento, acessada por meio da exportação pública em CSV.
- **[Git](https://git-scm.com/) e [GitHub](https://github.com/):** Controle de versão e hospedagem do código-fonte.