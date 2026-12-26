#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/check_versioning.py --root .
python3 scripts/build_api_docs.py --check
python3 scripts/render_manuscript.py --root . --formats md,html
python3 scripts/render_manuscript.py --root . --check
python3 -m pytest -q
python3 papers/01_zero_nn_platonic_manifold/reproduce.py
python3 experiments/zero_nn_e7_frontier/reproduce_e7c.py
(cd papers/the_platonic_manifold && PYTHONPATH=../.. python3 reproduce.py)
