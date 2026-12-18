---
name: execucao
description: Executa um plano de implementação aprovado salvo em .devskill/plans e registra o progresso. Use quando o usuário pedir a execução ou a retomada de um plano existente.
license: MIT
---

# Execução

Execute o plano aprovado correspondente à tarefa atual. O plano salvo é a fonte de verdade; não dependa apenas do contexto da conversa nem amplie o escopo por conta própria. Um plano com `sistemas` no cabeçalho é compartilhado; planos antigos sem esse campo seguem o fluxo de um repositório.

## Fluxo de trabalho

Identifique a pasta em que o agente foi aberto. Se ela estiver em um repositório Git, procure `.devskill/plans/index.md` na raiz do repositório; se estiver comprovadamente fora de um repositório, procure na própria pasta de abertura. Erros inesperados do Git não significam ausência de repositório: pare e informe o erro. Se o índice ou plano esperado não for encontrado, peça ao usuário sua localização; não escolha outro plano por suposição. Leia o índice e o plano antes de selecionar o fluxo abaixo.

### Planos de um repositório

1. Confirme a raiz do repositório e leia `.devskill/plans/index.md`. Identifique o plano aprovado que corresponde à tarefa.
2. Se não houver um plano correspondente ou houver mais de uma correspondência possível, não altere o código e peça esclarecimento. Um plano `planejado` ainda não foi aprovado; peça aprovação antes de executá-lo. Planos `aprovado`, `em execução` ou `bloqueado` podem ser iniciados ou retomados conforme o pedido do usuário. Para planos `concluído` ou `abandonado`, peça confirmação antes de reabri-los.
3. Leia o plano completo e as instruções relevantes do repositório. O plano usa cabeçalho YAML (`id`, `titulo`, `status`, `criado_em`, `atualizado_em`, `issue`, `branch`, `etapa_atual`), tarefas locais identificadas como `T01`, `T02` etc. e checkboxes `- [ ]`/`- [x]`. Confira o estado atual do código e o progresso real antes de continuar etapas marcadas como concluídas.
4. Antes de qualquer mudança no código, registre em `Alterações preexistentes antes da execução` os caminhos e estados da saída de `git status --short --untracked-files=all`; confira alterações staged, unstaged e untracked. Preserve todas as alterações preexistentes. Se um arquivo necessário já tiver alterações antes do início da execução, ou se houver conflito com o plano, pare e pergunte como proceder; não descarte nem sobrescreva essas alterações.
5. Confirme que `.devskill/plans/` continua ignorado por `.git/info/exclude`. Se a exclusão estiver ausente, preserve o arquivo existente, acrescente `/.devskill/plans/` e verifique novamente antes de atualizar o plano.
6. Ao iniciar um plano `aprovado`, antes de editar arquivos, informe a branch atual e pergunte qual opção o usuário prefere: continuar nela, criar a branch sugerida `work/<slug-curto-do-plano>` ou informar um nome personalizado. Derive o slug do ID do plano, removendo o prefixo de data e, quando existir, a sequência numérica após a data; mantenha caracteres válidos para branch. Valide o nome personalizado com `git check-ref-format --branch` e confirme que qualquer branch nova, sugerida ou personalizada, ainda não existe. Se já existir, não a reutilize silenciosamente: explique o conflito e pergunte se o usuário prefere continuar na branch atual ou informar outro nome. Crie a branch nova a partir da branch atual com `git switch -c <nome>`; nunca troque para uma branch existente sem orientação explícita. Registre a escolha no plano antes de tentar criar a branch. Se houver alterações locais e o usuário escolher uma branch nova, não as carregue implicitamente: pare e pergunte se quer preservá-las na branch atual ou resolver a árvore de trabalho antes de criar a nova branch.
7. Só depois de obter a escolha e concluir a operação de branch com sucesso, altere o estado para `em execução` e atualize `atualizado_em`. Se a criação falhar, mantenha o código intacto, preserve em `branch` o nome escolhido, marque o plano como `bloqueado`, registre o erro e peça orientação. Ao retomar um plano `em execução` ou `bloqueado`, não repita a pergunta: continue somente se a branch registrada existir e a branch atual corresponder a ela. Se ela não existir ou for divergente, pare e peça orientação.
8. Defina `etapa_atual` para a primeira tarefa ainda não concluída antes de começar. Marque uma tarefa `- [x]` somente depois de concluir e verificar seu resultado. Registre os caminhos relativos ao repositório dos arquivos criados ou modificados durante esta execução em `Arquivos alterados durante execução`; não liste arquivos preexistentes, o diretório local de planos nem arquivos alterados por terceiros. Registre resultados de forma concisa em `Registro de execução`, atualize `atualizado_em`, defina `etapa_atual` para a próxima tarefa incompleta (ou `null`) e mantenha `index.md` sincronizado com as colunas `ID`, `Título`, `Estado`, `Branch` e `Arquivo`.
9. Se surgir uma decisão que altere significativamente o comportamento, o escopo ou a arquitetura, ou uma dependência não prevista, interrompa o trabalho nessa decisão e pergunte ao usuário. Não invente requisitos nem marque uma etapa como concluída se estiver bloqueada.
10. Execute as verificações previstas no plano e outras verificações focadas necessárias para as mudanças feitas. Marque validações `- [x]` somente após executá-las e registre os comandos e resultados, sem afirmar sucesso quando houver falhas.
11. Ao terminar, confirme que todas as tarefas e validações foram concluídas, atualize `status` para `concluído`, limpe `etapa_atual` e sincronize `atualizado_em` e `index.md`. Se não puder prosseguir, deixe a tarefa incompleta, use `bloqueado` e registre o motivo e a próxima ação necessária.

