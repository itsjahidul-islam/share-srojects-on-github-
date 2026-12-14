# Repo health checker (CodeWithJahid)
from pathlib import Path

def check_repo(folder):
    root = Path(folder)
    readme = (root / "README.md").read_text() if (root / "README.md").exists() else ""
    checks = [
        ("README.md exists",            bool(readme)),
        ("README has a how-to-run part", "how to run" in readme.lower()),
        ("README has example output",    "output" in readme.lower()),
        ("README has a code block",      "```" in readme),
        (".gitignore exists",           (root / ".gitignore").exists()),
        ("requirements.txt exists",     (root / "requirements.txt").exists()),
        (".env is ignored",             ".env" in (root / ".gitignore").read_text()),
        ("has a license file",          (root / "LICENSE").exists()),
    ]
    score = sum(ok for _, ok in checks)
    for name, ok in checks:
        print(("PASS" if ok else "FAIL"), name)
    print(f"Score: {score}/{len(checks)}")

check_repo("demo_repo")
