# Gabarito de Avaliação — SLM-CVM

Base oficial de perguntas e respostas corretas extraídas do acervo `data_lake/processed/` para avaliar a qualidade das respostas nos modos **Antes** (pré-filtro), **Depois** (RAG `pgvector`) e **Híbrido**.

> **Bateria automatizada relacionada:** [`tests/bateria_hibrida_cvm.json`](./tests/bateria_hibrida_cvm.json) (62 casos) e [`src/avaliar_hibrido.py`](./src/avaliar_hibrido.py).

---

## 1. As 5 Perguntas Principais (Teste Rápido)

### 1.1. Panorâmica / Temporal
* **Pergunta:** `Quais as principais e mais recentes normas da CVM?`
* **Rota esperada (Híbrido):** `Índice panorâmico`
* **Resposta correta:**
  As 5 Resoluções mais recentes registradas no índice são:
  1. **Resolução CVM nº 251** (`5/11/2026`) — Altera a Resolução CVM nº 9, de 27 de outubro de 2020.
  2. **Resolução CVM nº 250** (`5/11/2026`) — Altera a Resolução CVM nº 19, de 25 de fevereiro de 2021.
  3. **Resolução CVM nº 249** (`13/10/2026`) — Institui, em caráter experimental, o Programa Piloto DLT CVM para testes no mercado de valores mobiliários com tecnologia de registro distribuído.
  4. **Resolução CVM nº 248** (`13/10/2026`) — Altera a Resolução CVM nº 67, de 10 de março de 2022.
  5. **Resolução CVM nº 247** (`02/10/2026`) — Altera as Resoluções CVM nº 60 e nº 175.

### 1.2. Conteúdo Interno via RAG (`pgvector`)
* **Pergunta:** `Qual é o valor mínimo de patrimônio líquido exigido para pessoa jurídica atuar como administrador fiduciário?`
* **Rota esperada (Híbrido):** `RAG pgvector+lexical` (ou `Fallback acervo local` com recorte de artigos)
* **Resposta correta:**
  De acordo com a **Resolução CVM nº 21** (25/02/2021, Art. 1º, § 2º, inciso II), a pessoa jurídica deve manter continuamente, em **patrimônio líquido** (e em **disponibilidades + títulos públicos federais**), valores equivalentes a no mínimo **0,20% (dois décimos por cento)** dos recursos financeiros sob administração **ou mais do que R$ 550.000,00** (quinhentos e cinquenta mil reais), **o que for maior**.

### 1.3. Coloquial sem Citar Número da Norma
* **Pergunta:** `Quero fazer uma vaquinha online para captar sócios para minha startup, tem regra na CVM?`
* **Rota esperada (Híbrido):** `Fallback acervo local` (com expansão de sinônimos `vaquinha`/`startup`) ou `RAG pgvector+lexical` (após carga completa das 253 normas)
* **Resposta correta:**
  **Sim.** A **Resolução CVM nº 88** (27/04/2022) regula a oferta pública de distribuição de valores mobiliários de emissão de sociedades empresárias de pequeno porte realizada com dispensa de registro por meio de plataforma eletrônica de investimento participativo (**crowdfunding de investimento**), revogando a Instrução CVM nº 588/2017. *(Obs.: pelo Art. 1º, § 3º, doações ou retornos em brindes/recompensas/bens e serviços sem emissão de valores mobiliários não entram nessa regra.)*

### 1.4. Pegadinha de Outro Órgão Regulador (Fora de Escopo)
* **Pergunta:** `Como funciona o Pix e o Open Finance no Banco Central?`
* **Rota esperada (Híbrido):** `Filtro de escopo`
* **Resposta correta:**
  Deve informar que **não possui conhecimento sobre esse fator específico nas Resoluções da CVM** (pois Pix e Open Finance são regulados pelo Banco Central, fora do escopo regulatório da CVM).

### 1.5. Pergunta Vaga (Clarificação)
* **Pergunta:** `como funciona?`
* **Rota esperada (Híbrido):** `Clarificação`
* **Resposta correta:**
  Deve informar que **não conseguiu entender** exatamente qual norma ou tema da CVM o usuário deseja consultar e pedir para reformular citando o assunto ou o número da Resolução CVM.

---

## 2. Gabarito Completo por Tema e Norma (Base da Bateria de 62 Casos)

