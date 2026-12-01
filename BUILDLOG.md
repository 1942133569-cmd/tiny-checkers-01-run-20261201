# BUILDLOG — tiny-checkers-01-run-20261201

Engine: `main.py` (3,752 bytes). Negamax alpha-beta + transposition table +
killer-move ordering, iterative deepening to a fixed node budget (9,000
midgame / 20,000 endgame), capture-only quiescence. Eval: man 100 / king 175
+ advancement and centre bonuses. Deterministic: no clock use, no model calls.

Bugs fixed in-session: (1) capture midpoint removed the wrong square on
odd-rank starts (corrupted the board, lost to depth-1/2); fixed with an
explicit direction map, verified on all 216 jump cases. (2) node-budget
exception skipped undo() — wrapped recursive calls in try/finally.

Tests: move-gen suite passes (start, forced capture, multi-jump, king,
crowning); search matches a plain minimax reference at depth 3 on 12 random
positions; do/undo round-trip clean on 3,000 random boards.

Trials (kit env, trial-0): pre-killer build Elo 1079 (3W/17D/4L, settled
depth-6). Killer build Elo 971 (7W/10D/7L, settled depth-4; single-run
house-seed noise). Killer build beats a depth-2 clone 8-0-2. King 175 beat
king 300 5-0-11 in a paired 16-game test. Clock: 215 s of the 360 s trial
clock used locally.
