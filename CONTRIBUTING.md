# Contributing

Thanks for stopping by! This is a small, dependency-free Python project for
studying warehouse decisions with synthetic data. Contributions that keep it
simple and readable are very welcome.

## Running the simulation

```bash
python main.py
```

No third-party packages are required — everything runs on the standard
library (Python 3.10+).

## Running the tests

```bash
python -m pytest tests -q
```

If you do not have pytest installed, you can also run the test functions
directly with plain Python.

## Good first contributions

- A new scenario in `src/logistics_simulation/scenarios.py` (for example,
  a demand spike during a promotional week), with a short note on what
  decision it helps compare.
- A test that pins down a behavior you relied on while experimenting.
- Documentation fixes: if a KPI or parameter was unclear to you, it is
  probably unclear to the next reader too.

## Pull requests

- Keep each pull request focused on one change.
- Explain the *why* in the description, not only the *what*.
- If you change simulation behavior, mention how the scenario KPIs moved.

All data in this repository is synthetic; please do not add real company
or customer data.
