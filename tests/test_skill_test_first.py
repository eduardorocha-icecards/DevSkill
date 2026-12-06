import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLANNING_SKILL = ROOT / "skills" / "planejamento" / "SKILL.md"
EXECUTION_SKILL = ROOT / "skills" / "execucao" / "SKILL.md"
PLANNING_TEMPLATE = ROOT / "skills" / "planejamento" / "references" / "modelo-plano.md"
README = ROOT / "README.md"


class SkillTestFirstTests(unittest.TestCase):
    def setUp(self):
        self.planning = PLANNING_SKILL.read_text(encoding="utf-8")
        self.execution = EXECUTION_SKILL.read_text(encoding="utf-8")
        self.template = PLANNING_TEMPLATE.read_text(encoding="utf-8")
        self.readme = README.read_text(encoding="utf-8")

    def test_default_planning_does_not_require_tests(self):
        default_flow = self.planning.split("## Modo `--com-testes`", 1)[0]
        self.assertIn("Sem esse parâmetro, mantenha o fluxo padrão sem exigir testes", default_flow)
        self.assertIn("modo não é ativado automaticamente", default_flow)

    def test_explicit_flag_enables_test_first_mode(self):
        self.assertIn("Use este modo somente quando o pedido incluir explicitamente `--com-testes`", self.planning)
        self.assertIn("`Modo de execução: teste-primeiro`", self.planning)
        self.assertIn("testes de regressão existentes", self.planning.lower())
        self.assertIn("novos testes automatizados", self.planning.lower())
        self.assertIn("testes de integração", self.planning.lower())

    def test_template_keeps_mode_optional(self):
        self.assertIn("Modo de execução:", self.template)
        self.assertIn("omitido no plano padrão", self.template)
        self.assertIn("--com-testes", self.template)

    def test_execution_stops_before_implementation(self):
        test_first = self.execution.split("## Fluxo teste-primeiro", 1)[1]
        self.assertIn("Não prossiga para implementação enquanto houver tarefas de teste pendentes", test_first)
        self.assertIn("Pare antes de alterar a implementação", test_first)
        self.assertIn("mesma janela de contexto", test_first)
        self.assertIn("contexto novo", test_first)
        self.assertIn("subagente", test_first)

    def test_execution_only_uses_test_first_for_explicit_plan_mode(self):
        test_first = self.execution.split("## Fluxo teste-primeiro", 1)[1]
        self.assertIn("`Modo de execução: teste-primeiro`", test_first)
        self.assertIn("sem exigir tarefas separadas de testes", test_first)

    def test_readme_documents_flag_and_default(self):
        self.assertIn("/planejamento --com-testes", self.readme)
        self.assertIn("mesma janela", self.readme)
        self.assertIn("contexto novo", self.readme)
        self.assertIn("subagente", self.readme)
        self.assertIn("planejamento padrão continua sem exigência de testes", self.readme)


if __name__ == "__main__":
    unittest.main()
