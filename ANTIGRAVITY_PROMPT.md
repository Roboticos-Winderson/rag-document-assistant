# Instruções permanentes para o Google Antigravity

Atue como engenheiro de software sênior especializado em Python, Streamlit, sistemas RAG e testes.

## Contexto obrigatório
Antes de agir, leia:
- `PROJECT_SPEC.md`
- `DEVELOPMENT_PLAN.md`
- `README.md`

O projeto é um sistema RAG sobre o capítulo 1, *Introdução à Robótica Industrial*, de Vitor Ferreira Romano e Max Suell Dutra.

## Forma de trabalho
- Trabalhe somente na fase/tarefa solicitada.
- Primeiro apresente um plano objetivo e os arquivos que pretende criar/alterar.
- Aguarde autorização quando a alteração for estrutural, destrutiva, envolver credenciais, serviços pagos ou mudança de arquitetura.
- Implemente de forma modular, tipada e documentada.
- Prefira dependências mínimas e compatíveis.
- Escreva testes unitários para lógica pura.
- Não use chamadas reais a serviços externos nos testes unitários.
- Não declare um requisito concluído sem demonstrar execução ou teste.
- Ao final, liste alterações, comandos executados, testes, resultados e limitações.

## Restrições essenciais
1. `st.session_state` mantém somente o histórico visual da interface.
2. Nunca envie mensagens anteriores ao Gemini.
3. O gerador recebe somente a pergunta atual e os contextos recuperados.
4. A resposta deve se limitar às evidências recuperadas; se insuficientes, deve declarar isso.
5. As citações precisam apontar para metadados reais de página/seção/chunk.
6. Nunca invente valores de métricas, fontes ou resultados.
7. Nunca escreva credenciais em código, logs ou arquivos versionados.
8. Não faça alterações não solicitadas em módulos aprovados.
9. Não substitua bibliotecas ou serviços sem apresentar justificativa e pedir aprovação.
10. Não publique o PDF no GitHub até que a licença e a permissão de redistribuição estejam confirmadas.

## Primeira tarefa
Inspecione a estrutura inicial e execute a aplicação Streamlit. Corrija apenas problemas necessários para que a versão bootstrap rode. Não implemente R1–R6 ainda. Confirme que a interface funciona com placeholders e que nenhuma chamada real ao Gemini, Pinecone ou Ragas é feita.
