# Discussion and limitations

`platonic-manifolds` demonstrates that a substantial family of representation
alignment and settling operations has closed-form or deterministic spectral
geometry, and supplies reusable implementations and audit trails. The evidence
is bounded in three ways:

1. **Exploratory scope.** The flagship alignment and steering results are marked
   preliminary/exploratory in the README; held-out retrieval scores are measured
   within declared candidate sets and are not a claim of universal generalization.
2. **External formal spine.** The Lean 4 proofs are maintained in
   `project-89/Foundation`; this checkout's CPU reproduce scripts check algebraic
   identities and receipt arithmetic, not the external Lean kernel build. A full
   formal verification requires provisioning Lean 4 and the pinned Foundation
   source tree.
3. **External/runtime prerequisites.** Heavy experiments (GPU model steering,
   chemistry extras, external datasets) require optional extras, models, and
   archived inputs that are intentionally not bundled in the core test environment.

The docxology standard surfaces (`docs/`, `docs/manuscript/`, `docs/api/`,
`tests/`, CI) improve discoverability and version/compliance checks without
changing the repository's scientific claims or results.
