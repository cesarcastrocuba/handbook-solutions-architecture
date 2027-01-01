"""Book contract for the Graphviz figures (`assets/diagrams`).

Rendering, the house style and the manifest live in DiagramForge (`diagramforge.graphviz`,
installed with HandbookForge; `handbookforge diagrams` renders and `make check` verifies). These
tests keep what is particular to this book: sources carry structure only, the focal accent rule,
one render per source (Graphviz or DiagramForge YAML), the width limit and the declared dpi of
the Graphviz renders, and the `book` style of the 2027-01 edition.
"""

from __future__ import annotations

import re
import struct
import unittest
from pathlib import Path

from diagramforge.graphviz import STYLES, Book, check_manifest

ROOT = Path(__file__).resolve().parents[2]
BOOK = Book(ROOT)
SRC = BOOK.src
OUT = BOOK.out
STYLE = STYLES["book"]
STYLE_ATTR = re.compile(
    r"\b(fontname|fontsize|fontcolor|fillcolor|color|penwidth|margin|dpi|bgcolor|"
    r"pad|arrowsize|size)\s*=",
    re.I,
)
PHYS = b"pHYs"
FOCAL = re.compile(r'([A-Za-z_]\w*)\s*\[[^\]]*class="focal"')
# Sources added after v2.1.0-rc.4 have no RC4 colour to preserve, so they carry no accent.
POST_RC4_SOURCES = {
    "ch06-mediation-selection",
    "ch06-mediation-topologies",
    "ch07-client-composition",
    "ch07-tenancy-models",
    "ch04-team-interactions",
    "ch08-runtime-selection",
    "ch08-edge-iot-tiers",
    "ch16-agent-control-points",
    "ch08-request-path",
    "ch12-docs-as-code",
    "ch13-utility-tree",
    "ch13-atam-phases",
    "ch13-continuous-evaluation",
    "ch14-quality-verification-map",
    "ch14-test-evidence-flow",
    "ch12-c4-levels",
    "platform-types",
    "platform-product-loop",
    "platform-responsibility",
    "platform-reference-architecture",
    "platform-abstraction-levels",
    "platform-isolation",
    "platform-policy-lifecycle",
    "platform-planes-failure",
    "platform-measures",
    "platform-cost-flow",
    "platform-sourcing",
}


def png_size(path: Path) -> tuple[int, int]:
    return struct.unpack(">II", path.read_bytes()[16:24])


def png_dpi(path: Path) -> int:
    """Horizontal resolution from the pHYs chunk, in dots per inch."""
    data = path.read_bytes()
    index = data.find(PHYS)
    if index == -1:
        return 0
    x_ppm = struct.unpack(">I", data[index + 4 : index + 8])[0]
    return round(x_ppm * 0.0254)


class SourceTests(unittest.TestCase):
    def test_sources_carry_no_style_attributes(self):
        offenders = []
        for path in sorted(SRC.glob("*.dot")):
            for number, line in enumerate(path.read_text().split("\n"), 1):
                match = STYLE_ATTR.search(line)
                if match:
                    offenders.append(f"{path.name}:{number}: {match.group(0)}")
        self.assertEqual(offenders, [], "style attributes belong in the DiagramForge house style")

    def test_at_most_one_focal_node_and_none_after_rc4(self):
        for path in sorted(SRC.glob("*.dot")):
            focal = FOCAL.findall(path.read_text())
            with self.subTest(path=path.name):
                self.assertLessEqual(len(focal), 1)
                if path.stem in POST_RC4_SOURCES:
                    self.assertEqual(focal, [])

    def test_sources_and_renders_pair_up(self):
        sources = {p.stem for p in SRC.glob("*.dot")} | {p.stem for p in SRC.glob("*.yaml")}
        renders = {p.stem for p in OUT.glob("*.png")}
        self.assertEqual(sources - renders, set(), "sources without a rendered PNG")
        self.assertEqual(renders - sources, set(), "rendered PNGs without a source")


class RenderTests(unittest.TestCase):
    def test_widths_within_the_checker_limit(self):
        for path in sorted(OUT.glob("*.png")):
            width, _ = png_size(path)
            with self.subTest(path=path.name):
                self.assertLessEqual(width, STYLE["max_width_px"], f"{path.name} is {width}px wide")

    def test_every_png_declares_the_style_dpi(self):
        for path in sorted(OUT.glob("*.png")):
            if not (SRC / f"{path.stem}.dot").exists():
                continue  # DiagramForge YAML types render at their own resolution
            with self.subTest(path=path.name):
                self.assertEqual(png_dpi(path), STYLE["dpi"], f"{path.name} has no {STYLE['dpi']} dpi pHYs chunk")

    def test_manifest_is_book_and_fresh(self):
        self.assertEqual(BOOK.style_name(), "book")
        self.assertEqual(check_manifest(BOOK), [])


if __name__ == "__main__":
    unittest.main()
