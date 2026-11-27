"""Regression checks for portable heading links, including reported failures."""
from pathlib import Path
import re
import unittest
from markdown_links import heading_ids, headings

ROOT = Path(__file__).resolve().parents[1]


class HeadingLinks(unittest.TestCase):
    def test_html_only_anchor_is_not_a_portable_destination(self):
        source = '<a id="hidden"></a>\n## Visible heading\n'
        self.assertNotIn("hidden", heading_ids(source))
        self.assertIn("visible-heading", heading_ids(source))

    def test_fenced_examples_are_not_destinations(self):
        self.assertEqual(heading_ids("```markdown\n## Example\n```\n## Actual\n"), {"actual"})
        self.assertEqual(heading_ids("~~~\n## Example\n~~~\n## Actual\n"), {"actual"})

    def test_duplicates_and_inline_formatting(self):
        ids = [h["id"] for h in headings("## A `point` and **line**\n## Same\n## Same\n## Same-1\n")]
        self.assertEqual(ids, ["a-point-and-line", "same", "same-1", "same-1-1"])

    def test_reported_definition_and_cross_reference_links(self):
        cases = [
            ("reference/caps-cross-reference.md", "earlier transformation entries",
             "elementary-motions-and-their-compositions"),
            ("reference/caps-cross-reference.md", "similarity notes",
             "similarity-enlargement-and-proportional-division-proofs"),
            ("chapters/foundations/02-angles-and-directions.md", "perpendicular",
             "perpendicular-lines"),
        ]
        for file, label, target in cases:
            with self.subTest(file=file, label=label):
                source = (ROOT / file).read_text(encoding="utf-8")
                self.assertRegex(source, re.escape(f"[{label}](#{target})"))
                # Simulate a reader which strips every custom HTML anchor.
                stripped = re.sub(r'<a\s+id="[^"]+"\s*></a>', "", source)
                self.assertIn(target, heading_ids(stripped))


if __name__ == "__main__":
    unittest.main()
