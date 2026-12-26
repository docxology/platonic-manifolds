# Manuscript rendering

The standard manuscript lives in `docs/manuscript/` with placeholder-free sections
listed in `config.yaml`. Validate and render Markdown/HTML locally with the
repository-owned deterministic script:

```bash
python scripts/render_manuscript.py --root . --validate-only
python scripts/render_manuscript.py --root . --formats md,html
python scripts/render_manuscript.py --root . --check
```

Outputs (`manuscript.md`, `manuscript.html`, `render_manifest.json`) stay under
ignored `output/manuscript/` and record SHA-256 digests of sources and outputs.
The script validates title/version/authors/files, rejects unresolved placeholders,
and verifies that the manifest still matches its sources. PDF rendering is not
claimed by this lightweight renderer: the real paper editions under `papers/`
are built by their own LaTeX/Pandoc producers with their documented toolchains
(see each paper's README and `papers/the_platonic_manifold/README.md`).

The Lean 4 formal proofs are external (`project-89/Foundation`); full formal
checking requires a Lean 4/Lake installation and that source checkout. This
repository's CI runs the deterministic CPU reproduce scripts and documents that
prerequisite in `docs/verification.md`.
