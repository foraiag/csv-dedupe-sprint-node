// CSV dedupe sprint: one Set, one pass, first occurrence of each row wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// Input id: argv when given, otherwise the only /input/<id>.in file.
const id = process.argv[2] ??
  readdirSync('/input').find(name => name.endsWith('.in')).slice(0, -3);

const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\n');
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
writeFileSync(`/output/${id}.out`, kept.length ? kept.join('\n') + '\n' : '');
