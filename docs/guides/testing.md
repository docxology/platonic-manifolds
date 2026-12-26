# Testing and verification

Tests live under `tests/` and run with `python -m pytest -q`. The repository gate
`./run.sh` runs versioning, generated API freshness, manuscript validation/render,
and pytest.

CI (`.github/workflows/ci.yml`) runs:

- `python -m pytest -v`
- `python papers/01_zero_nn_platonic_manifold/reproduce.py`
- `python experiments/zero_nn_e7_frontier/reproduce_e7c.py`
- `python scripts/check_versioning.py --root .`
- `python scripts/build_api_docs.py --check`
- `python scripts/render_manuscript.py --root . --formats md,html` and `--check`

The reproduce scripts are deterministic CPU checks of algebraic identities,
receipt SHA-256 manifests, JSON integrity, and paper-table assertions. They are
the lightweight local substitute for the external Lean 4 proof build: the Lean
proofs live in `project-89/Foundation` and require Lean 4/Lake plus that checkout,
which this repository's CI does not provision. Tests are offline and use real
tracked fixtures or crafted temporary files; keep them deterministic.
