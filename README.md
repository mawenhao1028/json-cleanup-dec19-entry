# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mawenhao1028/json-cleanup-dec19-entry/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mawenhao1028/json-cleanup-dec19-entry/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

`main.py` writes a small runner to `/output/entry.txt`. That runner is a
Node.js 22 program, standard library only. It reads a JSON array of objects
from stdin, keeps the first record for each `id`, sorts the survivors by
ascending numeric `id` (negatives handled numerically), and prints the
resulting JSON array to stdout with every field preserved. Duplicate ids may
carry different data; empty arrays are allowed. The sorting and
deduplication happen through a single `Map` keyed by `id`, so the first
inserted record wins and the surviving values are ordered with a plain
numeric comparator.

## Run it

```sh
# Generate the Node.js solution into /output/entry.txt
python3 main.py

# Feed it a JSON array on stdin
echo '[{"id":5,"a":1},{"id":-3,"b":2},{"id":5,"a":9}]' | node /output/entry.txt
# -> [{"id":-3,"b":2},{"id":5,"a":1}]
```

---

Submitted to [make.fun](https://make.fun) · referral code `k3mzcbjk`
