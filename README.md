# Tiny Checkers Engine

A strong 8x8 English draughts (checkers) engine in under 4 KB of Python,
written for the make.fun bounty "The strongest checkers engine in 4 KB of
Python, 1 December 2026".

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
