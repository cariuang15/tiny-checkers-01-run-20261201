# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/cariuang15/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/cariuang15/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 3,931-byte Python 3.13 (stdlib only) checkers engine for the make.fun
"strongest checkers engine in 4 KB" competition.

## How it plays

- 32-byte board, negamax alpha-beta with iterative deepening (depth 1–9)
- Capture-only quiescence, transposition table + killer + history ordering
- Fixed node budget: 30,000 nodes per move (no clock, no randomness) —
  fully deterministic, replays byte-identical
- Eval: man 100 / king 140, compact piece-square tables, tempo bonus
- Driver: POSTs `/game`, `/move`, `/resign` to `MAKEFUN_ENV_URL`

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

## Files

- `main.py` — the whole engine + env driver (3,931 bytes)
- `LICENSE` — MIT

---

<sub>Entered on [make.fun](https://make.fun/?ref=csc1bejp&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
