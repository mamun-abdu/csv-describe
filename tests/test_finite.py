import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "describe.py"


class FiniteNumbersTest(unittest.TestCase):
    def run_csv(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.csv"
            path.write_text(text)
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(path)],
                capture_output=True, text=True, check=True,
            ).stdout

    def test_nan_and_inf_do_not_poison_stats(self):
        out = self.run_csv("score\n1\n2\n3\n4\n5\n6\n7\n8\nnan\ninf\n")
        self.assertIn("type: numeric", out)
        self.assertNotIn("nan", out.split("## score")[1])
        self.assertIn("mean: 4.5", out)
        self.assertIn("max: 8", out)

    def test_plain_numbers_still_numeric(self):
        out = self.run_csv("score\n72\n85\n91\n")
        self.assertIn("type: numeric", out)
        self.assertIn("median: 85", out)


if __name__ == "__main__":
    unittest.main()
