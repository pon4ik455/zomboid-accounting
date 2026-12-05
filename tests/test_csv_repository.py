import csv
import tempfile
import unittest
from pathlib import Path
from zomboid_accounting import CsvItemRepository

class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "items.csv"
        rows = [
            [1, "Hammer", "Tool", "Mint", 10],
            [2, "Nails", "Fasteners", "Good", 450],
            [2, "Nails", "Fasteners", "Bad", 100],
            [3, "Water Bottle", "Supply", "Good", 5],
        ]
        with self.path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Name", "Type", "Condition", "Amount"])
            writer.writerows(rows)
        self.repo = CsvItemRepository(self.path)

    def tearDown(self):
        self.tmp.cleanup()

    def test_load(self):
        self.assertEqual(self.repo.total_items, 4)

    def test_pagination(self):
        self.assertEqual(len(self.repo.get_page(1, 2)), 2)
        self.assertEqual([x.id for x in self.repo.get_page(2, 2)], [2, 3])
        self.assertEqual(self.repo.get_page(3, 2), [])

    def test_invalid_pagination(self):
        with self.assertRaises(ValueError):
            self.repo.get_page(0, 10)

    def test_get_by_id_and_duplicates(self):
        self.assertEqual(self.repo.get_by_id(1).name, "Hammer")
        self.assertEqual(len(self.repo.search_by_id(2)), 2)
        self.assertIsNone(self.repo.get_by_id(999))

    def test_name_search(self):
        self.assertEqual(len(self.repo.search_by_name("NAI")), 2)
        self.assertEqual(self.repo.search_by_name("missing"), [])

    def test_percentages_all(self):
        self.assertEqual(self.repo.condition_percentages(),
                         {"Bad": 25.0, "Good": 50.0, "Mint": 25.0})

    def test_percentages_by_name(self):
        self.assertEqual(self.repo.condition_percentages("nails"),
                         {"Bad": 50.0, "Good": 50.0})

    def test_empty_statistics(self):
        self.assertEqual(self.repo.condition_percentages("missing"), {})

if __name__ == "__main__":
    unittest.main()
