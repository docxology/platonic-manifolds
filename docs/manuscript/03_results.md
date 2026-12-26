# Results, receipts, and exploratory boundaries

The repository's tracked results are reproducible artifacts rather than claims
asserted in prose alone:

- `papers/01_zero_nn_platonic_manifold/reproduce.py` checks the algebraic
  identities and paper tables for the Nematic Lohe / Nyström foundation,
  including machine-precision InfoNCE/Nematic equivalence, zero-anchor-drift
  online insertion, causal-prefix leakage controls, and orthogonal Procrustes
  recovery.
- `experiments/zero_nn_e7_frontier/reproduce_e7c.py` verifies the E7c molecular
  archive and CPU replay for the 2D molecule study.
- `papers/the_platonic_manifold/reproduce.py` verifies the flagship paper's
  analytical identities, SHA-256 receipts, JSON integrity, and headline table
  assertions from the bundled frozen receipts; the paper README records the
  detailed numbers and the 209 registered Foundation Lean nodes behind them.
- `papers/11_past_future_hankel_living_hippocampus/` contains the Paper 11
  reproducibility script, receipt hashes, figures, and verbatim audit records.

The README carries an explicit **preliminary / exploratory** boundary for the
held-out token-matching and steering results and preserves all five honest
negatives in Paper 11. Readers should cite the exact committed receipt or paper
edition rather than treating exploratory results as a production guarantee.
