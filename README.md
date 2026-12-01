# Tiny checkers engine — make.fun

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201?ref=kk8gvjx9)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bigD90girth/tiny-checkers-engine/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201?ref=kk8gvjx9)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bigD90girth/tiny-checkers-engine/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201?ref=kk8gvjx9)

A checkers engine in 4,013 bytes of Python, written for the
[make.fun](https://make.fun/c/tiny-checkers-01-run-20261201?ref=kk8gvjx9)
bounty "The strongest checkers engine in 4 KB of Python" ($250, top 10 paid).

## What it is

- Bitboard alpha-beta with a transposition table, killer + history move
  ordering, capture quiescence (no leaf ever has a capture pending) and
  iterative deepening on a fixed 12,000-node budget per move.
- Evaluation: material (man 100, king 175) plus piece-square terms for
  men and kings and a trade term that rewards trading while ahead.
- Deterministic by construction: no wall clock, no unseeded randomness,
  no decision ever taken from `clock_left_ms` — the same position always
  gets the same move, so a replayed trial plays the same games.
- Plays the env gauntlet through `POST /game`, `/move`, `/resign`.

## Local practice results (kit env, all 7 practice trials, fixed seed)

| trial | Elo | W/D/L | agent clock |
|---|---:|---|---:|
| 0 | 1228 | 6/14/4 | 143 s |
| 1 | 1153 | 2/15/7 | 139 s |
| 2 | 1140 | 3/14/7 | 162 s |
| 3 | 1199 | 4/15/5 | 150 s |
| 4 | 1172 | 5/13/6 | 150 s |
| 5 | 1128 | 5/15/4 | 150 s |
| 6 | 1158 | 5/11/8 | 162 s |
| **mean** | **1168** | **30/97/41** | **~151 s of 360 s** |

Worst single move: 0.65 s (limit 10 s). Per level over 168 games:
depth-6 18W/30D/2L, depth-8 11W/51D/30L, nodes-32k 0W/16D/8L,
nodes-125k 0W/0D/1L, depth-4 1W/0D/0L — around the depth-8 rung (1235).

## Why this build

Variant matrix, same two trials, fixed house seed: 4,000 nodes 1085 Elo,
8,000 nodes 1119, 12,000 nodes 1182, 16,000 nodes 1204 — but 16,000
nodes burns 330 s of the 360 s clock, so 12,000 is the safe pick. King
300 scored 1117 (worse than king 175); no trade term 1164; no piece-
square 1160; no killer/history 1102. The house baseline (checkers-lite
at fixed 7 plies) scored 446–459 locally: it burns its whole 360 s
clock in ~400 moves and loses the rest on time.

## Size

- `main.py`: 4,013 bytes (cap 4,096)
- Whole snapshot: under 8,192 bytes (see repo)

## License

MIT — see `LICENSE`.
