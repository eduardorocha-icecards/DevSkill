---
name: commit
description: Cria um commit local Conventional Commits em pt-BR com as alterações de um plano concluído. Use quando o usuário pedir para preparar ou fazer commit das mudanças implementadas por uma execução.
license: MIT
---

# Commit

Crie commits locais apenas para as alterações da execução do plano correspondente. Nunca faça push, amend, rebase, reset ou force-push. Um plano com `sistemas` no cabeçalho é compartilhado; planos antigos sem esse campo seguem o fluxo de um repositório.

## Fluxo de trabalho

Identifique a pasta em que o agente foi aberto. Se ela estiver em um repositório Git, procure `.devskill/plans/index.md` na raiz do repositório; se estiver comprovadamente fora de um repositório, procure na própria pasta de abertura. Erros inesperados do Git não significam ausência de repositório: pare e informe o erro. Se o índice ou plano esperado não for encontrado, peça ao usuário sua localização; não escolha outro plano por suposição. Leia o índice e o plano antes de selecionar o fluxo abaixo.

### Planos de um repositório

1. Confirme a raiz do repositório, leia `.devskill/plans/index.md` e identifique o plano da execução que o usuário quer registrar. Se não houver correspondência única, peça esclarecimento.
2. Leia o plano completo. Só prossiga se `status` for `concluído` e se `Arquivos alterados durante execução` contiver caminhos explícitos. Não use o próprio plano, o índice ou outros arquivos de `.devskill/plans/` como conteúdo do commit.
3. Confira a branch atual e compare com a branch registrada no plano, quando houver. Se forem diferentes, explique a divergência e pergunte como proceder.
4. Valide os caminhos do manifesto: devem ser relativos à raiz do repositório, sem `..`, sem caminhos absolutos e sem duplicatas. O manifesto orienta a atribuição, mas não é uma lista fechada de arquivos. Se estiver ausente, vazio ou inválido, peça orientação; se estiver desatualizado, investigue os diffs antes de decidir.
5. Inspecione `git status --short --untracked-files=all`, `git diff --cached` e `git diff`. Liste também os arquivos untracked e leia seu conteúdo, pois eles não aparecem no diff normal. Compare as mudanças com `Arquivos alterados durante execução` e `Alterações preexistentes antes da execução`; uma diferença entre esses registros e o status não é, por si só, motivo para recusar o commit.
6. Classifique cada arquivo e hunk pelo diff: inclua mudanças fora do manifesto quando claramente relacionadas ao objetivo do plano; exclua as alheias. Se um arquivo misturar alterações do plano com outras, selecione somente os hunks relacionados. Se não conseguir atribuir ou separar com segurança, houver conteúdo sensível/inesperado, ou não for possível distinguir alterações preexistentes, pare e peça orientação. Nunca inclua alterações alheias staged, unstaged ou untracked.
7. Determine o tipo Conventional Commits que melhor descreve as mudanças selecionadas, usando o diff e o objetivo, não apenas o nome do plano. Use o formato `tipo(escopo-opcional): descrição em pt-BR`. Mantenha tipos convencionais, como `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore` e `revert`; escreva uma descrição curta no presente do indicativo, 3ª pessoa do singular (por exemplo, `alinha página e valida campo`, não `alinhe página e valide campo`). Use escopo apenas quando ajudar a identificar a área alterada.
8. Se o cabeçalho `issue` do plano tiver um número válido, acrescente ao final da mensagem, em uma linha separada, `Refs: #<número>`. Se não houver issue, não invente nem acrescente trailer.
9. Prepare o staging apenas das mudanças selecionadas: use `git add -- <caminhos>` somente quando todas as mudanças daquele arquivo forem do plano; para arquivos mistos, selecione hunks sem interação, por exemplo gerando os hunks com `git diff -- <caminho>` e aplicando-os com `git apply --cached`; use `git add -p -- <caminho>` apenas quando houver terminal interativo. Nunca use staging amplo. Se houver conteúdo alheio já staged e não puder mantê-lo fora do commit sem alterar o estado preexistente, pare e peça orientação.
10. Revise `git diff --cached --name-only`, `git diff --cached --check`, `git diff --cached --stat` e o diff staged completo. Confirme que o conteúdo staged corresponde apenas às mudanças selecionadas. Apresente a mensagem completa, os caminhos, um resumo do diff e peça confirmação explícita antes do commit. Se a pessoa não aprovar, não faça o commit e informe que o conteúdo selecionado continua staged; não descarte nem desfaça alterações.
11. Após confirmação, confira novamente o diff staged e crie o commit local com a mensagem aprovada. Depois, verifique `git log -1` e `git status --short` e informe o hash, a mensagem e qualquer alteração que permaneceu sem commit.

