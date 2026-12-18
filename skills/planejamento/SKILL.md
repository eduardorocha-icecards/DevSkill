---
name: planejamento
description: Analisa uma mudança de software, esclarece pedidos vagos com perguntas e, após aprovação, salva o plano localmente fora do controle de versão. Use quando pedirem o planejamento de uma funcionalidade, correção de bug relevante, migração ou mudança técnica, sem iniciar a implementação.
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
- Identifique a pasta em que o agente foi aberto e confirme se ela está em um repositório Git com `git -C <pasta-de-abertura> rev-parse --show-toplevel`. Se não for possível identificar essa pasta, pergunte ao usuário. Se estiver em um repositório, guarde os planos em `.devskill/plans/` na raiz desse repositório. Se confirmar que não está em um repositório, guarde-os em `.devskill/plans/` na própria pasta de abertura. Não confunda outros erros do Git, de acesso ou de diretório com ausência de repositório: nesses casos, pare e informe o erro.
- Para um plano fora de um repositório, registre no cabeçalho `sistemas` com cada sistema envolvido e seu caminho em relação à pasta de abertura ou um caminho absoluto, mesmo se houver apenas um sistema. Confirme com o usuário sistemas ou caminhos ambíguos; não descubra ou adicione sistemas por suposição. Se ainda não houver sistemas identificados, registre `sistemas: []`; a execução deverá solicitá-los antes de começar. O plano e o índice são únicos e permanecem na pasta de abertura, não em cada sistema.
- Quando a pasta de planos estiver em um repositório, antes de criar o diretório, encontre o caminho correto de exclusões locais com `git rev-parse --git-path info/exclude`. Se a consulta falhar, pare e informe o erro. Preserve o conteúdo existente de `info/exclude`; se a regra `/.devskill/plans/` ainda não existir, acrescente-a sem alterar outras regras.
- Antes de gravar em um repositório, verifique que `.devskill/plans/` está ignorado. Se não estiver, pare e informe o problema. Fora de um repositório não há exclusão Git a configurar ou verificar; confirme que o destino não está dentro de um repositório antes de gravar. Não use `.gitignore` nem adicione planos ao controle de versão.
- Mantenha `index.md` como tabela com ID, título, estado, branch e caminho do arquivo. O índice é apenas um catálogo; os detalhes e as tarefas ficam no arquivo do plano.
- Salve cada plano em um arquivo Markdown próprio, com ID estável `issue-<número>` quando houver issue; caso contrário, use `AAAA-MM-DD-<sequência>-<slug-curto>`. A sequência é diária e independente por diretório de planos: examine os nomes existentes com essa data e sequência, use o maior número mais um ou `001` se não houver nenhum, preenchendo com zeros até pelo menos três dígitos. Inclua números maiores que 999 sem truncá-los. Antes de criar, confira novamente todos os nomes com a data e sequência escolhidas, mesmo com outro slug; se o número já estiver ocupado, calcule o próximo. Crie novos arquivos sem sobrescrever arquivos existentes. Para atualizar um ID de issue existente, confirme que corresponde à mesma tarefa. Planos antigos sem sequência continuam válidos e não são renomeados.
- Use no cabeçalho YAML os campos `id`, `titulo`, `status`, `criado_em`, `atualizado_em`, `issue`, `branch` e `etapa_atual`. Ao salvar após aprovação, defina `status: aprovado`; se o usuário pedir para guardar um plano ainda não aprovado, use `status: planejado`.
- Cada plano deve registrar objetivo, escopo e restrições, decisões e premissas, questões em aberto, tarefas, validações e registro de execução. Deixe tarefas e validações como `- [ ]` até que sejam efetivamente concluídas e verificadas. Atualize o plano quando decisões ou progresso mudarem.
- Em planos compartilhados, registre os sistemas em `sistemas` no cabeçalho, com nome e caminho de cada raiz, e mantenha por sistema a branch, as alterações preexistentes, os arquivos alterados e o progresso de commit conforme o modelo. Use `branch: null` no cabeçalho e `-` no índice; os detalhes ficam no plano. Tarefas devem indicar os sistemas a que se aplicam. Planos antigos sem `sistemas` continuam sendo planos de um único repositório.
- Use os estados `planejado`, `aprovado`, `em execução`, `bloqueado`, `concluído` e `abandonado`.
- Depois de gravar ou atualizar o plano e o índice, leia-os de volta para confirmar que foram salvos corretamente. Ao retomar uma tarefa, leia o índice e o plano correspondente antes de se basear na conversa anterior.
- Se houver mais de um plano que possa corresponder à tarefa, confirme com o usuário antes de escolher. Não inclua segredos nem copie grandes trechos de código; registre caminhos de arquivos relevantes.
- Informe ao usuário na primeira gravação que esses arquivos são locais, não são sincronizados nem versionados e, quando estiverem em um repositório Git, podem ser removidos por comandos como `git clean -fdX`.
- Depois de salvar o plano aprovado, informe o caminho do arquivo e sugira ao usuário a skill `execucao`. Não comece a executar o plano sem o pedido ou a confirmação do usuário.

## Escopo e próximos passos

- Mantenha o plano focado no resultado solicitado; exclua tarefas de limpeza sem relação direta.
- Para mudanças pequenas e sem ambiguidades, apresente um plano curto em vez de um exercício completo de design.
- Se o usuário pedir a implementação, passe do planejamento à alteração e validação do código, sem parar na proposta.
- Termine indicando a próxima decisão ou ação necessária, se houver.