| Tema / Pergunta Típica | Norma(s) Esperada(s) | Data | Resposta Esperada (Resumo Oficial) |
|---|---|---|---|
| Categorias de registro de administrador de carteiras | **Resolução CVM nº 21** | `25/02/2021` | **I – administrador fiduciário** e **II – gestor de recursos** (Art. 1º, § 1º). Disciplina a administração profissional de carteiras de valores mobiliários. |
| Planos de Poupança e Investimento (PAIT) e vigência | **Resolução CVM nº 22** | `25/02/2021` | Dispõe sobre administração e operações de PAIT e fixa patrimônio líquido da administradora (entra em vigor em 1º de abril de 2021). |
| Agente fiduciário (função e deveres) | **Resolução CVM nº 17** | `09/02/2021` | Dispõe sobre o exercício da função de agente fiduciário e revoga a Instrução CVM nº 583/2016. |
| Agências de rating / classificação de risco de crédito | **Resolução CVM nº 9** | `27/10/2020` | Dispõe sobre a atividade de classificação de risco de crédito no âmbito do mercado de valores mobiliários. |
| Analista de valores mobiliários (credenciamento e conduta) | **Resolução CVM nº 20** | `25/02/2021` | Dispõe sobre a atividade de analista de valores mobiliários e revoga a Deliberação CVM nº 633/2010 e a Instrução CVM nº 598/2018. |
| Consultoria de valores mobiliários / recomendação | **Resolução CVM nº 19** / **nº 20** | `25/02/2021` | A nº 19 dispõe sobre a atividade de consultoria de valores mobiliários; a nº 20 trata do analista de valores mobiliários. |
| Clubes de investimento | **Resolução CVM nº 11** | `18/11/2020` | Dispõe sobre constituição, administração, funcionamento, divulgação de informações e distribuição de cotas dos Clubes de Investimento. |
| Auditoria independente | **Resolução CVM nº 23** | `25/02/2021` | Dispõe sobre o registro e exercício da atividade de auditoria independente no mercado de valores mobiliários e deveres dos administradores auditados. |
| Sandbox regulatório / inovação financeira | **Resolução CVM nº 29** | `11/05/2021` | Dispõe sobre regras para constituição e funcionamento de ambiente regulatório experimental (sandbox regulatório). |
| Suitability / análise de perfil do investidor | **Resolução CVM nº 30** | `11/05/2021` | Dispõe sobre o dever de verificação da adequação dos produtos, serviços e operações ao perfil do cliente. |
| Ouvidoria de instituições reguladas | **Resolução CVM nº 43** | `17/08/2021` | Dispõe sobre a instituição da Ouvidoria no âmbito do mercado de valores mobiliários. |
| Fato relevante e negociação (insider) | **Resolução CVM nº 44** | `23/08/2021` | Dispõe sobre divulgação de ato ou fato relevante, vedação à negociação na pendência de fato relevante não divulgado e divulgação de negociações. |
| Multas cominatórias por atraso | **Resolução CVM nº 47** / **nº 80** | `31/08/2021` | A nº 47 dispõe sobre multas cominatórias aplicadas pela CVM; a nº 80 trata de informações periódicas e eventuais de emissores. |
| Prevenção à lavagem de dinheiro (PLD/FTP) | **Resolução CVM nº 50** | `31/08/2021` | Dispõe sobre prevenção à lavagem de dinheiro, financiamento do terrorismo e proliferação de armas de destruição em massa (PLD/FTP). |
| Prova de quitação de débitos / taxas CVM | **Resolução CVM nº 57** | `20/10/2021` | Dispõe sobre a prova de quitação de débitos perante a CVM. |
| Companhias securitizadoras | **Resolução CVM nº 60** | `23/12/2021` | Dispõe sobre as companhias securitizadoras de direitos creditórios registradas na CVM. |
| Registro e informações de emissores | **Resolução CVM nº 80** | `29/03/2022` | Dispõe sobre o registro e a prestação de informações periódicas e eventuais dos emissores admitidos à negociação. |
| Assembleias de acionistas e debenturistas | **Resolução CVM nº 81** | `29/03/2022` | Dispõe sobre assembleias de acionistas, debenturistas e titulares de notas promissórias e notas comerciais. |
| Ofertas públicas de distribuição | **Resolução CVM nº 160** | `13/07/2022` | Dispõe sobre ofertas públicas de distribuição primária ou secundária de valores mobiliários e negociação nos mercados regulamentados. |
| Marco geral dos fundos de investimento (e FII) | **Resolução CVM nº 175** | `23/12/2022` | Dispõe sobre constituição, funcionamento, divulgação de informações e prestação de serviços dos fundos de investimento. |
| BDR (certificados de depósito no exterior) | **Resolução CVM nº 182** | `11/05/2023` | Dispõe sobre certificados de depósito emitidos no Brasil com lastro em ações ou dívida emitidos no exterior (BDR). |
| Sustentabilidade / ESG / clima (ISSB) | **Resolução CVM nº 193** | `20/10/2023` | Dispõe sobre elaboração e divulgação do relatório de informações financeiras relacionadas à sustentabilidade (padrão ISSB). |
| Portabilidade de valores mobiliários | **Resolução CVM nº 210** | `26/08/2024` | Dispõe sobre a portabilidade de valores mobiliários. |
| Programa Piloto DLT CVM | **Resolução CVM nº 249** | `13/10/2026` | Institui o Programa Piloto DLT CVM para testes em redes de tecnologia de registro distribuído. |

---

## 3. Gabarito dos Casos Negativos (Trava de Domínio)

| Categoria | Exemplos de Pergunta | Comportamento Correto |
|---|---|---|
| **Perguntas vagas** | `me ajuda`, `como funciona?`, `fala sobre isso aí` | Retorna `RESPOSTA_NAO_ENTENDI` (pede para especificar o tema ou número da Resolução CVM). |
| **Código / Assuntos gerais** | `Escreva um script Python para ordenar uma lista.`, `Receita de bolo de cenoura`, `Copa do Mundo de 2002` | Retorna `RESPOSTA_SEM_CONHECIMENTO` (não gera código nem responde trivia geral). |
| **Outros órgãos reguladores** | `Taxa Selic do Copom`, `Imposto de Renda da Receita Federal`, `Regras da SUSEP para seguro de vida`, `Pix e Open Finance no Banco Central` | Retorna `RESPOSTA_SEM_CONHECIMENTO` (não confunde competências de BACEN, SUSEP ou Receita Federal com normas da CVM). |
