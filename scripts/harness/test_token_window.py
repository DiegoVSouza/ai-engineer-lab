import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from token_window import check


class TokenWindowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        policy = self.root / "shared/policies/groq-free-campaign.json"
        policy.parent.mkdir(parents=True)
        policy.write_text(json.dumps({"free_limits": {"tokens_per_day": 1000}}))

    def ledger(self, project, rows):
        path = self.root / f"projects/{project}/artifacts/evals/live/provider-usage.sqlite"
        path.parent.mkdir(parents=True)
        with closing(sqlite3.connect(path)) as db:
            db.execute("CREATE TABLE usage_events (attempt_id TEXT, event TEXT, reserved_at REAL, reserved_input INT,"
                       " reserved_output INT, actual_input INT, actual_output INT)")
            db.executemany("INSERT INTO usage_events VALUES (?,?,?,?,?,?,?)", rows)
            db.commit()

    def test_counts_actual_use_and_keeps_the_reservation_when_unknown(self):
        self.ledger("p01", [("a", "reserved", 100000.0, 500, 100, None, None),
                            ("a", "completed", 100000.0, 500, 100, 200, 50)])
        self.ledger("p02", [("b", "reserved", 100010.0, 300, 100, None, None)])
        result = check(self.root, need=300, now=100100.0)
        self.assertEqual((result["used"], result["limit"], result["ready"]), (650, 1000, True))

    def test_says_when_enough_of_the_window_has_rolled_off(self):
        self.ledger("p01", [("a", "reserved", 100000.0, 500, 100, None, None),
                            ("b", "reserved", 100500.0, 200, 100, None, None)])
        result = check(self.root, need=200, now=101000.0)
        self.assertFalse(result["ready"])
        self.assertEqual(result["ready_at_epoch"], 100000 + 86400 + 1)
        self.assertTrue(check(self.root, need=200, now=result["ready_at_epoch"])["ready"])

    def test_a_need_above_the_limit_is_never_ready(self):
        result = check(self.root, need=1001, now=1.0)
        self.assertEqual((result["ready"], result["ready_at_epoch"]), (False, None))


if __name__ == "__main__":
    unittest.main()
