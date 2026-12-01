# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/octaairi3/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/octaairi3/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,089 bytes of plain Python: bitboards on the 32 dark squares, negamax with principal-variation search, a transposition table, late-move reductions, capture extensions and a capture-only quiescence search, over a piece-square evaluation with endgame material amplification. It searches to a fixed node budget, never a clock, so a replayed trial plays the same moves. Move generation is verified against the standard English-draughts perft counts to depth 7.

## Run it

```sh
python3 main.py
```

The trial env serves the games at `$MAKEFUN_ENV_URL`: the engine asks for the game in play, answers each position with one of the legal moves, and exits when the trial is done.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
