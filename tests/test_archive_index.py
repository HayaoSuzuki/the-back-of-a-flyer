import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from hooks.archive_index import on_page_markdown


class ArchiveIndexTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.docs = Path(directory.name)

    def render(self, src_path="index.md"):
        page = SimpleNamespace(file=SimpleNamespace(src_path=src_path))
        return on_page_markdown("<!-- archive-index -->", page, {"docs_dir": str(self.docs)}, None)

    def add(self, relative):
        path = self.docs / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# テスト\n", encoding="utf-8")

    def test_empty_archive(self):
        self.assertIn("まだニュースはありません", self.render())

    def test_newest_first_grouped_by_year(self):
        for path in (
            "daily/2026/2026-01-01.md",
            "daily/2025/2025-12-31.md",
            "daily/2026/2026-12-13.md",
        ):
            self.add(path)
        result = self.render()
        self.assertLess(result.index("2026-12-13"), result.index("2026-01-01"))
        self.assertLess(result.index("2026-01-01"), result.index("2025-12-31"))
        self.assertIn("## 2025年", result)
        self.assertIn("[2026-12-13](daily/2026/2026-12-13.md)", result)

    def test_reject_invalid_archive_path(self):
        for path in ("daily/2025/2026-01-01.md", "daily/2026/2026-02-30.md"):
            with self.subTest(path=path):
                self.add(path)
                with self.assertRaisesRegex(ValueError, path):
                    self.render()
                (self.docs / path).unlink()

    def test_leaves_other_pages_unchanged(self):
        self.assertEqual(self.render("daily/2026/2026-12-13.md"), "<!-- archive-index -->")


if __name__ == "__main__":
    unittest.main()
