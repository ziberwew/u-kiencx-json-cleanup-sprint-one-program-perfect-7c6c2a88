# JSON Cleanup Sprint

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ziberwew/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard)
[![make.fun reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ziberwew/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry program (Node.js 22, standard library only) that reads a JSON array of
records from stdin, keeps the first record for each `id`, sorts the survivors
by numeric `id` ascending, and writes the resulting JSON array to stdout with
all fields preserved.

A single pass with a `Map` keeps the first occurrence of every id in O(n);
the final numeric sort is O(n log n). UTF-8 stdin decoding is set explicitly
so multi-byte characters split across chunks stay intact.

`main.py` writes this program as text to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(falling back to `/output`).
