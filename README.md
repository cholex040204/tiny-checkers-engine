# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/cholex040204/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/cholex040204/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for the [make.fun bounty "The strongest checkers engine in 4 KB of Python"](https://make.fun/bounty/tiny-checkers-01-run-20261201).

- Negamax alpha-beta with a transposition table, iterative deepening to a
  fixed node budget (deterministic — no clock, no randomness).
- Quiescence search over forced captures.
- Evaluation: material, advancement, back-rank guard, king centralisation,
  and mobility.
- Speaks the make.fun env protocol (`MAKEFUN_ENV_URL`): `POST /game` to get
  the game in play, `POST /move` to play a move (`c3d4`, multi-jump `a3c5e7`).

Python 3.13, standard library only. Run with `MAKEFUN_ENV_URL` set:

    MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py

MIT licensed.
