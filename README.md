# RAG Document Assistant

Sistema conversacional com Retrieval-Augmented Generation (RAG) sobre um documento PDF acadêmico, desenvolvido em Python e Streamlit.

## Documento-base

**Introdução à Robótica Industrial** — Capítulo 1, de Vitor Ferreira Romano e Max Suell Dutra.

O PDF será disponibilizado em `data/documentos/` e também acessível por uma URL pública do GitHub (Raw). Antes de publicar o arquivo, confirme que a licença/domínio público cobre a reprodução e redistribuição do capítulo e de suas figuras.

## Estado do projeto

Versão inicial `v0.1.0`: estrutura de engenharia, interface Streamlit funcional e pontos de extensão documentados. Os requisitos R1–R6 ainda não estão implementados nesta versão.

## Requisitos

- Python 3.10 ou superior
- Git
- Conta/projeto Google AI com chave Gemini para a etapa de geração
- Conta Pinecone para a etapa de indexação vetorial

## Instalação

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## Execução

```bash
streamlit run app.py
```

A interface inicial executa com funções placeholder. Ela ainda não consulta o PDF nem chama Gemini, Pinecone ou Ragas.

## Configuração futura

1. Copie `.env.example` para `.env`.
2. Preencha as credenciais localmente.
3. Configure `PDF_URL` em `config.py` com a URL Raw do PDF no repositório.
4. Siga `DEVELOPMENT_PLAN.md` para implementar e validar cada requisito.

**Nunca publique `.env`, chaves de API ou tokens no GitHub.**

## Estrutura

```text
app.py
config.py
src/
  document_loader.py
  chunking.py
  embeddings.py
  vector_store.py
  retriever.py
  generator.py
  evaluator.py
  rag_pipeline.py
tests/
docs/
data/documentos/
evaluation/
```

## Princípio de independência dos turnos

`st.session_state` será usado somente para renderização do histórico na interface. Cada chamada futura ao pipeline receberá apenas a pergunta atual; mensagens anteriores não serão encaminhadas ao Gemini.

## Licença e atribuição

O código deste projeto poderá receber uma licença própria após decisão do autor. O PDF é um material de terceiros: mantenha a atribuição bibliográfica e confirme a situação jurídica da obra antes de redistribuí-la publicamente.
