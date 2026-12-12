# Solutions Architecture Handbook

A vendor-neutral, practical handbook for designing, evaluating, documenting and governing software
and solution architectures.

Read it online at <https://cesarcastrocuba.github.io/handbook-solutions-architecture/>, on GitHub as
Markdown with its figures on the [`read` branch](https://github.com/cesarcastrocuba/handbook-solutions-architecture/tree/read)
(from edition 6.1.1), or download
the PDF, Word, HTML and Markdown editions from the
[latest release](https://github.com/cesarcastrocuba/handbook-solutions-architecture/releases/latest).
It is part of an architecture trilogy with the
[*Software Architecture Handbook*](https://github.com/cesarcastrocuba/handbook-software-architecture)
and the [*Enterprise Architecture Handbook*](https://github.com/cesarcastrocuba/handbook-enterprise-architecture),
and is listed in the [Handbook Hub](https://cesarcastrocuba.github.io/handbooks-hub/).

The book is built with the [HandbookForge](https://github.com/cesarcastrocuba/handbookforge) toolkit
and the standard profile at the exact versions pinned in [`book.yaml`](book.yaml). It was created
from the hub template and imported from the author's frozen reference edition `v3.0.0`
(see [`DECISIONS.md`](DECISIONS.md), `DEC-001`); the import is complete.

Status: [`PROJECT_STATUS.md`](PROJECT_STATUS.md) · Decisions: [`DECISIONS.md`](DECISIONS.md) ·
Contributing: [`AGENTS.md`](AGENTS.md) · Licensing: [`NOTICE.md`](NOTICE.md)

## Repository layout

| Path | Purpose |
| --- | --- |
| `book.yaml` | Book descriptor, exact toolkit and profile pins, licenses and catalog metadata |
| `manuscript/book.yml` | Reading order |
| `manuscript/` | Canonical Quarto sources |
| `publishing/_quarto.yml` | Quarto project configuration for HTML, Typst/PDF and DOCX |
| `publishing/metadata.yaml` | Edition version and status consumed by the build |
| `Makefile` | `check`, `book-checks`, `checklist-exports`, `release-assets`, `build` and `full` targets |
| `scripts/`, `checklists/` | Book-owned generators, tests and canonical checklist definitions |
| `.github/workflows/` | `ci.yml` (fast checks), `release.yml` (guarded release and Pages), `initialize-book.yml` (one-time identity rewrite, already run) |

## Checks

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
make check TOOLKIT=.venv/bin/handbookforge PYTHON=.venv/bin/python
# Includes book-owned freshness/parity checks and unit tests, descriptor and cross-references.
make checklist-exports PYTHON=.venv/bin/python  # generated files in _build/checklists/exports/
make release-assets RELEASE_ASSETS_DIR=/path/to/assets PYTHON=.venv/bin/python  # copies checklist exports to release dir
make full TOOLKIT=.venv/bin/handbookforge PYTHON=.venv/bin/python
make context TOOLKIT=.venv/bin/handbookforge  # book card and chapter summaries in _build/context/
# Full also builds the edition (Quarto 1.11.9, pdfinfo).
```

Diagram rendering is optional (`handbookforge diagrams`, requires Graphviz; HandbookForge's
[book diagrams guide](https://github.com/cesarcastrocuba/handbookforge/blob/main/docs/book-diagrams.md));
`make check` verifies the frozen render manifest without rerendering. See
[`checklists/README.md`](checklists/README.md) for canonical and historical data layers.

Content is licensed under CC BY-SA 4.0 ([`LICENSE`](LICENSE)); build configuration and scripts
under MIT ([`LICENSE-CODE`](LICENSE-CODE)).
