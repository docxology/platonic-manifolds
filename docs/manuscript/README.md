# Manuscript — platonic-manifolds

Standard manuscript sources for the repository (version 0.17.0):

- `config.yaml` — metadata, authors, private/public publication declaration, and ordered `files`
- `references.bib` — bibliography from the flagship paper plus repository/Foundation entries
- `00_abstract.md`, `01_introduction.md`, `02_methods.md`, `03_results.md`,
  `04_discussion.md`, `99_references.md` — placeholder-free standard sections
- `figures/` — figure assets or registry

Validate and render offline with the local deterministic renderer:

```bash
python scripts/render_manuscript.py --root . --formats md,html
python scripts/render_manuscript.py --root . --check
```

Rendered output belongs under ignored `output/manuscript/` and is never hand-edited.
The full paper editions (LaTeX/PDF) live under `papers/` and are built by their own
producers with Pandoc/XeLaTeX; the lightweight standard renderer intentionally
does not claim PDF rendering. The Lean 4 formal spine lives in the external
`project-89/Foundation` repository and requires Lean 4/Lake to check.
