# PROJECT_SPEC — RAG Document Assistant

**Versão:** 0.1.0  
**Status:** especificação inicial  
**Idioma da interface:** português (Brasil)

## 1. Objetivo

Construir uma aplicação conversacional em Streamlit que responda perguntas sobre um documento PDF acadêmico usando Retrieval-Augmented Generation (RAG). A resposta deverá ser fundamentada exclusivamente nos trechos recuperados, apresentar referências verificáveis ao documento e exibir métricas de avaliação do Ragas.

## 2. Documento-base

- Título: *Introdução à Robótica Industrial*
- Autores indicados no capítulo: Vitor Ferreira Romano e Max Suell Dutra
- Escopo: Capítulo 1, 21 páginas no arquivo fornecido
- Idioma: português
- Estrutura identificada: introdução e histórico; sistemas robóticos; classificações; projeto de robô; efetuadores; aplicações; referências.
- Elementos: texto, figuras, diagramas e tabelas.

O sistema deverá preservar, quando disponíveis, número da página, seção, título da seção, identificador do chunk e origem do documento. A extração de imagens/diagramas e OCR serão avaliados separadamente; não se deve presumir que a extração textual capture todo o conteúdo visual.

## 3. Requisitos funcionais obrigatórios

### R1 — Modelo de embedding
Selecionar e configurar um modelo adequado ao idioma português e ao domínio técnico. Registrar nome, versão, dimensão, provedor e parâmetros. Permitir substituição por configuração/adaptador.

### R2 — Chunking
Implementar estratégia escolhida e parâmetros configuráveis: tamanho, mínimo/máximo e overlap. Preservar fronteiras de seção e metadados. Estabelecer baseline e documentar justificativa.

### R3 — Banco vetorial e metadados
Persistir vetores e chunks no Pinecone, incluindo metadados para rastreabilidade. Definir namespace e identificação/versionamento do documento. Evitar reindexação desnecessária.

### R4 — Recuperação Top-k
Configurar k, consultar o índice e retornar texto, score e metadados. Registrar os resultados recuperados para inspeção e avaliação.

### R5 — Geração fundamentada com Gemini
Usar `google-genai`. Cada chamada deve receber somente a pergunta atual e os trechos recuperados para aquele turno. O prompt deve:
- instruir o modelo a responder somente com base no contexto;
- declarar insuficiência quando não houver evidência;
- não completar lacunas com conhecimento externo;
- exigir citações identificáveis por página/seção/chunk;
- distinguir evidência explícita de inferência.

Não enviar histórico de chat ao modelo.

### R6 — Avaliação com Ragas
Integrar Ragas e apresentar métricas adequadas à versão e ao pipeline, incluindo quando aplicável faithfulness, answer relevancy, context precision e context recall. Registrar configuração, conjunto de perguntas, respostas, contextos e resultados. Ground truth será opcional, mas recomendado para avaliação controlada.

## 4. Requisitos de interface e robustez

- Streamlit com `st.chat_message` e `st.chat_input`.
- `st.session_state` exclusivamente para histórico visual.
- Barra lateral com identificação e URL do PDF e ação para limpar a conversa visual.
- `st.spinner` durante preparação e processamento.
- Tratamento de falhas de rede, credenciais, limites de API e documento inválido.
- Cache/reuso do pipeline e do índice.
- Apresentação de resposta, referências e métricas.
- Mensagens claras quando a resposta não estiver disponível no documento.

## 5. Arquitetura lógica

1. Ingestão: obter PDF, validar e extrair texto por página.
2. Estrutura documental: identificar títulos/seções quando possível.
3. Chunking: gerar fragmentos com metadados.
4. Embeddings: transformar chunks em vetores.
5. Indexação: armazenar no Pinecone.
6. Recuperação: buscar Top-k para a pergunta atual.
7. Geração: Gemini responde usando somente o contexto recuperado.
8. Avaliação: Ragas avalia resposta e recuperação.
9. Interface: exibir resposta, referências e métricas.

## 6. Princípios de arquitetura

- Separação de responsabilidades por módulo.
- Configuração centralizada.
- Interfaces/adaptadores para permitir trocar embedding, vector store, LLM e avaliador.
- Testes unitários sem chamadas externas.
- Testes de integração separados e explicitamente habilitados.
- Logs sem segredos e sem exposição desnecessária de conteúdo sensível.
- Reprodutibilidade: registrar parâmetros e versões.
- Falha fechada: sem evidência suficiente, não inventar resposta.

## 7. Segurança e publicação

- Repositório GitHub público.
- Nunca versionar `.env`, chaves, tokens, credenciais ou dados privados.
- Usar variáveis de ambiente/gestor de segredos.
- Confirmar licença e permissão de redistribuição do PDF antes de publicar o arquivo no repositório. A afirmação de que o material está em domínio público deve ser validada quanto à edição, texto, figuras e demais elementos.
- Manter atribuição bibliográfica do documento.

## 8. Critérios de aceite

O projeto será considerado concluído quando:
1. A aplicação inicia e funciona conforme instruções.
2. O PDF é carregado e processado sem reindexação por pergunta.
3. Os chunks mantêm metadados rastreáveis.
4. A recuperação retorna Top-k resultados verificáveis.
5. O Gemini responde sem histórico conversacional e com citações.
6. Perguntas sem evidência recebem resposta de insuficiência.
7. Ragas apresenta métricas válidas.
8. A interface mostra resposta, referências e avaliação.
9. Testes e experimentos são documentados.
10. README, dependências e vídeo demonstrativo estão prontos.

## 9. Fora do escopo inicial

- OCR completo de todas as figuras e diagramas.
- Ingestão de múltiplos PDFs.
- Busca híbrida e re-ranking na primeira entrega.
- Agentic RAG.
- Autenticação multiusuário.

Esses itens poderão ser adicionados em versões futuras sem alterar o contrato central do pipeline.
