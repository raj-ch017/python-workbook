"""Refresh the progress table in README.md by counting the solution files.

Run from anywhere inside the repo after adding a solution:
    python3 tools/update_progress.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- progress:start -->", "<!-- progress:end -->"
BAR_WIDTH = 20

# Files that exist but don't solve the exercise yet. Remove a number once done.
UNFINISHED = {130}

# Folder, title, first and last exercise (first edition numbering)
CHAPTERS = [
    ("ch01_introduction", "Introduction to Programming", 1, 33),
    ("ch02_if_statements", "If Statements", 34, 60),
    ("ch03_loops", "Loops", 61, 80),
    ("ch04_functions", "Functions", 81, 103),
    ("ch05_lists", "Lists", 104, 127),
    ("ch06_dictionaries", "Dictionaries", 128, 140),
    ("ch07_files_exceptions", "Files and Exceptions", 141, 163),
    ("ch08_recursion", "Recursion", 164, 174),
]


def bar(done, total):
    filled = done * BAR_WIDTH // total
    if done and not filled:
        filled = 1
    return "`" + "█" * filled + "░" * (BAR_WIDTH - filled) + "`"


def solved_in(folder):
    names = (f.name for f in (ROOT / "solutions" / folder).glob("ex*.py"))
    return {int(re.match(r"ex(\d+)", name).group(1)) for name in names} - UNFINISHED


def build():
    rows, remaining = [], []
    all_done = all_total = 0
    for number, (folder, title, first, last) in enumerate(CHAPTERS, 1):
        exercises = range(first, last + 1)
        solved = solved_in(folder)
        left = [e for e in exercises if e not in solved]
        total, done = len(exercises), len(exercises) - len(left)
        all_done += done
        all_total += total
        status = "✅ done" if not left else f"{len(left)} left"
        rows.append(f"| {number} | [{title}](solutions/{folder}) | "
                    f"{bar(done, total)} | {done} / {total} | {status} |")
        if left:
            remaining.append(f"- **{title}:** {', '.join(map(str, left))}")

    percent = all_done * 100 // all_total
    lines = [
        f"**{all_done} of {all_total} exercises solved ({percent}%)**", "",
        "| # | Chapter | Progress | Solved | Status |",
        "|--:|---|---|--:|---|",
        *rows,
    ]
    if remaining:
        lines += ["", "<details>", "<summary>Exercises still to do</summary>", "",
                  *remaining, "", "</details>"]
    return "\n".join(lines)


def main():
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit(f"README.md needs the {START} and {END} markers.")
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    README.write_text(f"{before}{START}\n{build()}\n{END}{after}", encoding="utf-8")
    print("README.md updated.")


if __name__ == "__main__":
    main()
