import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from game.results import save_result
from game.session import Session


class ResultTests(unittest.TestCase):
    def test_distinct_files_and_session_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "results"
            game = Session(3, "hard")
            for state, outcome in [("playing", "interrupted"), ("won", "won"), ("lost", "lost")]:
                game.state = state
                path = save_result(game, "Аня", 3, folder)
                item = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(item["player"], "Аня")
                self.assertEqual(item["outcome"], outcome)
                self.assertEqual(item["difficulty"], "hard")
                self.assertEqual((item["lives_at_start"], item["lives_left"]), (3, 3))
                self.assertEqual((item["score"], item["serves"]), (0, 0))
                self.assertIsNotNone(datetime.fromisoformat(item["finished_at"]).tzinfo)
            self.assertEqual(len(list(folder.glob("*.json"))), 3)
            self.assertFalse(list(folder.glob("*.tmp")))
