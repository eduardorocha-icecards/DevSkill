import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
README = ROOT / "README.md"
OPENCODE_CONFIG = ROOT / ".opencode" / "opencode.jsonc"

PORTABLE_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def read_frontmatter(skill_dir: Path) -> dict[str, str]:
    """Lê o YAML simples do cabeçalho das skills sem depender de bibliotecas externas."""
    lines = (skill_dir / "SKILL.md").read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip().strip('"')
    return fields


def skill_dirs() -> list[Path]:
    return sorted(path for path in SKILLS_DIR.iterdir() if (path / "SKILL.md").is_file())


def read_skill(name: str) -> str:
    return (SKILLS_DIR / name / "SKILL.md").read_text(encoding="utf-8")


class SkillPortabilityTests(unittest.TestCase):
    def test_every_skill_matches_the_agent_skills_layout(self):
        found = skill_dirs()
        self.assertTrue(found)
        for skill_dir in found:
            self.assertTrue(
                (skill_dir / "SKILL.md").is_file(),
                f"{skill_dir} não contém SKILL.md",
            )

    def test_frontmatter_name_matches_directory(self):
        for skill_dir in skill_dirs():
            fields = read_frontmatter(skill_dir)
            self.assertEqual(fields.get("name"), skill_dir.name)
            self.assertRegex(skill_dir.name, PORTABLE_NAME)

    def test_description_is_present_and_within_spec_limit(self):
        for skill_dir in skill_dirs():
            description = read_frontmatter(skill_dir).get("description", "")
            self.assertTrue(description, f"{skill_dir.name} sem description")
            self.assertLessEqual(len(description), 1024, f"{skill_dir.name} com description longa")

    def test_execution_skill_documents_each_agent(self):
        execution = read_skill("execucao")
        self.assertIn("new_context", execution)
        self.assertIn("`/new`", execution)
        self.assertIn("`/execucao`", execution)
        self.assertIn("`@execucao`", execution)
        self.assertIn("`subagent`", execution)

    def test_commit_skill_avoids_interactive_staging(self):
        commit = read_skill("commit")
        self.assertIn("git apply --cached", commit)
        self.assertIn("terminal interativo", commit)

    def test_readme_documents_both_agents(self):
        readme = README.read_text(encoding="utf-8")
        self.assertIn("--agent opencode", readme)
        self.assertIn("@planejamento --com-testes", readme)
        self.assertIn("@execucao", readme)
        self.assertIn("@commit", readme)

    def test_opencode_config_loads_repository_skills(self):
        self.assertTrue(OPENCODE_CONFIG.is_file())
        self.assertIn('"./skills"', OPENCODE_CONFIG.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
