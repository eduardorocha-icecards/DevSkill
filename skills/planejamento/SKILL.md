---
name: planejamento
description: Analisa uma mudança de software, esclarece pedidos vagos com perguntas e, após aprovação, salva o plano fora do controle de versão do projeto. Use quando pedirem o planejamento de uma funcionalidade, correção de bug relevante, migração ou mudança técnica, sem iniciar a implementação.
license: MIT
---

# Planejamento

Elabore um plano de implementação prático com base no repositório e no pedido. Planejar não autoriza alterar código, testes ou arquivos versionados. A única exceção é criar ou atualizar os arquivos locais de planejamento descritos em “Persistência do planejamento”, depois que o usuário aprovar o plano.

## Fluxo de trabalho

0. Quando o pedido vier com `--com-testes`, ative o modo opcional `teste-primeiro`. Sem esse parâmetro, mantenha o fluxo padrão sem exigir testes ou uma fase separada de execução. O modo não é ativado automaticamente pela presença de palavras como “teste” no pedido; ele só é ativado por `--com-testes`.

1. Resuma brevemente o resultado solicitado e identifique as restrições que afetam o design.
2. Examine o código, os testes e a documentação relevantes do projeto. Siga os padrões existentes e rastreie os pontos de chamada diretamente relacionados; não presuma que o repositório está vazio ou que um design proposto já existe.
3. Separe fatos verificados de suposições. Se o pedido estiver muito vago ou ambíguo, identifique as informações que faltam e faça perguntas claras e específicas antes de propor o plano. Agrupe perguntas relacionadas em uma única rodada quando possível. Não invente requisitos nem trate suposições de alto impacto como fatos. Para dúvidas de baixo impacto, ou quando a resposta puder ser inferida do repositório, declare uma suposição razoável e prossiga.
4. Proponha a abordagem mais simples que atenda ao pedido. Mencione alternativas somente quando houver diferenças relevantes entre elas.
5. Apresente um plano ordenado, indicando as áreas que provavelmente serão alteradas, os edge cases importantes e as etapas de validação pertinentes. Separe tarefas de implementação das tarefas de validação e aponte dependências entre etapas quando necessário.
6. Cite caminhos de arquivos e símbolos relevantes para embasar as recomendações. Não afirme que testes ou verificações passaram se não tiverem sido executados.

## Modo `--com-testes`

Use este modo somente quando o pedido incluir explicitamente `--com-testes`. O modo padrão continua igual e não precisa incluir testes.

No modo teste-primeiro:

- O plano deve declarar `Modo de execução: teste-primeiro` em Escopo e restrições.
- Separe a preparação da validação dos testes da implementação em tarefas distintas.
- Inclua testes de regressão existentes, novos testes automatizados e testes de integração relevantes ao comportamento pedido.
- Defina primeiro o baseline dos testes existentes e, em seguida, testes novos ou atualizados que falhem pela ausência da implementação sem mascarar falhas ambientais ou preexistentes.
- Não registre os testes como aprovados até que sejam preparados e executados.
- Termine o plano com uma validação de teste-primeiro e uma dependência explícita: a implementação só começa após o usuário confirmar o resultado da fase de testes.
- Não determine antecipadamente se a implementação continuará na mesma janela, em contexto novo ou em subagente. Isso é escolhido pelo usuário após os testes passarem.

## Persistência do planejamento

- Só salve um plano depois que o usuário o aprovar ou pedir explicitamente para salvá-lo. Até lá, apresente a proposta na conversa sem criar arquivos.
- Use `references/modelo-plano.md` como modelo. Cada tarefa deve ser concreta, verificável e receber um ID local ao plano (`T01`, `T02`); não reutilize esses IDs em outros planos.
- Guarde os planos na raiz do repositório, em `.devskill/plans/`. Não use `.gitignore` nem adicione planos ao controle de versão.
- Antes de criar o diretório, confirme a raiz com `git rev-parse --show-toplevel` e encontre o caminho correto do arquivo local de exclusões com `git rev-parse --git-path info/exclude`. Se o projeto não for um repositório Git ou esses comandos falharem, não crie arquivos: explique o bloqueio e pergunte onde o usuário quer guardá-los.
- Preserve o conteúdo existente de `info/exclude`. Se a regra `/.devskill/plans/` ainda não existir, acrescente-a sem alterar outras regras. Não modifique `.gitignore`.
- Verifique que `.devskill/plans/` está ignorado antes de gravar qualquer plano. Se não estiver, pare e informe o problema em vez de criar arquivos que possam aparecer no `git status`.
- Mantenha `index.md` como tabela com ID, título, estado, branch e caminho do arquivo. O índice é apenas um catálogo; os detalhes e as tarefas ficam no arquivo do plano.
- Salve cada tarefa em um arquivo Markdown próprio, com ID estável `issue-<número>` quando houver issue; caso contrário, use `AAAA-MM-DD-<slug-curto>`. Não sobrescreva um plano existente sem confirmar que ele corresponde à mesma tarefa.
- Use no cabeçalho YAML os campos `id`, `titulo`, `status`, `criado_em`, `atualizado_em`, `issue`, `branch` e `etapa_atual`. Ao salvar após aprovação, defina `status: aprovado`; se o usuário pedir para guardar um plano ainda não aprovado, use `status: planejado`.
- Cada plano deve registrar objetivo, escopo e restrições, decisões e premissas, questões em aberto, tarefas, validações e registro de execução. Deixe tarefas e validações como `- [ ]` até que sejam efetivamente concluídas e verificadas. Atualize o plano quando decisões ou progresso mudarem.
- Use os estados `planejado`, `aprovado`, `em execução`, `bloqueado`, `concluído` e `abandonado`.
- Depois de gravar ou atualizar o plano e o índice, leia-os de volta para confirmar que foram salvos corretamente. Ao retomar uma tarefa, leia o índice e o plano correspondente antes de se basear na conversa anterior.
- Se houver mais de um plano que possa corresponder à tarefa, confirme com o usuário antes de escolher. Não inclua segredos nem copie grandes trechos de código; registre caminhos de arquivos relevantes.
- Informe ao usuário na primeira gravação que esses arquivos são locais, não são sincronizados nem versionados e podem ser removidos por comandos como `git clean -fdX`.
- Depois de salvar o plano aprovado, informe o caminho do arquivo e sugira ao usuário a skill `execucao`. Não comece a executar o plano sem o pedido ou a confirmação do usuário.

## Escopo e próximos passos

- Mantenha o plano focado no resultado solicitado; exclua tarefas de limpeza sem relação direta.
- Para mudanças pequenas e sem ambiguidades, apresente um plano curto em vez de um exercício completo de design.
- Se o usuário pedir a implementação, passe do planejamento à alteração e validação do código, sem parar na proposta.
- Termine indicando a próxima decisão ou ação necessária, se houver.
