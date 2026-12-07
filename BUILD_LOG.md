# Build log — tiny-checkers-01-run-20261201

## Engine
Single-file Python 3.13 stdlib engine (`main.py`, 3,980 bytes). Array board
(32 squares), precomputed step/jump tables, recursive multi-jump generation
(compulsory captures, crowning ends the move). Iterative-deepening negamax
alpha-beta (depths 2–12) under a fixed 38,000-node budget, transposition
table, killer moves, root ordering by previous depth, capture-only
quiescence. Eval: material man 100 / king 275, piece-square tables,
mobility x4, draw-aware scale decaying toward the 40-ply no-capture limit.
Deterministic: fixed node budget, no clock, no randomness. Talks to the env
at MAKEFUN_ENV_URL (`/game`, `/move`).

## Results (practice trial-0, 24 games)
v1 greedy: Elo 621. v3 +killers/mobility/ncap: 721. v8: 809. Golfed final
(budget 38k): 658. Trial-0 Elo is noisy run to run (house seed redrawn);
the engine sits around house depth-3/4 level (~700-800). Baseline
(checkers-lite, depth 7) is ~1150-1250, so a paid place is unlikely, but
the engine is correct, deterministic and well tested.

## Notes
- Fixed a real bug: an aborted iterative-deepening search left un-undone
  moves on the board. `choose()` now restores the board on abort. (The live
  trial re-parses the position each move, so it was harmless there, but it
  poisoned offline self-play matches.)
- After the fix, ncap draw-scaling proved a clear win (8-0 self-play) and
  mobility stayed in. Single-loop move generation gave a 1.58x speedup;
  budget 45k still exceeded the 360 s trial clock, so the final budget is
  38k (no time losses, wall ~324 s).
- No .gitkeep files, no node_modules, no non-entry files here. No code
  copied from checkers-lite or any other engine; written from scratch.
