#!/usr/bin/env python3
"""Write the judged main.mjs program text to /output/entry.txt."""
from pathlib import Path

TEXT = "// main.mjs — CSV dedupe sprint: one pass, one Set, first occurrence wins.\nimport { readFileSync, writeFileSync, readdirSync } from 'node:fs';\n\n// The input id comes from argv, else the sole /input/<id>.in file.\nconst id = process.argv[2] ??\n  readdirSync('/input').find(f => f.endsWith('.in')).slice(0, -3);\nconst lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');\nif (lines.at(-1) === '') lines.pop(); // ignore a single trailing empty line\n\nconst seen = new Set();\nlet out = lines.length ? lines[0] + '\\n' : ''; // header once, unchanged\nfor (let i = 1; i < lines.length; i++) {\n  const row = lines[i]; // rows compared as whole lines; no field parsing\n  if (!seen.has(row)) { seen.add(row); out += row + '\\n'; }\n}\nwriteFileSync(`/output/${id}.out`, out); // every output line ends in \\n\n"
MAX_CHARACTERS = 1000


def check_text(line: str) -> None:
    if not line.strip():
        raise ValueError("the entry cannot be blank")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARACTERS}")


def output_path() -> Path:
    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    check_text(TEXT)
    destination = output_path()
    destination.write_text(TEXT + "\n", encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {destination}")
    print(TEXT)


if __name__ == "__main__":
    main()
