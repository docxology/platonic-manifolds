"""Repository-standard surface checks for platonic-manifolds."""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")


def test_required_standard_files_exist() -> None:
    for relative in (
        "README.md",
        "LICENSE",
        "CITATION.cff",
        "CHANGELOG.md",
        "AGENTS.md",
        "CONTRIBUTING.md",
        "pyproject.toml",
        "docs/README.md",
        "docs/documentation-index.md",
        "docs/repository-standard.md",
        "docs/verification.md",
        "docs/manuscript/README.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
        "docs/api/README.md",
        "docs/api/index.md",
        ".github/workflows/ci.yml",
    ):
        path = ROOT / relative
        assert path.is_file() and path.stat().st_size > 0, relative


def test_manuscript_sources_are_complete_and_placeholder_free() -> None:
    base = ROOT / "docs" / "manuscript"
    config = yaml.safe_load((base / "config.yaml").read_text(encoding="utf-8"))
    assert config["paper"]["version"] == "0.17.0"
    assert config["authors"] and config["authors"][0]["name"] == "Michael Sharpe"
    assert config["publication"]["visibility"] == "public"
    files = config["files"]
    assert files and len(files) == len(set(files))
    for name in files:
        section = base / name
        assert section.is_file() and section.stat().st_size > 0, name
        assert not PLACEHOLDER.search(section.read_text(encoding="utf-8")), name


def test_version_and_citation_metadata_align() -> None:
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert re.search(r'^version:\s*["\']?0\.17\.0', citation, re.MULTILINE)
    assert re.search(r"^license:\s*Apache-2\.0", citation, re.MULTILINE)
    init = (ROOT / "zero_nn" / "__init__.py").read_text(encoding="utf-8")
    assert '__version__ = "0.17.0"' in init


def test_public_distribution_and_ci_are_declared_honestly() -> None:
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "permissions:" in workflow and "contents: read" in workflow
    assert "pytest" in workflow and "reproduce.py" in workflow
    assert "render_manuscript.py" in workflow and "check_versioning.py" in workflow
    assert "uses: actions/checkout@v" not in workflow
    codemeta = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
    assert codemeta["author"][0]["familyName"] == "Sharpe"
