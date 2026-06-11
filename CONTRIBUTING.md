# Contributing

## How to add a new technique

1. `git checkout develop && git checkout -b feat/day-N-technique-name`
2. Write `stats_toolkit/xxx.py`
3. Write `notebooks/0N_xxx.ipynb` (8-section template)
4. Write `tests/test_xxx.py`
5. Update `CHANGELOG.md`
6. Open a PR to `develop`

## Standards
- Python 3.10+, full docstrings, axis labels on all plots
- Run `pytest tests/` before opening a PR

## Commit format
`type(scope): description`
Types: feat · fix · docs · chore
