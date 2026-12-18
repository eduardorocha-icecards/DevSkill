---
id: "<issue-N ou AAAA-MM-DD-001-slug>"
titulo: "<título curto>"
status: aprovado
criado_em: "AAAA-MM-DD"
atualizado_em: "AAAA-MM-DD"
issue: null
branch: null
etapa_atual: null
sistemas: # Somente em plano compartilhado; omita em planos de um repositório.
  - nome: "<nome do sistema>"
    caminho: "<raiz, relativa à pasta de abertura ou absoluta>"
    branch: null
---

# <Título do plano>

## Objetivo aprovado

<Resultado esperado, de forma verificável.>

## Escopo e restrições

- Inclui:
- Não inclui:
- Restrições:
- Modo de execução: <omitido no plano padrão; use "teste-primeiro" somente com --com-testes>

## Decisões e premissas

- <Decisão ou premissa acordada; remova esta linha se não houver.>

## Questões em aberto

- Nenhuma.

## Tarefas

- [ ] **T01** — <Ação concreta e verificável.>
- [ ] **T02** — <Ação concreta e verificável; inclua dependências quando necessário.>

## Validação

- [ ] <Comando ou verificação e resultado esperado.>

## Registro de execução

- <Acrescente data, tarefa, mudança relevante e resultado da validação; não copie grandes trechos de saída.>

## Alterações preexistentes antes da execução

- Nenhuma. Em plano compartilhado, registre estado e caminhos separadamente para cada sistema.

## Arquivos alterados durante execução

- Nenhum. Em plano compartilhado, registre caminhos relativos à raiz de cada sistema, agrupados por sistema.

## Commits por sistema

- Em plano compartilhado, registre por sistema os commits confirmados e seus hashes ou o motivo de interrupção; omita esta seção em planos de um repositório.

## Bloqueios

- Nenhum.
