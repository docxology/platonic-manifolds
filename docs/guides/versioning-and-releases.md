# Versioning and releases

The package version is `0.17.0`, declared consistently in:

- `pyproject.toml` → `[project].version`
- `zero_nn/__init__.py` → `__version__`
- `CITATION.cff` → `version`
- `CHANGELOG.md` → newest released heading (`## [0.17.0]`)

Check alignment with `python scripts/check_versioning.py --root .`.

## Releasing

1. Update `pyproject.toml`, `zero_nn/__init__.py`, `CITATION.cff`, and
   `CHANGELOG.md` together; add `docs/releases/v<version>.md`.
2. Run `./run.sh`, the CPU reproduce scripts, and `python scripts/build_api_docs.py --check`.
3. Commit, open a PR, merge via normal gates, and archive the release note/DOI
   metadata where applicable. Never force-push or bypass failing checks.
