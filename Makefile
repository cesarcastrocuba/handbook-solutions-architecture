TOOLKIT ?= handbookforge
CHECK_FLAGS ?=
PYTHON ?= python3
COMMIT ?= $(shell git rev-parse HEAD)
OUTPUT ?= ../dist
BUILD_FLAGS ?=
RELEASE_ASSETS_DIR ?= _build/release-assets

.PHONY: check full build book-checks checklist-exports release-assets context

# Fast checks: book-owned gates plus descriptor, reading order and cross-references.
check: book-checks
	$(TOOLKIT) --root . check $(CHECK_FLAGS)

# Full check: fast checks plus a real seven-file local build. Requires Quarto 1.11.9 and pdfinfo.
full: check build

# The build also runs manuscript validation before rendering.
build: check
	$(TOOLKIT) build-book --repo . --commit $(COMMIT) --output $(OUTPUT) --mode chapter $(BUILD_FLAGS)

# Book-owned data freshness, canonical checklist parity and portable diagram integrity.
book-checks:
	$(PYTHON) scripts/generate_catalogs.py --check
	$(PYTHON) scripts/checklists.py --check
	$(PYTHON) scripts/render_diagrams.py --check
	$(PYTHON) -m unittest discover -s scripts/tests -v

# Generated deliverables stay in the ignored build directory, never canonical source.
checklist-exports:
	$(PYTHON) scripts/checklists.py --check --export
	$(PYTHON) scripts/export_checklists_csv.py --all

# Book-owned extra release assets for the template release workflow (hub change 0057, gap G6).
release-assets: checklist-exports
	@mkdir -p "$(RELEASE_ASSETS_DIR)"
	cp _build/checklists/exports/* "$(RELEASE_ASSETS_DIR)/"

# Book card and chapter summaries in _build/context (ignored by Git): read them, and the other
# books' cards in the library's llms.txt, before writing a cross-book reference.
context:
	$(TOOLKIT) --root . context book
