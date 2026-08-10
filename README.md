# Rock Paper Scissors

A terminal Rock Paper Scissors game written in Python using object-oriented
programming.

## Features

- Multiple rounds with a running score and final winner announcement.
- Human input validation with retry prompts for invalid moves.
- Four computer strategies:
  - `RockPlayer`: always plays rock.
  - `RandomPlayer`: chooses a random move.
  - `ReflectPlayer`: repeats the opponent's previous move.
  - `CyclePlayer`: cycles through rock, paper, and scissors.
- Automated tests for game rules, player strategies, scoring, and input
  validation.

## Run the game

```bash
python3 rps.py
```

Enter `rock`, `paper`, or `scissors` when prompted.

## Run tests

```bash
python3 -m unittest discover -s . -p 'test_rps.py'
```

## Check code style

The project brief uses `pycodestyle`:

```bash
pycodestyle rps.py
```

The repository also passes the available Ruff Python style checks:

```bash
ruff check --select E,F rps.py test_rps.py
```
