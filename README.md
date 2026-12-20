# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/foraiag/csv-dedupe-sprint-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/foraiag/csv-dedupe-sprint-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Competition: https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

A judged text entry: the program below is written to `/output/entry.txt` (801 of 1000 characters) for the house judge, which weighs correctness first, then speed and leanness, then clarity.

## The entry (main.mjs)

```js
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
```

## Why it is fast and correct

One pass over the lines, one `Set` lookup per row, no CSV field parsing (rows compare as whole lines), no intermediate arrays. The header is emitted once unchanged and never enters the set, exact duplicate data rows drop out keeping first occurrence and original order, a single trailing empty line is ignored, and every output line ends in a newline.

## Running it

```bash
python3 main.py   # writes the judged entry.txt
node main.mjs <id>  # the dedupe program itself: /input/<id>.in -> /output/<id>.out
```

