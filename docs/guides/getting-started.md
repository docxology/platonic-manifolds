# Getting started

`platonic-manifolds` requires Python 3.10+ with NumPy and SciPy (plus PyYAML for
the standard manuscript tooling and pytest for tests).

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest -q
./run.sh
```

Optional extras: `chem` (rdkit/scikit-learn for 3D molecular spectra), `dft`
(pyscf), `llm` (torch/transformers for external-model experiments), and `mouth`
(tokenizers). The lightweight CPU checks need only the core + dev dependencies.

The repository layout:

- `zero_nn/` — reusable analytical geometry library (lazy NumPy/SciPy exports)
- `domains/chemistry_3d_r3d/` — E(3)-invariant molecular domain encoders
- `papers/`, `experiments/`, `results/`, `audits/` — preprints, reproduce
  scripts, frozen receipts, and verbatim adversarial records
- `docs/` — standard documentation, API index, manuscript, guides, verification
