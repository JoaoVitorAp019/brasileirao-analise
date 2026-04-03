# ⚽ Análise do Brasileirão Série A — 2023 & 2024

Dashboard interativo no Power BI com dados coletados via API, comparando desempenho de times, artilheiros e o impacto do fator casa nas duas últimas temporadas do Brasileirão.

---

## 📊 Visão geral do projeto

Este projeto realiza uma análise comparativa do Brasileirão Série A entre as temporadas de 2023 e 2024, cobrindo três eixos principais:

- **Desempenho dos times** — aproveitamento, pontos, gols marcados e sofridos, saldo e evolução por rodada
- **Artilheiros** — ranking de gols, assistências e média por jogo por temporada
- **Mandante vs visitante** — comparativo de vitórias, gols e aproveitamento em casa e fora

Os dados foram coletados programaticamente via [football-data.org API](https://www.football-data.org/) e tratados com Python antes de serem carregados no Power BI.

---

## 🖼️ Dashboard

> *Print do dashboard será adicionado após publicação no Power BI Service*

---

## 🗂️ Estrutura do repositório

```
brasileirao/
│
├── coletar_brasileirao.py   # Coleta e tratamento dos dados via API
│
├── data/
│   ├── partidas.csv         # 760 partidas finalizadas (2023 + 2024)
│   ├── times.csv            # Desempenho por time e temporada (40 linhas)
│   └── artilheiros.csv      # Top 50 artilheiros por temporada (100 linhas)
│
├── dashboard/
│   └── brasileirao.pbix     # Arquivo do Power BI
│
└── README.md
```

---

## 🛠️ Tecnologias utilizadas

| Ferramenta | Uso |
|---|---|
| Python 3 | Coleta e tratamento dos dados |
| requests | Requisições à API |
| pandas | Transformação e exportação dos dados |
| Power BI | Visualização e dashboard interativo |
| football-data.org API | Fonte dos dados (plano gratuito) |

---

## ▶️ Como reproduzir

### 1. Clone o repositório

```bash
git clone https://github.com/JoãoVitorAp019/brasileirao-analise.git
cd brasileirao-analise
```

### 2. Instale as dependências

```bash
pip install requests pandas
```

### 3. Configure sua chave da API

Crie uma conta gratuita em [football-data.org](https://www.football-data.org/) e substitua no script:

```python
API_KEY = "4d579eb2f0e04a79ac237a2c81a5637c"
```

### 4. Execute a coleta

```bash
python coletar_brasileirao.py
```

Os arquivos `partidas.csv`, `times.csv` e `artilheiros.csv` serão gerados na pasta raiz.

### 5. Abra o dashboard

Abra o arquivo `dashboard/brasileirao.pbix` no Power BI Desktop e atualize as fontes de dados apontando para a pasta `data/`.

---

## 💡 Principais insights

> *Seção a ser preenchida após análise do dashboard*

Exemplos do que será explorado:
- Qual time teve maior evolução de aproveitamento entre 2023 e 2024?
- Qual artilheiro foi mais decisivo considerando gols + assistências?
- Jogar em casa ainda é uma vantagem significativa no Brasileirão?

---

## 📁 Fonte dos dados

- **API:** [football-data.org](https://www.football-data.org/)
- **Competição:** Brasileirão Série A (`BSA`)
- **Temporadas:** 2023 e 2024
- **Plano utilizado:** Gratuito (tier free)

---

## 👤 Autor

**João Vitor**
Estudante de Engenharia de Software — Cruzeiro do Sul Virtual
Foco em Análise de Dados | Python · SQL · Power BI

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin&logoColor=white)](https://linkedin.com/in/seu-perfil)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/seu-usuario)
