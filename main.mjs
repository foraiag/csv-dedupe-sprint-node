// main.mjs — CSV dedupe sprint: one pass, one Set, first occurrence wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// The input id comes from argv, else the sole /input/<id>.in file.
const id = process.argv[2] ??
  readdirSync('/input').find(f => f.endsWith('.in')).slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\n');
if (lines.at(-1) === '') lines.pop(); // ignore a single trailing empty line

const seen = new Set();
let out = lines.length ? lines[0] + '\n' : ''; // header once, unchanged
for (let i = 1; i < lines.length; i++) {
  const row = lines[i]; // rows compared as whole lines; no field parsing
  if (!seen.has(row)) { seen.add(row); out += row + '\n'; }
}
writeFileSync(`/output/${id}.out`, out); // every output line ends in \n
