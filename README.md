# Running the tests

Run all commands from the project root (`testingProject/`).

## Setup

```bash
pip install pytest pytest-cov
```

## Run tests

```bash
pytest -v                                                       # all tests
pytest -v tests/test_r02_player_name_validation.py              # one file
pytest -v -k "R02-EP" tests/test_r02_player_name_validation.py  # by test ID
```

## Coverage

```bash
pytest --cov=rules --cov-report=term-missing             # statement
pytest --cov=rules --cov-branch --cov-report=term-missing  # statement + branch
pytest --cov=rules --cov-branch --cov-report=html        # HTML report
```

Open the HTML report with `xdg-open htmlcov/index.html`. The **Functions** tab shows coverage for each function.