#!/usr/bin/env python3
"""Validate and render docs/manuscript to Markdown/HTML with a deterministic manifest.

PDF is intentionally not rendered by this standalone script; the upstream paper
editions require Pandoc/XeLaTeX and are built by their own producers. The
standard manuscript surface supports offline markdown and HTML copies.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path

import yaml

PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")
SCHEMA = "docxology-manuscript-render/2"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load(root: Path) -> tuple[dict, list[str]]:
    base = root / "docs" / "manuscript"
    config = yaml.safe_load((base / "config.yaml").read_text(encoding="utf-8"))
    if not isinstance(config, dict):
        raise ValueError("docs/manuscript/config.yaml must be a mapping")
    return config, list(config.get("files") or [])


def validate(root: Path) -> list[tuple[str, bool, str]]:
    base = root / "docs" / "manuscript"
    checks: list[tuple[str, bool, str]] = []
    checks.append(("manuscript.config", (base / "config.yaml").is_file(), "docs/manuscript/config.yaml"))
    checks.append(("manuscript.references", (base / "references.bib").is_file() and (base / "references.bib").stat().st_size > 0, "docs/manuscript/references.bib"))
    try:
        config, files = _load(root)
    except Exception as exc:
        checks.append(("manuscript.config.parse", False, str(exc)))
        return checks
    paper = config.get("paper") if isinstance(config.get("paper"), dict) else {}
    checks.append(("manuscript.title", isinstance(paper.get("title"), str) and bool(paper["title"].strip()), repr(paper.get("title"))))
    checks.append(("manuscript.version", isinstance(paper.get("version"), str) and bool(paper["version"].strip()), repr(paper.get("version"))))
    authors = config.get("authors")
    authors_ok = isinstance(authors, list) and bool(authors) and all(isinstance(a, dict) and (a.get("name") or a.get("family-names")) for a in authors)
    checks.append(("manuscript.authors", authors_ok, f"{len(authors) if isinstance(authors, list) else 0} author(s)"))
    checks.append(("manuscript.files", bool(files), f"{len(files)} section(s)"))
    missing: list[str] = []
    placeholders: list[str] = []
    for name in files:
        path = base / name
        if not path.is_file() or path.stat().st_size == 0:
            missing.append(name)
            continue
        if PLACEHOLDER.search(path.read_text(encoding="utf-8", errors="replace")):
            placeholders.append(name)
    checks.append(("manuscript.files.exist", not missing, ", ".join(missing) or "all present and non-empty"))
    checks.append(("manuscript.placeholders", not placeholders, ", ".join(placeholders) or "no unresolved placeholders"))
    checks.append(("manuscript.publication", isinstance(config.get("publication"), dict) and bool(config.get("publication")), "config.yaml publication block"))
    return checks


def _html(markdown: str, title: str) -> str:
    body: list[str] = []
    for block in re.split(r"\n\s*\n", markdown.strip()):
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if not lines:
            continue
        heading = re.match(r"^(#{1,6})\s+(.*)$", lines[0])
        if heading and len(lines) == 1:
            level = len(heading.group(1))
            body.append(f"<h{level}>{html.escape(heading.group(2))}</h{level}>")
        elif all(line.startswith(("- ", "* ")) for line in lines):
            body.append("<ul>" + "".join(f"<li>{html.escape(line[2:])}</li>" for line in lines) + "</ul>")
        else:
            body.append("<p>" + html.escape(" ".join(lines)) + "</p>")
    return (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<title>{html.escape(title)}</title>\n"
        "<style>body{max-width:52rem;margin:2rem auto;padding:0 1.25rem;font:16px/1.55 system-ui,sans-serif;}"
        "code,pre{font-family:ui-monospace,monospace;}</style>\n</head>\n<body>\n"
        + "\n".join(body)
        + "\n</body>\n</html>\n"
    )


def render(root: Path, output_dir: Path | None = None, formats: tuple[str, ...] = ("md", "html")) -> dict:
    failures = [name for name, ok, _ in validate(root) if not ok]
    if failures:
        raise ValueError("manuscript validation failed: " + ", ".join(failures))
    if "pdf" in formats:
        raise ValueError("PDF output is not produced by this lightweight standard renderer; use md/html (paper PDFs are built by their own LaTeX producers)")
    base = root / "docs" / "manuscript"
    config, files = _load(root)
    out = (output_dir or root / "output" / "manuscript").resolve()
    out.mkdir(parents=True, exist_ok=True)
    combined = "\n\n".join((base / name).read_text(encoding="utf-8").strip() for name in files) + "\n"
    md_path = out / "manuscript.md"
    md_path.write_text(combined, encoding="utf-8")
    outputs = {"manuscript.md": _sha(md_path)}
    if "html" in formats:
        html_path = out / "manuscript.html"
        html_path.write_text(_html(combined, str(config["paper"]["title"])), encoding="utf-8")
        outputs["manuscript.html"] = _sha(html_path)
    sources = {"config.yaml": _sha(base / "config.yaml"), "references.bib": _sha(base / "references.bib")}
    for name in files:
        sources[name] = _sha(base / name)
    manifest = {
        "schema": SCHEMA,
        "title": str(config["paper"]["title"]),
        "version": str(config["paper"]["version"]),
        "requested_formats": list(formats),
        "rendered_formats": [fmt for fmt in ("md", "html") if fmt in formats],
        "sources": sources,
        "outputs": outputs,
    }
    (out / "render_manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def check(root: Path, output_dir: Path | None = None) -> list[str]:
    out = (output_dir or root / "output" / "manuscript").resolve()
    manifest_path = out / "render_manifest.json"
    if not manifest_path.is_file():
        return ["missing render_manifest.json; render first"]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    base = root / "docs" / "manuscript"
    for rel, digest in manifest.get("sources", {}).items():
        path = base / rel
        if not path.is_file() or _sha(path) != digest:
            errors.append(f"stale source {rel}")
    for rel, digest in manifest.get("outputs", {}).items():
        path = out / rel
        if not path.is_file() or _sha(path) != digest:
            errors.append(f"stale output {rel}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--formats", default="md,html")
    parser.add_argument("--script-only", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if args.validate_only:
        failed = 0
        for name, ok, detail in validate(root):
            mark = "PASS" if ok else "FAIL"
            if not ok:
                failed += 1
            print(f"[{mark}] {name}: {detail}")
        return 1 if failed else 0
    if args.check:
        errors = check(root, args.output_dir)
        for error in errors:
            print(f"[FAIL] {error}")
        if not errors:
            print("render manifest matches sources and outputs")
        return 1 if errors else 0
    formats = tuple(item.strip() for item in args.formats.split(",") if item.strip())
    try:
        manifest = render(root, args.output_dir, formats)
    except ValueError as exc:
        print(f"manuscript render failed: {exc}", file=sys.stderr)
        return 2
    print(f"rendered {manifest['rendered_formats']} at {manifest['version']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
