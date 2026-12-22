import json
from pathlib import Path
import unittest

import screen as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_incomplete_row(self):
        self.sample["loss"][0].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)

    def test_distinct_cells(self):
        result = model.analyze(self.sample)
        self.assertEqual(result["union_ha"],3)
        self.assertEqual(sum(result["by_reason_ha"].values()),5)


if __name__ == "__main__":
    unittest.main()
