import re, unittest
from pathlib import Path
PAGE = Path(__file__).resolve().parent.parent / "site" / "index.html"
MEMORY_SUITE_SIZE = 6   # the memory format's suite; the page must cite it

class TestPageCitesCount(unittest.TestCase):
    def test_page_cites_memory_count(self):
        found = re.findall(r"(\d+) tests, CI", PAGE.read_text())
        self.assertTrue(found, "no count on the page")
        for k in found:
            self.assertEqual(int(k), MEMORY_SUITE_SIZE, f"page says {k} tests; memory suite has {MEMORY_SUITE_SIZE}")

if __name__ == "__main__":
    unittest.main()
