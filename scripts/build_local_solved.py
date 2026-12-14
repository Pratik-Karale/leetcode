#!/usr/bin/env python3
"""Build local-solved/ from LeetSync problem folders.

Each accepted problem directory contains README.md (the statement) and one
solution file. This script copies every accepted solution into a single flat
folder, with the problem statement as a comment header above the code.

Usage:
    python3 scripts/build_local_solved.py
"""

from __future__ import annotations

import html
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "local-solved"

SOLUTION_SUFFIXES = {
    ".py": ("#", "Python"),
    ".cpp": ("//", "C++"),
    ".java": ("//", "Java"),
    ".js": ("//", "JavaScript"),
    ".ts": ("//", "TypeScript"),
    ".go": ("//", "Go"),
    ".rs": ("//", "Rust"),
    ".c": ("//", "C"),
    ".cs": ("//", "C#"),
    ".kt": ("//", "Kotlin"),
    ".swift": ("//", "Swift"),
}

TITLE_RE = re.compile(r"<h2><a href=\"([^\"]+)\">([^<]+)</a></h2>")
DIFFICULTY_RE = re.compile(r"alt='Difficulty: ([^']+)'")


class StatementParser(HTMLParser):
    """Convert the LeetCode statement HTML into plain-text blocks."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[str] = []
        self._buf: list[str] = []
        self._in_pre = False
        self._list: list[str] = []
        self._ol_count = 0
        self._sup: list[str] | None = None

    # -- helpers ---------------------------------------------------------
    def _text(self) -> str:
        raw = "".join(self._buf)
        self._buf.clear()
        if self._in_pre:
            return raw
        return re.sub(r"\s+", " ", raw.replace("\xa0", " ")).strip()

    def _flush(self) -> None:
        text = self._text()
        if text:
            self.blocks.append(text)

    # -- parser hooks ----------------------------------------------------
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "pre":
            self._flush()
            self._in_pre = True
        elif tag == "p":
            self._flush()
        elif tag in ("ul", "ol"):
            self._flush()
            self._list.append(tag)
            self._ol_count = 0
        elif tag == "li":
            self._flush()
            if self._list and self._list[-1] == "ol":
                self._ol_count += 1
                self._buf.append(f"{self._ol_count}. ")
            else:
                self._buf.append("- ")
        elif tag == "br":
            self._buf.append("\n")
        elif tag == "code" and not self._in_pre:
            self._buf.append("`")
        elif tag == "sup":
            self._sup = []
        elif tag in ("strong", "em", "b", "i") and self._in_pre:
            pass  # examples use <strong> only for labels
        elif tag == "img":
            pass

    def handle_endtag(self, tag: str) -> None:
        if tag == "pre":
            self._flush()
            self._in_pre = False
        elif tag == "p":
            self._flush()
        elif tag in ("ul", "ol"):
            self._flush()
            if self._list:
                self._list.pop()
        elif tag == "li":
            self._flush()
        elif tag == "code" and not self._in_pre:
            self._buf.append("`")
        elif tag == "sup" and self._sup is not None:
            text = "".join(self._sup)
            self._sup = None
            if text in ("th", "st", "nd", "rd"):
                previous = "".join(self._buf).rstrip()
                if previous and previous[-1].isalpha():
                    self._buf.append("-")
                self._buf.append(text)
            else:
                self._buf.append("^" + text)

    def handle_data(self, data: str) -> None:
        if self._sup is not None:
            self._sup.append(data)
        else:
            self._buf.append(data)

    def result(self) -> list[str]:
        self._flush()
        cleaned: list[str] = []
        for block in self.blocks:
            lines = [line.rstrip() for line in block.splitlines()]
            block = "\n".join(lines).strip("\n")
            if not block:
                continue
            is_item = block.startswith("- ") or re.match(r"^\d+\. ", block)
            if is_item and cleaned and (
                cleaned[-1].startswith("- ") or re.match(r"^\d+\. ", cleaned[-1])
            ):
                cleaned[-1] += "\n" + block
            else:
                cleaned.append(block)
        return cleaned


def comment_block(lines: list[str], prefix: str) -> str:
    out = []
    for line in lines:
        out.append(f"{prefix} {line}".rstrip() if line else prefix)
    return "\n".join(out)


def build_problem(problem_dir: Path) -> tuple[str, str, str, str, str] | None:
    readme = problem_dir / "README.md"
    if not readme.exists():
        return None

    page = readme.read_text(encoding="utf-8", errors="replace")
    title_match = TITLE_RE.search(page)
    if not title_match:
        return None
    url, title = title_match.group(1), html.unescape(title_match.group(2))
    difficulty_match = DIFFICULTY_RE.search(page)
    difficulty = difficulty_match.group(1) if difficulty_match else "Unknown"

    solutions = [
        p for p in problem_dir.iterdir() if p.suffix.lower() in SOLUTION_SUFFIXES
    ]
    if not solutions:
        return None
    solution = sorted(solutions, key=lambda p: p.suffix.lower())[0]
    prefix, language = SOLUTION_SUFFIXES[solution.suffix.lower()]

    body = page.split("<hr>", 1)[1] if "<hr>" in page else page
    parser = StatementParser()
    parser.feed(body)
    blocks = parser.result()

    header = [
        f"{problem_dir.name.split('-', 1)[0]}. {title}",
        f"Difficulty: {difficulty}",
        f"Link: {url}",
        "",
        "-" * 70,
        "",
    ]
    statement: list[str] = []
    for i, block in enumerate(blocks):
        if i:
            statement.append("")
        statement.extend(block.splitlines())
    statement.append("")
    statement.append("-" * 70)
    statement.append("Solution")
    statement.append("-" * 70)

    code = solution.read_text(encoding="utf-8", errors="replace").rstrip() + "\n"
    content = comment_block(header + statement, prefix) + "\n\n" + code

    number = int(problem_dir.name.split("-", 1)[0])
    slug = problem_dir.name.split("-", 1)[1]
    filename = f"{number:04d}-{slug}{solution.suffix.lower()}"
    return filename, title, difficulty, language, content


def main() -> None:
    OUT.mkdir(exist_ok=True)
    rows = []
    for problem_dir in sorted(ROOT.iterdir(), key=lambda p: p.name):
        if not problem_dir.is_dir() or not re.match(r"^\d+-", problem_dir.name):
            continue
        built = build_problem(problem_dir)
        if built is None:
            continue
        filename, title, difficulty, language, content = built
        (OUT / filename).write_text(content, encoding="utf-8")
        number = int(problem_dir.name.split("-", 1)[0])
        rows.append((number, title, difficulty, language, filename))

    rows.sort()
    index = [
        "# local-solved",
        "",
        "Accepted LeetCode solutions, one file per problem. The problem statement",
        "is kept as a comment header above the solution.",
        "",
        "Generated by `scripts/build_local_solved.py`. Run it after LeetSync adds",
        "a newly accepted solution, then commit the changed files:",
        "",
        "```bash",
        "python3 scripts/build_local_solved.py",
        "git add local-solved",
        'git commit -m "Archive accepted solutions"',
        "git push",
        "```",
        "",
        f"{len(rows)} solved problems.",
        "",
        "| # | Problem | Difficulty | Language | File |",
        "|---:|---|---|---|---|",
    ]
    for number, title, difficulty, language, filename in rows:
        index.append(
            f"| {number} | {title} | {difficulty} | {language} | [{filename}]({filename}) |"
        )
    (OUT / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")

    print(f"Wrote {len(rows)} solutions to {OUT}")


if __name__ == "__main__":
    main()
