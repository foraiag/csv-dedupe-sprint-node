#!/usr/bin/env python3
"""Write the judged Node dedupe program to the harness entry file."""

from pathlib import Path

PROGRAM = """// CSV dedupe sprint: one Set, one pass, first occurrence of each row wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// Input id: argv when given, otherwise the only /input/<id>.in file.
const id = process.argv[2] ??
  readdirSync('/input').find(name => name.endsWith('.in')).slice(0, -3);

const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop();

const seen = new Set();
const kept = lines.length ? [lines[0]] : [];
for (let i = 1; i < lines.length; i++) {
  const row = lines[i];
  if (!seen.has(row)) {
    seen.add(row);
    kept.push(row);
  }
}
writeFileSync(`/output/${id}.out`, kept.length ? kept.join('\\n') + '\\n' : '');
"""
LIMIT = 1000


def validate(program: str) -> str:
    if not program.strip():
        raise ValueError("program must not be blank")
    if len(program) > LIMIT:
        raise ValueError(f"{len(program)} characters exceeds the {LIMIT} limit")
    if "new Set()" not in program:
        raise ValueError("dedupe set missing")
    if "kept.join" not in program:
        raise ValueError("output join missing")
    return program


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    program = validate(PROGRAM)
    target = destination()
    target.write_text(program, encoding="utf-8")
    print(f"wrote {len(program)} characters to {target}")


if __name__ == "__main__":
    main()
