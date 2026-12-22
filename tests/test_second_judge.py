"""Tests for scripts/second_judge.py. A small fake stands in for the `claude` command."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "second_judge.py"

# Passes every text that contains "good", and costs 1 dollar. It keeps what it was sent.
FAKE = """#!{python}
import json, os, sys
text = sys.stdin.read()
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps([sys.argv[1:], text]) + "\\n")
if "broken" in text:
    sys.exit(1)
verdict = "PASS" if "good" in text else "FAIL"
print(json.dumps({{"total_cost_usd": 1.0,
                  "structured_output": {{"verdict": verdict, "reason": "because"}}}}))
"""


def grader(name, passed, text):
    return {"name": name, "passed": passed, "judgeVotes": [passed] * 3, "evidence": text}


def result(graders, case="draft-x"):
    rubrics = [{"name": "r1", "type": "llm", "config": {"criteria": "PASS if it is fine."}},
               {"name": "r2", "type": "llm", "config": {"criteria": "PASS if it is short."}},
               {"name": "exists", "type": "file_exists", "config": {}}]
    return {"cases": [{"name": case, "graders": rubrics, "arms": {"with": [{"graders": graders}]}}]}


class SecondJudgeTest(unittest.TestCase):
    def judge(self, data, *args):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            fake = folder / "claude"
            fake.write_text(FAKE.format(python=sys.executable))
            fake.chmod(0o755)
            (folder / "result.json").write_text(json.dumps(data))
            env = {**os.environ, "PATH": f"{folder}:{os.environ['PATH']}",
                   "FAKE_LOG": str(folder / "log")}
            done = subprocess.run(
                [sys.executable, str(SCRIPT), str(folder / "result.json"), "--model", "m",
                 "--output", str(folder / "out.json"), "-j", "1", *args],
                capture_output=True, text=True, env=env)
            log = folder / "log"
            calls = [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
            out = folder / "out.json"
            return done, json.loads(out.read_text()) if out.exists() else None, calls

    def test_reports_only_the_grades_that_differ(self):
        done, out, _ = self.judge(result([grader("r1", True, "good"), grader("r2", True, "bad")]))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual([g["grader"] for g in out["grades"] if g["differs"]], ["r2"])
        self.assertIn("2 grades, 1 differ", done.stdout)
        self.assertIn("draft-x with 1 r2", done.stdout)
        self.assertNotIn("draft-x with 1 r1", done.stdout)

    def test_output_does_not_say_who_gave_which_grade(self):
        done, _, _ = self.judge(result([grader("r1", True, "bad")]))
        self.assertNotIn("PASS", done.stdout)
        self.assertNotIn("FAIL", done.stdout)

    def test_second_judge_sees_rubric_and_text_but_not_the_first_grade(self):
        _, _, calls = self.judge(result([grader("r1", False, "some good text")]))
        (args, text), = calls
        self.assertIn("PASS if it is fine.", text)
        self.assertIn("some good text", text)
        self.assertNotIn("judgeVotes", text + " ".join(args))
        self.assertNotIn("draft-x", text + " ".join(args))

    def test_skips_graders_without_a_model(self):
        plain = {"name": "exists", "passed": True, "evidence": "x"}
        _, out, calls = self.judge(result([plain, grader("r1", True, "good")]))
        self.assertEqual(len(calls), 1)
        self.assertEqual([g["grader"] for g in out["grades"]], ["r1"])

    def test_case_filter(self):
        done, _, calls = self.judge(result([grader("r1", True, "good")], case="ask-x"),
                                    "--case", "draft-*")
        self.assertNotEqual(done.returncode, 0)
        self.assertEqual(calls, [])

    def test_stops_at_the_cost_ceiling_and_says_so(self):
        runs = [grader("r1", True, "good"), grader("r2", True, "good"), grader("r1", True, "good")]
        done, out, calls = self.judge(result(runs), "--max-cost-usd", "2")
        self.assertEqual(len(calls), 2)
        self.assertEqual(done.returncode, 2)
        self.assertIn("1 not graded", done.stdout)
        self.assertEqual(len(out["grades"]), 2)

    def test_a_failed_call_is_not_a_grade(self):
        done, out, _ = self.judge(result([grader("r1", True, "broken"), grader("r2", True, "good")]))
        self.assertEqual(done.returncode, 2)
        self.assertIn("1 not graded", done.stdout)
        self.assertEqual([g["grader"] for g in out["grades"]], ["r2"])


if __name__ == "__main__":
    unittest.main()
