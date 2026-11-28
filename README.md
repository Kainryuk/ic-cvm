# IC CVM — Inteligência Regulatória com SLMs e RAG

[![CI - Lint e Testes](https://github.com/yuuriolive/ic-cvm/actions/workflows/ci.yml/badge.svg)](https://github.com/yuuriolive/ic-cvm/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16%20%2B%20pgvector-336791)
![Ollama](https://img.shields.io/badge/Ollama-Local%20SLM-black)
![Code Style](https://img.shields.io/badge/style-ruff%20%2B%20black-000000)

Projeto de **Iniciação Científica** voltado ao processamento, saneamento, extração estruturada de metadados e recuperação inteligente (**RAG**) sobre o acervo normativo da **CVM (Comissão de Valores Mobiliários)**, combinando banco de dados relacional/vetorial (`pgvector`) e modelos de linguagem de pequeno porte (**SLMs**) executados localmente.

---

> [!IMPORTANT]
> ### ⚠️ Pré-requisito Obrigatório no Windows: Caminhos Longos (`core.longpaths`)
> O acervo documental da CVM em `SLM-CVM/docs/oficios-circulares/` possui diretórios e arquivos com títulos regulatórios descritivos que ultrapassam o limite padrão de 260 caracteres do Windows (`MAX_PATH`).
>
> **Para clonar o repositório sem o erro `Filename too long` no Windows**, execute:
> ```powershell
> git clone -c core.longpaths=true https://github.com/yuuriolive/ic-cvm.git
> ```
> Ou habilite permanentemente no Git antes de clonar:
> ```powershell
> git config --global core.longpaths true
> ```
> *(Em ambientes Linux e macOS, nenhuma configuração adicional é necessária.)*

---

## 👥 Equipe e Trilhas de Pesquisa

O projeto é conduzido em conjunto, dividido em duas trilhas complementares:

| Pesquisador | Trilha | Responsabilidades Principais |
|---|---|---|
| **Yuri** | **Trilha A — Dados & Banco Vetorial** | Governança do Data Lake, deduplicação por hash SHA-256 (`gerar_hash.py`), estruturação do acervo (`separar_estrutura.py`), modelagem PostgreSQL + `pgvector` e pipeline de qualidade na raiz do projeto. |
| **Kelvin** | **Trilha B — IA & SLMs** | Inferência local via Ollama (`qwen2.5-coder:7b`), saneamento de resoluções (`organizar_resolucoes.py`), extração estruturada com Pydantic, compreensão temática e modelo com trava de domínio (`cvm-resolucoes`) em [`SLM-CVM/`](./SLM-CVM/README.md). |

---

## 📁 Estrutura do Repositório

```text
ic-cvm/
├── .github/workflows/
│   └── ci.yml                  # Pipeline unificado de CI (Trilha A + Trilha B)
├── data_lake/                  # Zonas do Data Lake (raw, processed, quarantine, silo)
├── db/                         # Scripts SQL e modelagem relacional/vetorial
├── docs/                       # Documentação e normas da CVM
├── src/                        # Scripts da Trilha A (hash, estruturação)
├── tests/                      # Testes automatizados da Trilha A
├── SLM-CVM/                    # Módulo completo da Trilha B (IA & SLM)
│   ├── src/                    # Pipelines de limpeza, extração e trava de domínio
│   ├── tests/                  # Testes unitários e baterias de avaliação do SLM
│   ├── docs/                   # Acervo normativo (resoluções, ofícios circulares, etc.)
│   ├── README.md               # Documentação detalhada do módulo SLM-CVM
│   └── requirements.txt        # Dependências do módulo SLM-CVM
├── docker-compose.yml          # Serviços PostgreSQL (pgvector) e Ollama
├── pyproject.toml              # Configuração de Ruff, Black e Pytest (raiz)
└── requirements-dev.txt        # Dependências de lint e teste (raiz)
```

---

## 🚀 Como Executar e Validar

### 1. Infraestrutura Base (Docker)
Suba os containers do PostgreSQL com `pgvector` e Ollama:
```bash
docker compose up -d
```

### 2. Trilha A — Pipeline de Dados e Testes (Raiz)
```bash
pip install -r requirements-dev.txt

# Verificação de qualidade e testes
ruff check src tests
black --check src tests
pytest
```

### 3. Trilha B — Módulo SLM-CVM
```bash
cd SLM-CVM
pip install -r requirements.txt

# Verificação de qualidade e testes do módulo
ruff check .
pytest -v
```
> Para o guia completo de execução do Ollama, geração do modelo `cvm-resolucoes`, benchmarks de hardware e scripts de extração, consulte **[`SLM-CVM/README.md`](./SLM-CVM/README.md)**.

---

## ⚙️ Integração Contínua (CI)

O repositório conta com pipeline automatizado no **GitHub Actions** ([`.github/workflows/ci.yml`](./.github/workflows/ci.yml)), executado automaticamente em `push` para as branches `main` e `kelvin` e em `pull_request` para a `main`:

| Job | Escopo | Ferramentas |
|---|---|---|
| **`lint`** | Trilha A (`src/` e `tests/`) | `ruff check`, `black --check` |
| **`testes`** | Trilha A (Python 3.11 e 3.12) | `pytest` |
| **`slm-cvm`** | Trilha B (`SLM-CVM/`) | `ruff check`, `pytest -v` |
