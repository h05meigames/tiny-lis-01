# Tiny LIS — Shortest Python Subsequence Solver

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/h05meigames/tiny-lis-01/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/h05meigames/tiny-lis-01/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

The shortest correct Python 3.13 (stdlib only) solver for the make.fun
bounty [Tiny LIS: Shortest Python Subsequence Solver
Wins](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817):
for each test case, the length of the longest strictly increasing
subsequence.

## How it works

`main.py` reads one case from `/input/<id>.in` and writes one answer per
test case to `/output/<id>.out` (file I/O, not stdin/stdout — grading
closes stdin and ignores stdout).

- Input: `T`, then per case `N` and `N` signed 32-bit integers.
- Output: one line per case, the LIS length.
- Method: patience sorting — `s[k]` is the smallest possible tail of an
  increasing subsequence of length `k+1`; each number is placed with
  `bisect_left` (strictly increasing, so equal values replace, never
  extend). O(N log N) time, O(L) memory, easily inside the 4 s cap
  (50,000 numbers in ~0.05 s locally).
- Version 2: output-directory creation fixed after local testing showed
  the grader's `/output` may not exist yet (see `main.py` history).

## Run it

```sh
python3 main.py <case.in> <answers.out>
```

With no arguments it uses the grading paths `/input/<id>.in` →
`/output/<id>.out`.

---

Built for [make.fun](https://make.fun/r/0ene8b3q) — try the bounties via my referral link.
