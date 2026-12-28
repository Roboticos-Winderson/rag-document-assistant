# DEVELOPMENT_PLAN — Plano de execução

## Regras de trabalho com o Antigravity

1. Ler `PROJECT_SPEC.md` antes de iniciar cada tarefa.
2. Trabalhar em uma fase por vez.
3. Antes de alterar arquivos, apresentar plano curto e arquivos afetados.
4. Não modificar módulos aprovados sem justificar.
5. Executar testes após cada alteração.
6. Não inventar resultados de avaliação nem declarar integração concluída sem execução real.
7. Não expor credenciais.
8. Ao terminar, informar arquivos alterados, comandos executados, resultados e limitações.

## Fases

### F0 — Bootstrap (versão atual)
- Criar estrutura de diretórios.
- Criar interface Streamlit com placeholders.
- Centralizar configurações.
- Criar documentação inicial.
- Verificar execução local.

**Aceite:** `streamlit run app.py` inicia sem credenciais e deixa explícito que o pipeline ainda não está implementado.

### F1 — Documento e ingestão
- Definir URL Raw pública.
- Baixar PDF e validar conteúdo.
- Extrair texto por página.
- Inspecionar páginas com figuras/tabelas e qualidade de extração.
- Registrar metadados do documento.

**Aceite:** relatório de ingestão com páginas, texto extraído e limitações.

### F2 — R1 Embeddings
- Comparar modelos adequados ao português.
- Registrar dimensão, custo/latência e licença/condições.
- Implementar adaptador e testes.

**Aceite:** embeddings reproduzíveis para texto e consulta, com dimensão validada.

### F3 — R2 Chunking
- Implementar baseline de tamanho fixo com overlap.
- Preservar seção/página.
- Comparar pelo menos uma estratégia/configuração alternativa.

**Aceite:** relatório de chunks, distribuição de tamanhos e exemplos de fronteiras.

### F4 — R3 Indexação vetorial
- Criar índice Pinecone.
- Implementar upsert, consulta e identificação de versão do corpus.
- Implementar controle de reindexação.

**Aceite:** consulta de teste retorna chunks e metadados corretos.

### F5 — R4 Recuperação
- Implementar Top-k configurável.
- Exibir score e fontes.
- Criar conjunto inicial de perguntas.

**Aceite:** resultados inspecionáveis e rastreáveis.

### F6 — R5 Geração Gemini
- Implementar prompt de grounding.
- Garantir que somente a pergunta atual e contexto recuperado sejam enviados.
- Implementar recusa por insuficiência de contexto.
- Validar citações.

**Aceite:** teste de independência de turnos e teste de pergunta não respondível aprovados.

### F7 — R6 Ragas
- Selecionar métricas compatíveis com a versão instalada.
- Criar dataset de avaliação.
- Executar avaliação e salvar resultados.
- Exibir métricas no Streamlit.

**Aceite:** resultados reais, reproduzíveis e acompanhados da configuração.

### F8 — Experimentos e refinamento
- Comparar chunk sizes/overlap.
- Comparar valores de Top-k.
- Comparar embeddings, se viável.
- Analisar erros e limitações.

**Aceite:** relatório comparativo e decisões justificadas.

### F9 — Entrega
- Testes finais.
- README e requirements.
- Documentação da arquitetura.
- Vídeo de 5–10 minutos.
- Tag de versão final.

## Estratégia Git

- `main`: versões estáveis.
- `dev`: integração de desenvolvimento (opcional).
- branches curtas por tarefa: `feat/ingestion`, `feat/embeddings`, etc.
- Commits pequenos e descritivos.
- Tags: `v0.1.0`, `v0.2.0` etc.
- Nunca incluir `.env`, caches, índices locais ou artefatos temporários.
