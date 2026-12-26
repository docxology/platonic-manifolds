# Abstract

*Platonic Manifolds* (`project-89/platonic-manifolds`, version 0.17.0) is an
Apache-2.0 Python research implementation of zero-neural-network spectral-nematic
representation geometry. It provides the reusable `zero_nn` library: mean-centered
Nematic Lohe / second-order InfoNCE solvers, closed-form Nyström spectral manifolds,
online frozen-bath insertion, causal prefix nematic control, orthogonal Procrustes and
gauge alignment, Coherence Capital optimization, and non-Abelian transport helpers.
It also ships an E(3)-invariant 3D molecular-domain encoder and benchmark artifacts.

The central claim is studied constructively: language-model and physical-domain
representations can be aligned by rigid orthogonal transformations and settled
analytically on spherical coupling equilibria without backpropagation or a neural
network in the solver. The repository preserves its epistemic boundary: the flagship
alignment results are preliminary/exploratory, while analytical identities are
checked numerically by CPU reproduce scripts and formal Lean 4 proofs live in the
separate `project-89/Foundation` repository (not built by this repository's CI).
Version 0.17.0 adds the Paper 11 past-future Hankel/living-hippocampus arc alongside
the earlier manifold, gauge, molecular, and coherence-capital studies.
