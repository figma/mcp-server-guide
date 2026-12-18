import runpy
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "extract_key_frames.py"
match_frames_to_scores = runpy.run_path(str(SCRIPT))["match_frames_to_scores"]


class MatchFramesToScoresTests(unittest.TestCase):
    def test_scene_change_only_marks_its_own_frame(self):
        frames = match_frames_to_scores(
            ["before.jpg", "cut.jpg", "after.jpg"],
            {0.0: 0.0, 1.0: 0.9, 2.0: 0.1},
            fps=1,
            threshold=0.25,
        )

        self.assertEqual([f["scene_score"] for f in frames], [0.0, 0.9, 0.1])
        self.assertEqual([f["index"] for f in frames if f["is_key_frame"]], [1])

    def test_rounded_timestamps_and_missing_scores(self):
        frames = match_frames_to_scores(
            ["first.jpg", "second.jpg", "third.jpg"],
            {0.333333: 0.25, 0.666667: 0.1},
            fps=3,
            threshold=0.25,
        )

        self.assertEqual([f["scene_score"] for f in frames], [0.0, 0.25, 0.1])
        self.assertEqual([f["index"] for f in frames if f["is_key_frame"]], [1])


if __name__ == "__main__":
    unittest.main()