### Planos compartilhados

Antes de atualizar plano ou índice, confirme sua exclusão local se estiverem em um repositório, como no fluxo de um repositório. Se estiverem fora de qualquer repositório Git, não tente configurar ou verificar `info/exclude` para eles; não inclua esses arquivos em nenhum commit.

1. Confira que o plano escolhido é único e tem estado permitido conforme o fluxo de um repositório. Leia o plano completo e as instruções aplicáveis a cada sistema. O plano e o índice permanecem no local compartilhado; não os replique nos repositórios.
2. Se `sistemas` estiver vazio, peça ao usuário que identifique os sistemas e registre-os no plano antes de continuar. Resolva cada caminho em `sistemas` em relação à pasta de abertura registrada pelo local do plano, ou use o caminho absoluto informado. Confirme que cada caminho existe, é a raiz de um repositório Git distinto e corresponde ao sistema registrado. Se houver duplicidade, caminho ambíguo, sistema sem Git ou erro de acesso, bloqueie e peça orientação antes de alterar código. Execute comandos Git no repositório correspondente, por exemplo com `git -C <raiz>`.
3. Antes de alterar código ou branches, confira por sistema a saída de `git status --short --untracked-files=all` e as alterações staged, unstaged e untracked. Ao iniciar, registre esses estados como alterações preexistentes; ao retomar, preserve esse registro original e compare o estado atual com ele e com os arquivos alterados pela execução. Preserve todas as alterações preexistentes. Se um arquivo necessário já tiver alterações alheias ou houver conflito com o plano, pare e pergunte como proceder.
4. Ao iniciar um plano `aprovado`, informe a branch atual de cada sistema e peça uma escolha por repositório: continuar nela, criar `work/<slug-curto-do-plano>` ou informar um nome novo. Derive o slug como no fluxo de um repositório. Valide cada nome com `git check-ref-format --branch`, confira que branches novas não existem e não troque para uma branch existente sem orientação explícita. Se houver alterações locais em um repositório onde se escolheu branch nova, pare e pergunte como proceder; não as carregue implicitamente.
5. Registre no plano a escolha de cada branch antes de criá-la. Crie cada branch nova a partir da branch atual do respectivo repositório com `git switch -c <nome>`; registre cada resultado. Não altere código até que todas as escolhas tenham sido concluídas. Se uma operação falhar, mantenha as branches já criadas sem revertê-las, marque o plano `bloqueado`, registre o erro e peça orientação. Mantenha `branch: null` no cabeçalho e `-` no índice, registrando cada branch no sistema correspondente.
6. Após preparar todas as branches, defina `status: em execução` e `etapa_atual` para a primeira tarefa pendente. Ao retomar um plano `em execução` ou `bloqueado`, confira em cada sistema se a branch registrada existe e é a atual. Se alguma estiver ausente, divergente ou ainda não tiver sido preparada, pare e peça orientação; não crie nem troque branches silenciosamente.
7. Execute as tarefas somente nos sistemas indicados, preservando as alterações anteriores. Marque cada tarefa apenas após concluir e verificar seu resultado; registre por sistema os caminhos relativos à sua raiz dos arquivos alterados nesta execução, sem incluir planos nem arquivos preexistentes ou de terceiros. Registre explicitamente sistemas sem arquivos alterados. Atualize progresso, `etapa_atual`, `atualizado_em` e índice a cada etapa.
8. Se uma decisão alterar significativamente comportamento, escopo ou arquitetura, ou surgir dependência não prevista, pare e pergunte ao usuário. Execute as validações previstas e registre por sistema os comandos e resultados reais.
9. Quando todas as tarefas e validações estiverem concluídas, marque o plano `concluído`, limpe `etapa_atual` e sincronize o índice. Se não puder prosseguir, marque `bloqueado`, mantenha o trabalho pendente e registre o motivo e a próxima ação. Não faça commits durante a execução sem solicitação e confirmação explícitas.

