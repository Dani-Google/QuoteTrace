"""Run manually via Actions on the default branch."""

import json
import subprocess
from pathlib import Path


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


existing = json.loads(
    gh("issue", "list", "--state", "all", "--limit", "1000", "--json", "title")
)
titles = {item["title"] for item in existing}
tasks = Path("START_HERE.md").read_text(encoding="utf-8").split("\n## ")[1:]
for task in tasks:
    title, body = task.strip().split("\n", 1)
    if title not in titles:
        label = "good first issue" if title.startswith("Beginner") else "help wanted"
        print(
            gh(
                "issue",
                "create",
                "--title",
                title,
                "--label",
                label,
                "--body",
                body.strip()
                + "\n\nSee [the contribution guide](https://github.com/Wareeday/QuoteTrace/blob/main/CONTRIBUTING.md). GitHub runs the tests on your PR.",
            )
        )
