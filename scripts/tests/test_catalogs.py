"""The book's generated catalog appendices (`handbookforge catalogs`, catalogs.yaml; DEC-047)."""
import unittest
from pathlib import Path

from handbookforge.catalogs import catalog_problems, generate, load_config, read_chapter

ROOT = Path(__file__).resolve().parents[2]
CHAPTERS = ROOT/'manuscript'/'chapters'
APPENDICES = ROOT/'manuscript'/'appendices'
KINDS = ('Common Pitfall', 'Decision & Trade-off')


class GeneratedCatalogsTest(unittest.TestCase):
    def test_committed_appendices_match_the_chapters(self):
        self.assertEqual(catalog_problems(ROOT), [])

    def test_three_appendices_are_configured(self):
        outputs = [spec['output'] for spec in load_config(ROOT)['appendices']]
        self.assertEqual(sorted(Path(o).name for o in outputs), [
            'appendix-h-pattern-catalog.qmd', 'appendix-i-anti-pattern-catalog.qmd',
            'appendix-j-decision-catalog.qmd'])

    def test_every_callout_is_listed(self):
        chapters = [read_chapter(p, KINDS) for p in sorted(CHAPTERS.glob('ch*.qmd'))]
        self.assertEqual(len(chapters), 19)
        for chapter in chapters:
            self.assertIsNotNone(chapter)
            self.assertTrue(chapter.title)
            self.assertTrue(all(section for _, section, _ in chapter.callouts))
        texts, errors = generate(ROOT)
        self.assertEqual(errors, [])
        for kind, name in zip(KINDS, ('appendix-i-anti-pattern-catalog.qmd', 'appendix-j-decision-catalog.qmd')):
            expected = sum(1 for c in chapters for x in c.callouts if x[0] == kind)
            lines = texts[APPENDICES/name].splitlines()
            rows = [x for x in lines if x.startswith('| ') and not x.startswith(('| Anti-pattern', '| Decision |', '| :---'))]
            self.assertEqual(len(rows), expected)


if __name__ == '__main__':
    unittest.main()
