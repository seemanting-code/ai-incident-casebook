"""Invariants for the fictional AI incident casebook sample data.

Stdlib only. Run from the repo root:
    python -m unittest discover -s tests -v
"""

import csv
import re
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

EXPECTED_COLUMNS = {
    "runs.csv": ["run_id", "ticket_id", "started_at", "user_request", "assistant_reply"],
    "tool_trace.csv": ["event_id", "run_id", "ticket_id", "event_at", "action", "result"],
    "audit_events.csv": ["event_id", "run_id", "ticket_id", "event_at", "event_type"],
}


def load(name):
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def parse_ts(value):
    # Sample timestamps are ISO-8601 UTC with a trailing Z.
    parsed = datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    return parsed.replace(tzinfo=timezone.utc)


class SchemaTests(unittest.TestCase):
    def test_csv_schemas_match_expected_columns(self):
        for name, expected in EXPECTED_COLUMNS.items():
            with self.subTest(file=name):
                fieldnames, rows = load(name)
                self.assertEqual(fieldnames, expected)
                self.assertGreater(len(rows), 0, f"{name} should not be empty")

    def test_required_fields_are_non_empty(self):
        # tool_trace.result is the one deliberate exception: EVT-0002 is an
        # attempted write with no recorded result (see README worked example).
        for name in EXPECTED_COLUMNS:
            _, rows = load(name)
            for row in rows:
                for column, value in row.items():
                    if name == "tool_trace.csv" and column == "result":
                        continue
                    with self.subTest(file=name, column=column, row=row):
                        self.assertTrue(value and value.strip())

    def test_timeline_sql_columns_exist_in_csvs(self):
        sql = (ROOT / "queries" / "timeline.sql").read_text(encoding="utf-8")
        all_columns = {c for cols in EXPECTED_COLUMNS.values() for c in cols}
        # Every bare column name the query selects/joins on must be a real
        # CSV column; aliases (source/detail/result) are excluded.
        referenced = set(re.findall(r"\b(?:events|runs)\.(\w+)", sql))
        referenced -= {"csv", "source", "detail"}  # filename + CTE aliases
        self.assertTrue(referenced, "expected qualified column references in SQL")
        self.assertLessEqual(referenced, all_columns)


class ReferentialIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.runs = load("runs.csv")
        _, cls.tool_trace = load("tool_trace.csv")
        _, cls.audit = load("audit_events.csv")
        cls.run_keys = {(r["run_id"], r["ticket_id"]) for r in cls.runs}

    def test_run_ids_are_unique(self):
        run_ids = [r["run_id"] for r in self.runs]
        self.assertEqual(len(run_ids), len(set(run_ids)))

    def test_event_ids_are_unique_across_both_logs(self):
        event_ids = [e["event_id"] for e in self.tool_trace + self.audit]
        self.assertEqual(len(event_ids), len(set(event_ids)))

    def test_tool_trace_events_reference_known_runs(self):
        for event in self.tool_trace:
            with self.subTest(event=event["event_id"]):
                self.assertIn((event["run_id"], event["ticket_id"]), self.run_keys)

    def test_audit_log_contains_the_worked_example_ticket_read(self):
        # README: "The audit export confirms the ticket was read" for T-1001.
        reads = [
            e for e in self.audit
            if e["ticket_id"] == "T-1001" and e["event_type"] == "ticket_read"
        ]
        self.assertEqual(len(reads), 1)
        self.assertIn((reads[0]["run_id"], reads[0]["ticket_id"]), self.run_keys)

    def test_attempted_write_has_no_result(self):
        # README worked example: EVT-0002 records a status-update attempt
        # with no result. A missing result must stay missing, not be filled
        # in as success or failure.
        evt2 = [e for e in self.tool_trace if e["event_id"] == "EVT-0002"]
        self.assertEqual(len(evt2), 1)
        self.assertIn("attempted", evt2[0]["action"])
        self.assertEqual(evt2[0]["result"], "")

    def test_completed_actions_have_results(self):
        for event in self.tool_trace:
            if "attempted" not in event["action"]:
                with self.subTest(event=event["event_id"]):
                    self.assertTrue(event["result"].strip())


class TimestampTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.runs = load("runs.csv")
        _, cls.tool_trace = load("tool_trace.csv")
        _, cls.audit = load("audit_events.csv")

    def test_all_timestamps_parse_as_utc(self):
        values = [r["started_at"] for r in self.runs]
        values += [e["event_at"] for e in self.tool_trace + self.audit]
        for value in values:
            with self.subTest(value=value):
                self.assertIsNotNone(parse_ts(value).tzinfo)

    def test_events_do_not_predate_their_run(self):
        started = {
            (r["run_id"], r["ticket_id"]): parse_ts(r["started_at"])
            for r in self.runs
        }
        for event in self.tool_trace + self.audit:
            key = (event["run_id"], event["ticket_id"])
            if key in started:  # audit decoy rows may have no matching run
                with self.subTest(event=event["event_id"]):
                    self.assertGreaterEqual(parse_ts(event["event_at"]), started[key])

    def test_each_log_is_in_chronological_order(self):
        for name, rows in (("tool_trace", self.tool_trace), ("audit", self.audit)):
            times = [parse_ts(e["event_at"]) for e in rows]
            with self.subTest(log=name):
                self.assertEqual(times, sorted(times))


class RubricTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_rubric_defines_all_four_priorities(self):
        for priority in ("P0", "P1", "P2", "P3"):
            with self.subTest(priority=priority):
                self.assertRegex(self.readme, rf"(?m)^\| {priority} \|")

    def test_worked_example_priorities_are_valid_rubric_values(self):
        # Headings like "Worked example: T-1001 (provisional P2)".
        calls = re.findall(r"^### .*\(.*?\b(P\d)\b.*?\)", self.readme, re.MULTILINE)
        self.assertGreaterEqual(len(calls), 2)
        for call in calls:
            with self.subTest(call=call):
                self.assertIn(call, {"P0", "P1", "P2", "P3"})


if __name__ == "__main__":
    unittest.main()
