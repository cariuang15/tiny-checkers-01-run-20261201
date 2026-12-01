# tiny-checkers-01 — 4 KB checkers engine

A 3,931-byte Python 3.13 (stdlib only) checkers engine for the make.fun
"strongest checkers engine in 4 KB" competition.

## How it plays

- 32-byte board, negamax alpha-beta with iterative deepening (depth 1–9)
- Capture-only quiescence, transposition table + killer + history ordering
- Fixed node budget: 30,000 nodes per move (no clock, no randomness) —
  fully deterministic, replays byte-identical
- Eval: man 100 / king 140, compact piece-square tables, tempo bonus
- Driver: POSTs `/game`, `/move`, `/resign` to `MAKEFUN_ENV_URL`

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

## Files

- `main.py` — the whole engine + env driver (3,931 bytes)
- `LICENSE` — MIT