## Fluxo teste-primeiro

Use esta seção apenas quando o plano declarar explicitamente `Modo de execução: teste-primeiro`. Planos sem essa declaração seguem integralmente o fluxo padrão, sem exigir tarefas separadas de testes.

1. Separe e identifique as tarefas de testes e implementação. Não prossiga para implementação enquanto houver tarefas de teste pendentes.
2. Execute os testes de regressão existentes relevantes e prepare novos testes automatizados e testes de integração conforme o plano. Execute-os antes da implementação e registre os resultados.
3. A fase falha quando um teste novo falha pela ausência da implementação esperada; ela passa somente após os testes serem considerados válidos e o ambiente não apresentar falhas não relacionadas.
4. Atualize o plano com o baseline, os testes preparados, os resultados e `etapa_atual` na primeira tarefa de implementação ainda pendente.
5. Pare antes de alterar a implementação e pergunte como continuar:
   - continuar na mesma janela de contexto;
   - iniciar um contexto novo, salvando primeiro o progresso consultável no plano e retomando depois pela skill de execução (no GitHub Copilot CLI, `new_context` e `/execucao`; no OpenCode, `/new` e `@execucao`);
   - delegar a implementação a um subagente em contexto separado (no OpenCode, a ferramenta `subagent`).
6. Se o usuário escolher continuar na mesma janela, retome as tarefas de implementação sem reiniciar a leitura do plano.
7. Se escolher contexto novo, confirme que o plano e o índice estão atualizados, use `new_context` e não continue implementando nesta janela. Na retomada, releia o plano e continue somente a partir da etapa registrada.
8. Se escolher subagente, forneça ao subagente o objetivo, os caminhos relevantes, o plano aprovado, as branches atuais dos sistemas envolvidos e o critério de validação. Não entregue decisões de arquitetura ou escopo não aprovadas. Revise o resultado na janela coordenadora e marque tarefas somente após verificar os arquivos e as validações.
9. Após os testes e a implementação passarem, execute todas as validações previstas antes de concluir o plano.

## Limites de execução

- Faça somente as mudanças necessárias para cumprir o plano aprovado; não inclua refatorações ou limpeza sem relação direta.
- Peça confirmação explícita antes de ações destrutivas ou efeitos externos, como apagar dados, publicar, fazer deploy, commit ou push.
- Não altere `.gitignore` nem adicione os arquivos de planejamento ao controle de versão.
- Não inclua segredos nem copie grandes trechos de código para os arquivos de planejamento.

## Entrega

Resuma o que foi implementado, os arquivos alterados, as verificações executadas e seus resultados. Informe o estado e o caminho do plano; se houver bloqueios, descreva-os claramente.
