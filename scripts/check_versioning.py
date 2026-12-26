#!/usr/bin/env python3
"""Check version consistency across pyproject, zero_nn, CITATION, and CHANGELOG."""

from __future__ import annotations

import argparse
import re
import tomllib
from pathlib import Path

VERSION_PATTERN = re.compile(r"^(?:\d{4}\.\d{1,2}\.\d{1,2}(?:\.\d+)?|\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?)$")
_CITATION_VERSION = re.compile(r'^version:\s*["\']?([^"\'\s#]+)', re.MULTILINE)
_PACKAGE_VERSION = re.compile(r'^__version__\s*=\s*["\']([^"\']+)["\']', re.MULTILINE)
_CHANGELOG = re.compile(r"^#{2,4}\s+\[?(\d[^\]\s]*)\]?", re.MULTILINE)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


def pyproject_version(root: Path) -> str | None:
    try:
        data = tomllib.loads(_read(root / "pyproject.toml"))
    except tomllib.TOMLDecodeError:
        return None
    value = data.get("project", {}).get("version") if isinstance(data.get("project"), dict) else None
    return value if isinstance(value, str) else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    root = args.root.resolve()
    version = pyproject_version(root)
    failures: list[str] = []

    def check(name: str, ok: bool, detail: str) -> None:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
        if not ok:
            failures.append(name)

    check("versioning.pyproject", bool(version), f"pyproject version={version!r}")
    check("versioning.format", bool(version and VERSION_PATTERN.match(version)), f"version {version!r} SemVer/CalVer")
    package_match = _PACKAGE_VERSION.search(_read(root / "zero_nn" / "__init__.py"))
    package_version = package_match.group(1) if package_match else None
    check("versioning.package", package_version == version, f"zero_nn.__version__={package_version!r}")
    citation = _CITATION_VERSION.search(_read(root / "CITATION.cff"))
    cited = citation.group(1) if citation else None
    check("versioning.citation", cited == version, f"CITATION.cff version={cited!r}")
    changelog = _read(root / "CHANGELOG.md")
    versions = [m.group(1).strip() for m in _CHANGELOG.finditer(changelog) if m.group(1).lower() != "unreleased"]
    check("versioning.changelog.latest", bool(version and version in versions), f"declared {version!r} in CHANGELOG versions {versions[:6]}")
    check("versioning.changelog.unreleased", "## [Unreleased]" in changelog, "CHANGELOG has Unreleased section")
    license_match = re.search(r"^license:\s*(\S+)", _read(root / "CITATION.cff"), re.MULTILINE)
    check("versioning.citation.license", bool(license_match), f"license={license_match.group(1) if license_match else None!r}")
    print(f"version={version!r} ok={not failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
