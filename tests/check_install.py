"""Install each skill in a fresh project and verify its standalone files."""

import argparse
import filecmp
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"career-guide-book", "local-opportunity-directory"}


def run(cli, project, *args):
    return subprocess.check_output(
        [cli, "add", str(ROOT), *args], cwd=project, text=True,
        env={**os.environ, "DISABLE_TELEMETRY": "1"},
    )


def check_install(cli, folder):
    listing = run(cli, folder, "--list")
    for name in sorted(SKILLS):
        assert name in listing, f"Discovery missed {name}"
        project = folder / name
        project.mkdir()
        run(cli, project, "--skill", name, "--agent", "codex", "--copy", "--yes")
        installed = project / ".agents" / "skills" / name
        assert {p.name for p in installed.parent.iterdir()} == {name}
        for skill in (installed, ROOT / "skills" / name):
            assert (skill / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes()
            starter, = (skill / "assets").glob("*.html")
            assert starter.stat().st_size > 0
            for doc in [skill / "SKILL.md", *(skill / "references").glob("*.md")]:
                for target in re.findall(r"\]\(([^)]*)\)", doc.read_text()):
                    if "://" not in target and not target.startswith("#"):
                        path = (doc.parent / target.split("#")[0]).resolve()
                        assert path.is_relative_to(skill.resolve()) and path.is_file(), (doc, target)
        for source in (ROOT / "skills" / name).rglob("*"):
            if source.is_file():
                assert filecmp.cmp(source, installed / source.relative_to(ROOT / "skills" / name), shallow=False)
        print(f"{name}: standalone copy, references and license verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="skills", help="Installed skills CLI executable")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="career-install-") as temporary:
        check_install(args.cli, Path(temporary))
