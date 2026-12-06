#!/usr/bin/env python3
import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable


VERSION_TAG = re.compile(r"^v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")
MAJOR_VERSION = re.compile(r"^(0|[1-9][0-9]*)$")
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def read_major_version(path: Path) -> int:
    value = path.read_text(encoding="utf-8").strip()
    if not MAJOR_VERSION.fullmatch(value):
        raise ValueError(f"{path} deve conter um inteiro não negativo sem zeros à esquerda")
    return int(value)


def next_version(branch: str, tags: Iterable[str], major: int) -> str | None:
    if major < 0:
        raise ValueError("major deve ser um inteiro não negativo")

    if branch.startswith("feat/") and branch.removeprefix("feat/"):
        increment = "minor"
    elif branch.startswith("fix/") and branch.removeprefix("fix/"):
        increment = "patch"
    else:
        return None

    versions = []
    for tag in tags:
        match = VERSION_TAG.fullmatch(tag)
        if match:
            version = tuple(map(int, match.groups()))
            if version[0] == major:
                versions.append(version)

    if versions:
        current_major, current_minor, current_patch = max(versions)
    else:
        current_major, current_minor, current_patch = major, 0, 0

    if increment == "minor":
        current_minor += 1
        current_patch = 0
    else:
        current_patch += 1

    return f"v{current_major}.{current_minor}.{current_patch}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Calcula a próxima versão elegível para release.")
    parser.add_argument("branch", help="branch de origem do pull request mesclado")
    args = parser.parse_args()

    try:
        major = read_major_version(REPOSITORY_ROOT / "MAJOR_VERSION")
        result = subprocess.run(
            ["git", "tag", "--list"],
            cwd=REPOSITORY_ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError, ValueError) as error:
        print(f"Erro ao calcular a versão: {error}", file=sys.stderr)
        return 2

    version = next_version(args.branch, result.stdout.splitlines(), major)
    if version is None:
        print(f"Branch sem prefixo de release elegível: {args.branch}", file=sys.stderr)
        return 3

    print(version)
    return 0


if __name__ == "__main__":
    sys.exit(main())
