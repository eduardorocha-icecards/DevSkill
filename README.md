# DevSkill

Skills reutilizáveis de desenvolvimento de software para o GitHub Copilot CLI.

## Skills disponíveis

| Skill | Objetivo |
| --- | --- |
| `planejamento` | Analisar uma mudança de software e elaborar um plano de implementação antes de editar. |
| `execucao` | Executar um plano de implementação aprovado e registrar seu progresso. |

Instale as skills para o GitHub Copilot CLI com o GitHub CLI:

```sh
gh skill install educroch/DevSkill planejamento --scope user
gh skill install educroch/DevSkill execucao --scope user
```

Para atualizar as skills instaladas, use `gh skill update`.
