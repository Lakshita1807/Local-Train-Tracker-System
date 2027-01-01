import importlib.util
from pathlib import Path
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tracker", HERE / "train miniproject.py")
tracker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tracker)


class TrackerTests(unittest.TestCase):
    def test_demo_lookup(self):
        dataset = tracker.TrainDataset(HERE / "train_data.csv")
        self.assertIn("Simulated Local A", tracker.Train("DEMO001", dataset).get_summary())
        for number in ("missing", "", "x" * 65):
            with self.subTest(number=number):
                with self.assertRaises(ValueError):
                    dataset.get_train_data(number)

    def test_rejects_bad_csv_and_oversize(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "data.csv"
            path.write_text("wrong_column\n1\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                tracker.TrainDataset(path)
            with path.open("wb") as file:
                file.truncate(tracker.MAX_CSV_BYTES + 1)
            with self.assertRaises(ValueError):
                tracker.TrainDataset(path)

    def test_preserves_leading_zero_and_rejects_duplicates(self):
        sample = (HERE / "train_data.csv").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "data.csv"
            path.write_text(sample.replace("DEMO001", "001"), encoding="utf-8")
            dataset = tracker.TrainDataset(path)
            self.assertEqual(tracker.Train("001", dataset).number, "001")
            path.write_text(sample.replace("DEMO002", "DEMO001"), encoding="utf-8")
            with self.assertRaises(ValueError):
                tracker.TrainDataset(path)


if __name__ == "__main__":
    unittest.main()
