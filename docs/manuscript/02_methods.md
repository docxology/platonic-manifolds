# Methods and repository structure

The implementation is pure NumPy/SciPy analysis code under `zero_nn/` and
`domains/`; no neural network is trained in this repository. The `zero_nn`
package exposes its public functions lazily from `zero_nn/__init__.py` so pure
NumPy submodules can be imported without SciPy. Core modules include
`nematic_lohe.py`, `nystrom.py`, `burg_resolvent.py`, `causal_nematic.py`,
`procrustes.py`, `procrustes_gauge.py`, `coherence_capital.py`,
`sparse_coherence_capital.py`, `fiber_bundle_lm.py`, `living_manifold.py`,
`living_nonabelian_gauge_substrate.py`, and `hankel_realization.py`.

## Reproducible checks

The deterministic CPU checks are:

```bash
python -m pytest -q
python papers/01_zero_nn_platonic_manifold/reproduce.py
python experiments/zero_nn_e7_frontier/reproduce_e7c.py
python papers/the_platonic_manifold/reproduce.py
```

These verify algebraic identities, SHA-256 manifests, JSON integrity, and
paper-table numeric assertions against committed receipts. The flagship paper
reproducer runs in under a second after import on a CPU and requires only the
declared core dependencies (`numpy`, `scipy`); optional extras (`rdkit`, `pyscf`,
`torch`, `tokenizers`) are needed only for the corresponding heavy experiment or
chemistry scripts.

## Formal proofs and prerequisites

Lean 4 proofs (`0 sorry`, standard axioms only) live in the sibling
`project-89/Foundation` repository (modules such as `PlatonicProcrustes.lean`,
`ZeroNNFrontierTheorems.lean`, and `SpectralLoheNystromDuality.lean`). Building
those proofs requires a Lean 4/Lake toolchain plus the Foundation checkout and is
**not** executed by this repository's CI. CI runs the repository's own deterministic
CPU tests, reproduce scripts, version/API/manuscript checks, and documents the
Lean prerequisite honestly rather than claiming a kernel build here.
