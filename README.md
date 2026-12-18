# DevSkill

Skills reutilizáveis de desenvolvimento de software para o GitHub Copilot CLI e o OpenCode.

## Skills disponíveis

| Skill | Objetivo |
| --- | --- |
| `planejamento` | Analisar uma mudança de software e elaborar um plano de implementação antes de editar. |
| `execucao` | Executar um plano de implementação aprovado e registrar seu progresso. |
| `commit` | Criar commits Conventional Commits em pt-BR para as alterações de um plano concluído. |

### Planos locais e múltiplos sistemas

Em um repositório Git, os planos ficam em `.devskill/plans/` na raiz e são excluídos localmente do controle de versão. Fora de um repositório, ficam em `.devskill/plans/` na pasta em que o agente foi aberto. São arquivos locais, não sincronizados; em um repositório, `git clean -fdX` pode removê-los.

Um plano compartilhado identifica os caminhos dos sistemas envolvidos. A execução exige que cada sistema seja um repositório Git, registra suas alterações e branches separadamente e pede a escolha de branch em cada um. A skill `commit` revisa e confirma um commit por repositório; uma interrupção não desfaz commits anteriores.

Planos sem issue usam `AAAA-MM-DD-001-<slug-curto>`, com sequência independente por dia e diretório, iniciada em `001`. Planos com issue mantêm `issue-<número>`; planos antigos continuam válidos.

### Planejamento com testes

Use `/planejamento --com-testes` quando a tarefa exigir uma fase teste-primeiro. Nesse modo, o plano separa testes de regressão, testes automatizados novos e testes de integração da implementação. Antes de implementar, a execução para os testes serem validados e o usuário pode escolher continuar na mesma janela, iniciar um contexto novo ou delegar a implementação a um subagente.

O planejamento padrão continua sem exigência de testes.

## Instalação

As skills seguem o formato Agent Skills, então o mesmo pacote e a mesma release atendem ao GitHub Copilot CLI e ao OpenCode.

### GitHub Copilot CLI

```sh
gh skill install educroch/DevSkill --all --scope user
```

### OpenCode

```sh
gh skill install educroch/DevSkill --all --scope user --agent opencode
```

O `--agent opencode` instala em `~/.config/opencode/skills`, de onde o OpenCode descobre as skills automaticamente. Para atualizar as skills instaladas, use `gh skill update`.

### Como invocar cada skill

| Skill | GitHub Copilot CLI | OpenCode |
| --- | --- | --- |
| `planejamento` | `/planejamento` e `/planejamento --com-testes` | `@planejamento` e `@planejamento --com-testes` |
| `execucao` | `/execucao` | `@execucao` |
| `commit` | `/commit` | `@commit` |

No OpenCode, skills não viram comandos slash: cada skill é carregada pelo ID do diretório e pode ser invocada por menção (`@planejamento`) ou selecionada pelo agente a partir do `description`. No Copilot CLI, os comandos slash continuam iguais.

Ao retomar um plano em contexto novo, use `new_context` no Copilot CLI e `/new` no OpenCode. Para delegar a implementação, use o subagente do Copilot CLI ou a ferramenta `subagent` do OpenCode.

O skill `planejamento` grava o plano em `.devskill/plans/`. No OpenCode, isso exige o agent `build`, porque o agent `plan` só edita arquivos em `~/.opencode/plan`.

Para editar as skills neste repositório com o OpenCode, o arquivo `.opencode/opencode.jsonc` já carrega `./skills` como fonte local.

## Validação e releases

Pull requests para `main` validam os metadados das skills com `gh skill publish --dry-run`, executam os testes do cálculo de versão e analisam os workflows com `actionlint` e `zizmor`. O check agregado `required-checks` só passa quando todos esses jobs passam.

Após o merge de um PR em `main`, o workflow identifica o PR associado ao commit e usa o nome da branch de origem para decidir se publica uma release. Para isso, use exatamente o prefixo em minúsculas seguido por um nome não vazio:

| Padrão da branch | Exemplo | Incremento | Próxima versão a partir de `v0.1.0` |
| --- | --- | --- | --- |
| `feat/<nome>` | `feat/add-new-skill` | Incrementa minor e zera patch | `v0.2.0` |
| `fix/<nome>` | `fix/skill-metadata` | Incrementa patch | `v0.1.1` |
| Outros prefixos (ou `feat/` / `fix/` sem nome) | `docs/readme` | Não publica release | — |

O arquivo `MAJOR_VERSION` define o major usado nas próximas versões. Ele começa em `0`; ao alterá-lo, o minor e o patch partem de zero antes de aplicar o incremento da branch. A publicação usa o commit mesclado, não substitui tags existentes e tenta novamente quando há concorrência; falhas não resolvidas permanecem visíveis para reexecução.

`gh skill publish --dry-run` valida a estrutura e os metadados das skills. `actionlint` e `zizmor` analisam os workflows do GitHub Actions, mas não auditam semanticamente as instruções Markdown das skills; essa revisão continua sendo humana.