### Planos compartilhados

1. Identifique um único plano `concluído` e leia-o integralmente. Se `sistemas` estiver vazio, pare e peça orientação. Resolva cada caminho em `sistemas` em relação à pasta de abertura registrada pelo local do plano, ou use o caminho absoluto informado. Confirme que cada sistema é a raiz de um repositório Git distinto; em caso de caminho inválido, duplicado, sistema sem Git ou erro de acesso, pare e peça orientação. Execute os comandos Git no repositório correspondente.
2. Confira a branch atual de cada sistema contra a branch registrada para ele. Se divergir ou estiver ausente, pare e peça orientação. Confira também os registros por sistema de alterações preexistentes e arquivos alterados; valide os caminhos do manifesto conforme o fluxo de um repositório. Um sistema explicitamente registrado sem arquivos alterados não precisa de manifesto não vazio; registro ausente ou ambíguo exige orientação. Planos e índice nunca entram no commit.
3. Para cada sistema, inspecione o status, os diffs staged e unstaged e o conteúdo de arquivos untracked. Selecione somente alterações atribuíveis ao plano, inclusive as claramente relacionadas fora do manifesto, seguindo as mesmas regras de separação, proteção de alterações alheias e tratamento de dúvidas do fluxo de um repositório. Se não houver alterações atribuíveis em um sistema, informe isso; não crie commit vazio.
4. Processe cada repositório separadamente: prepare apenas suas alterações selecionadas, revise o diff staged completo e apresente mensagem e arquivos. Peça confirmação explícita para cada commit e, depois da confirmação, confira novamente o diff staged antes de criar o commit. Aplique o formato Conventional Commits e as demais regras de mensagem do fluxo de um repositório. Acrescente `Refs` apenas quando a issue do plano estiver identificada sem ambiguidade como pertencente àquele repositório; não atribua a mesma issue a outros sistemas por suposição.
5. Após cada commit, verifique o hash e o status do respectivo repositório e registre o resultado por sistema em `Commits por sistema` antes de seguir para o próximo. Verifique a exclusão local antes de atualizar plano ou índice se estiverem em um repositório; se estiverem fora de qualquer repositório, não há exclusão Git a configurar. Se o registro falhar, pare e informe o commit já criado.
6. Se houver falha, recusa ou ambiguidade, pare e informe os commits já criados, o sistema pendente e o conteúdo que permanecer staged; não desfaça commits nem alterações. Ao retomar, confira os hashes já registrados contra o histórico dos repositórios e não repita esses commits; examine novamente o estado dos sistemas pendentes.

## Segurança e escopo

- Nunca escolha automaticamente um plano `planejado`, `aprovado`, `em execução`, `bloqueado` ou `abandonado`; apenas planos concluídos podem ser commitados.
- Nunca use `git add .`, `git add -A` sem caminhos, nem comandos que incluam todos os arquivos do repositório.
- Não altere, descarte, esconda (stash) ou desfaça alterações preexistentes. Se não for possível preparar apenas as mudanças selecionadas sem afetá-las, pare e consulte a pessoa usuária.
- Se a verificação falhar ou houver incerteza sobre os arquivos ou a mensagem, pare e consulte o usuário.
