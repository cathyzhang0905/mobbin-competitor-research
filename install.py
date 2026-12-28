"""Install the bundled skill into one project. No network or global configuration."""
from pathlib import Path
from argparse import ArgumentParser
import shutil
import sys

NAME = "mobbin-competitor-research"
SOURCE = Path(__file__).resolve().parent / NAME
PATHS = {
    "codex": ".agents/skills",
    "claude-code": ".claude/skills",
    "cursor": ".cursor/skills",
    "copilot": ".github/skills",
    "kimi": ".agents/skills",
    "opencode": ".opencode/skills",
    "qwen": ".qwen/skills",
    "antigravity": ".agents/skills",
    "kiro": ".kiro/skills",
}
FILES = (
    "SKILL.md", "SKILL.en.md",
    "references/mobbin.md", "references/mobbin.en.md",
    "references/report.md", "references/report.en.md",
    "references/research.md", "references/research.en.md",
    "references/interaction.md", "references/interaction.en.md",
    "references/quality.md", "references/quality.en.md",
    "scripts/report.py", "scripts/evidence.py", "scripts/layout.py",
    "templates/layout.css", "templates/reading.css", "templates/viewer.js",
)


def install(tool, project):
    root = Path(project).expanduser().resolve(strict=True)
    if not root.is_dir() or root == SOURCE or SOURCE in root.parents:
        raise ValueError("请选择已有的项目目录 / Choose an existing project directory")
    dest = root / PATHS[tool] / NAME
    for parent in (dest, dest.parent, dest.parent.parent):
        if parent.is_symlink():
            raise ValueError(f"拒绝写入符号链接 / Symlink not allowed: {parent}")
    for file in FILES:
        src = SOURCE / file
        if not src.is_file() or src.resolve() != src:
            raise ValueError(f"缺少原始文件 / Invalid source: {file}")
    if dest.exists():
        if all((dest / f).is_file() and (dest / f).resolve() == dest / f
               and (dest / f).read_bytes() == (SOURCE / f).read_bytes() for f in FILES):
            return dest
        raise FileExistsError(f"已有不同版本，未覆盖 / Existing copy left unchanged: {dest}")
    dest.mkdir(parents=True, exist_ok=False)
    try:
        for file in FILES:
            (dest / file).parent.mkdir(exist_ok=True)
            shutil.copyfile(SOURCE / file, dest / file)
    except Exception:
        shutil.rmtree(dest)
        raise
    return dest


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("tool", choices=PATHS)
    cli.add_argument("--project", required=True, help="Existing project root")
    args = cli.parse_args()
    try:
        path = install(args.tool, args.project)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    print("已就绪 / Ready:", path / "SKILL.md")
    if sys.version_info < (3, 10):
        print("生成报告需要 / Reports require Python 3.10+")
    if not shutil.which("ffmpeg"):
        from importlib.util import find_spec
        if not find_spec("PIL"):
            print("导入图片需要 / Screenshot import needs ffmpeg or Pillow")
