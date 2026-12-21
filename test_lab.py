"""Run from the repository root with python -m unittest -v."""
import sqlite3
import unittest
from pathlib import Path

from python.metrics.precision_recall import precision_recall


class MetricsTests(unittest.TestCase):
    def test_threshold_is_inclusive(self):
        data = [(1, 0.5), (0, 0.8), (1, 0.2), (1, 0.9)]
        self.assertEqual(precision_recall(data), (2/3, 2/3))
        self.assertEqual(precision_recall(data, 0.9), (1.0, 1/3))

    def test_undefined_ratios(self):
        self.assertEqual(precision_recall([]), (None, None))
        self.assertEqual(precision_recall([(1, 0.1)]), (None, 0))
        self.assertEqual(precision_recall([(0, 0.8)]), (0, None))

    def test_invalid_input(self):
        for pair in [(2, 0.3), (1, -0.1), (0, 1.1)]:
            with self.assertRaises(ValueError):
                precision_recall([pair])


class QueryTests(unittest.TestCase):
    def test_shop_completion(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.executescript("""
            CREATE TABLE shops(id INTEGER PRIMARY KEY, name TEXT);
            CREATE TABLE orders(id INTEGER PRIMARY KEY, shop_id INTEGER, status TEXT);
            INSERT INTO shops VALUES (1,'Lotus'), (2,'Mint'), (3,'Lotus');
            INSERT INTO orders VALUES (1,1,'delivered'), (2,1,'cancelled'),
              (3,1,'delivered'), (4,3,'cancelled');
        """)
        query = Path("sql/aggregation/completion.sql").read_text(encoding="utf-8")
        self.assertEqual(db.execute(query).fetchall(), [
            ("Lotus", 3, 2, 66.7), ("Mint", 0, 0, None), ("Lotus", 1, 0, 0.0)
        ])
