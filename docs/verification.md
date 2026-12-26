# Verification — platonic-manifolds

Run from the repository root with Python 3.10+ (NumPy, SciPy, PyYAML, pytest):

```bash
python -m pytest -q
python papers/01_zero_nn_platonic_manifold/reproduce.py
python experiments/zero_nn_e7_frontier/reproduce_e7c.py
python scripts/check_versioning.py --root .
python scripts/build_api_docs.py --check
python scripts/render_manuscript.py --root . --formats md,html
python scripts/render_manuscript.py --root . --check
./run.sh
```

| Surface | Verified by | Expected result |
| --- | --- | --- |
| Unit tests | `python -m pytest -q` | Repository tests pass; tests requiring adjacent external repos skip honestly |
| Algebraic identities / receipts | `papers/01_zero_nn_platonic_manifold/reproduce.py`, `experiments/zero_nn_e7_frontier/reproduce_e7c.py` | Deterministic CPU checks pass against tracked receipts |
| Versioning | `python scripts/check_versioning.py --root .` | `0.17.0` consistent across pyproject, `zero_nn`, CITATION, CHANGELOG |
| API docs | `python scripts/build_api_docs.py --check` | `docs/api/index.md` matches generated AST reference |
| Manuscript | `python scripts/render_manuscript.py --formats md,html` then `--check` | Placeholder-free sources; deterministic Markdown/HTML + manifest under ignored `output/manuscript/` |
| CI | `.github/workflows/ci.yml` | Pinned actions; runs pytest, reproduce scripts, version/API/manuscript checks |
| Formal Lean spine | External: `project-89/Foundation` + Lean 4/Lake | **Not run in this repository's CI.** Requires the pinned Foundation checkout and Lean toolchain; local algebraic checks and paper receipt checks are not a substitute for a Lean kernel build |
| Flagship paper | `papers/the_platonic_manifold/reproduce.py` | CPU identity/SHA-256/table assertions pass when the bundled receipts are present |

Results and boundaries: the README marks alignment/steering results preliminary
and exploratory and preserves honest negatives; the docxology standard surfaces
add documentation/verification discipline without changing scientific claims.
