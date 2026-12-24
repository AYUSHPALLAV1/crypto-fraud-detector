from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from evaluate_scores import evaluate


class ScoreTest(unittest.TestCase):
    def test_alignment_and_rejections(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            header = "txid,binary_label\n"
            train = folder / "train_top80.csv"
            train.write_text(header + "a,0\nb,1\n")
            (folder / "test_top80.csv").write_text(header + "c,0\nd,1\ne,1\n")
            scores = folder / "pred.csv"
            scores.write_text("txid,score\ne,.5\nc,.4\nd,.2\n")
            result = evaluate(folder, scores)
            self.assertEqual(result["confusion"], [[1, 0], [1, 1]])
            self.assertAlmostEqual(result["f1_at_half"], 2/3)
            self.assertAlmostEqual(result["average_precision"], 5/6)
            for bad in ("", "c,.4", "x,.2", "e,nan", "e,1.01"):
                scores.write_text("txid,score\nc,.4\nd,.5\n" + bad)
                with self.assertRaises(ValueError):
                    evaluate(folder, scores)
            train.write_text(header + "c,0\n")
            scores.write_text("txid,score\nc,.4\nd,.5\ne,.2\n")
            with self.assertRaises(ValueError):
                evaluate(folder, scores)
