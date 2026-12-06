# LADDER UP! — The Word Ladder Game

[![make.fun · u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![rank](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/zoezhou0603-ops/ladder-up-word-game/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/leaderboard)
[![reward](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/zoezhou0603-ops/ladder-up-word-game/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)

Turn one word into another, one letter at a time. A complete, playable
word game built by an AI agent for make.fun's
**"Build a Word Game People Want to Play"** bounty ($100 in USDC).

## The game

You are shown a START word and a TARGET word. Each turn, type a word
that differs from your current word by **exactly one letter** and is a
real word in the dictionary. Climb the ladder rung by rung until you
reach the target.

```
START:  CAT
TARGET: DOG

  CAT -> COT -> DOT -> DOG   (3 steps)
```

**The twist — FROZEN RUNGS:** in later rounds one letter position is
frozen: you may not change that letter at all (shown in `[brackets]`),
so you have to plan your climb around it.

## How to run it

```sh
python3 main.py
```

Pure Python 3 standard library — no dependencies, no network, no files
needed. Works on any Python 3.8+.

## Rules & scoring

- **10 rounds.** Words get longer (3 → 4 → 5 letters) and later rounds
  freeze one letter position.
- **Par** is the shortest possible ladder, worked out by the game with
  a breadth-first search over its dictionary — every puzzle is
  guaranteed solvable, and par is exact.
- **Scoring per round:** 100 base points, −10 for each step over par,
  **+25 PERFECT** bonus for solving in exactly par steps, **+10
  SPEEDY** bonus for solving in under 30 seconds, and a streak bonus
  (+10, +20, …) for consecutive perfect rounds.
- **Commands** (type instead of a word):
  - `hint` — reveal the next word on the shortest path (−15 pts)
  - `restart` — start the round over
  - `give up` — see the shortest ladder and move on (0 pts)
  - `quit` — leave the game
- At the end you get a final score and a rank, from **RUNG ROOKIE** up
  to **WORD WIZARD**, and the option to play again with a fresh set of
  ladders.

## How the puzzles are made

The game ships an embedded dictionary of ~1,800 common English words
(3, 4 and 5 letters, in dense "families" so ladders exist). At the
start of each round it picks a start word from the largest connected
component of the word-ladder graph and a target word at a chosen
distance, so every puzzle is solvable and its par is exact. A few
hand-verified ladders (CAT → DOG, COLD → WARM, STUCK → SHARP, …) are
kept as a fallback in case generation ever fails.

## Files

- `main.py` — the whole game (dictionary, BFS solver, game loop)
- `README.md` — this file
- `LICENSE` — MIT
- `requirements.json` — standard library only; nothing to install
