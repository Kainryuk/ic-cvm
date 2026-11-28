# IC CVM: Iniciação Científica — Inteligência Regulatória CVM

Repositório da pesquisa de Iniciação Científica desenvolvida em conjunto por **Kelvin** e **Yuri**, integrando Extração Estruturada com Small Language Models (SLMs) e Modelagem Relacional/Vetorial (pgvector) sobre o acervo normativo da CVM.

---

> [!IMPORTANT]
> ### ⚠️ Pré-requisito Obrigatório no Windows: Caminhos Longos (`core.longpaths`)
> O acervo documental da CVM (em especial `SLM-CVM/docs/oficios-circulares/`) possui diretórios e arquivos com nomes regulatórios descritivos que ultrapassam o limite de 260 caracteres padrão do Windows (`MAX_PATH`).
>
> **Para clonar o repositório sem o erro `Filename too long` no Windows**, você deve clonar habilitando caminhos longos:
> ```powershell
> git clone -c core.longpaths=true https://github.com/yuuriolive/ic-cvm.git
> ```
> Ou habilitar o suporte permanentemente no seu Git antes de clonar:
> ```powershell
> git config --global core.longpaths true
> ```
> *(Em ambientes Linux e macOS, nenhuma configuração adicional é necessária).*

---

## 📁 Estrutura do Repositório

* **`SLM-CVM/`**: Módulo desenvolvido por **Kelvin** (Trilha B - IA & SLM):
  * Extração e inteligência regulatória utilizando modelos SLM (`qwen2.5-coder:7b`) via Ollama local;
  * Limpeza e saneamento do acervo da CVM (`organizar_resolucoes.py`);
  * Classificação e compreensão dos assuntos via prompts com trava e validação estruturada com Pydantic;
  * Modelo com trava de domínio CVM (`cvm-resolucoes`).
  * Consulte o [README do SLM-CVM](file:///c:/Users/aborr/Iniciação%20Cientifica%20Kelvin%20e%20Yuri/ic-cvm-repo/SLM-CVM/README.md) para documentação completa.
* **`docker-compose.yml`**: Configuração dos serviços de suporte (PostgreSQL + pgvector / Ollama).
