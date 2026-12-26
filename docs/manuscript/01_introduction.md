# Introduction

The **Platonic Representation Hypothesis** asks whether independently trained
models converge to a shared relational geometry. This repository approaches the
question from a deliberately non-neural direction: if shared geometry is an
equilibrium of a coupling operator, the equilibrium should be computable in closed
form or by deterministic spectral/nematic solvers.

`zero_nn` implements that program across five connected lines of work:
1. algebraic unification of second-order InfoNCE, Nematic Lohe spherical
   oscillators, Higham nearest-correlation matrices, diffusion Nyström manifolds,
   graph heat kernels, and Burg Laplacian resolvents;
2. **Coherence Capital** ascent (`C_p(Z) = I_phi(Z) * PR(Z)^p`) and scale-free
   online updates;
3. rigid orthogonal Procrustes and unitary/gauge alignment of zero-NN coordinates
   into frozen language-model embedding spaces, with explicit causal-steering
   protocols and negative controls;
4. E(3)-invariant molecular and physical domain encoders;
5. living-manifold, non-Abelian gauge substrate, and past-future Hankel
   realizations (Paper 11).

The repository is both a reusable library (`zero_nn`, `domains`) and an archive
of focused preprints, raw receipts, negative findings, and verbatim adversarial
audits under `papers/`, `experiments/`, `results/`, and `audits/`.
