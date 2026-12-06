---
name: commit
description: Cria um commit local Conventional Commits em pt-BR com as alterações de um plano concluído. Use quando o usuário pedir para preparar ou fazer commit das mudanças implementadas por uma execução.
license: MIT
---

# Commit

Crie um commit local apenas para os arquivos gerados pela execução do plano correspondente. Nunca faça push, amend, rebase, reset ou force-push.

## Fluxo de trabalho

1. Confirme a raiz do repositório, leia `.devskill/plans/index.md` e identifique o plano da execução que o usuário quer registrar. Se não houver correspondência única, peça esclarecimento.
2. Leia o plano completo. Só prossiga se `status` for `concluído` e se `Arquivos alterados durante execução` contiver caminhos explícitos. Não use o próprio plano, o índice ou outros arquivos de `.devskill/plans/` como conteúdo do commit.
3. Confira a branch atual e compare com a branch registrada no plano, quando houver. Se forem diferentes, explique a divergência e pergunte como proceder.
4. Valide os caminhos listados: devem ser relativos à raiz do repositório, sem `..`, sem caminhos absolutos e sem duplicatas. Confirme que cada caminho existe ou representa uma exclusão rastreada e que há mudanças correspondentes no diff. Se o manifesto estiver ausente, vazio, inválido ou desatualizado, não tente adivinhar arquivos; peça orientação.
5. Compare `Arquivos alterados durante execução` com `Alterações preexistentes antes da execução`. Se algum caminho estiver em ambas as listas, não prossiga: peça orientação, pois o manifesto não distingue o que já existia do que foi produzido pela execução. Inspecione também `git status --short --untracked-files=all` e os diffs staged, unstaged e untracked. Se já houver qualquer arquivo staged fora da lista do plano, pare e peça orientação; não o inclua nem o remova do index. Deixe intactas alterações unstaged ou untracked fora da lista. Se não for possível distinguir o trabalho da execução de alterações posteriores, pare e pergunte.
6. Revise as alterações dos caminhos listados e confirme que correspondem ao objetivo do plano. Se encontrar alterações fora do escopo, dados sensíveis, arquivos inesperados ou conteúdo que não possa atribuir com segurança à execução, não faça commit e explique o problema.
7. Determine o tipo Conventional Commits que melhor descreve a mudança, usando o diff e o objetivo, não apenas o nome do plano. Use o formato `tipo(escopo-opcional): descrição em pt-BR`. Mantenha os tipos convencionais, como `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore` e `revert`; escreva a descrição em português brasileiro, curta e no imperativo. Use escopo apenas quando ajudar a identificar a área alterada.
8. Se o cabeçalho `issue` do plano tiver um número válido, acrescente ao final da mensagem, em uma linha separada, `Refs: #<número>`. Se não houver issue, não invente nem acrescente trailer.
9. Apresente a mensagem completa proposta, os caminhos que serão incluídos e um resumo do diff desses caminhos. Peça confirmação explícita antes de fazer o commit. Não interprete o pedido inicial de usar esta skill como aprovação automática da mensagem ou do commit.
10. Somente após confirmação, adicione ao index exclusivamente os caminhos listados usando `git add -A -- <caminhos>`. Revise novamente `git diff --cached --name-only`, `git diff --cached --check` e `git diff --cached --stat`. Se algum caminho staged estiver fora do manifesto, ou o conteúdo staged não corresponder ao que foi apresentado, não execute o commit; informe o estado sem desfazer alterações.
11. Com o conteúdo ainda correspondente ao que foi confirmado, crie o commit local com a mensagem aprovada. Depois, verifique `git log -1` e `git status --short` e informe o hash, a mensagem e qualquer alteração que permaneceu sem commit.

## Segurança e escopo

- Nunca escolha automaticamente um plano `planejado`, `aprovado`, `em execução`, `bloqueado` ou `abandonado`; apenas planos concluídos podem ser commitados.
- Nunca use `git add .`, `git add -A` sem caminhos, nem comandos que incluam todos os arquivos do repositório.
- Não altere, descarte, esconda (stash) ou desfaça arquivos staged ou unstaged.
- Se a verificação falhar ou houver incerteza sobre os arquivos ou a mensagem, pare e consulte o usuário.
