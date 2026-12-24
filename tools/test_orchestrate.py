"""Offline integration checks for the research runner. No provider calls."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import orchestrate as runner


class ResearchRound(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.runs = self.root / ".hodge-runs"
        self.calls = []
        self.failure = None
        self.enterContext(patch.object(runner, "ROOT", self.root))
        self.enterContext(patch.object(runner, "RUNS", self.runs))
        self.enterContext(patch.object(runner, "git", lambda *args: args[-1]))
        self.enterContext(patch.object(runner.shutil, "which", lambda tool: tool))
        self.enterContext(patch.dict(os.environ, {}, clear=True))
        self.enterContext(patch.object(subprocess, "run", self.fake_cli))

    def fake_cli(self, command, **kwargs):
        if command[1] == "auth":
            output = json.dumps(dict(loggedIn=True, authMethod="claude.ai",
                                     apiProvider="firstParty"))
        elif command[1] == "login":
            output = "Logged in using ChatGPT"
        else:
            self.calls.append((command, kwargs["input"]))
            if self.failure == len(self.calls):
                return subprocess.CompletedProcess(command, 1, "", "")
            output = f"answer-{len(self.calls)}"
            if command[0] == "claude":
                output = json.dumps(dict(subtype="success", result=output))
        return subprocess.CompletedProcess(command, 0, output, "")

    def cli(self, *args):
        with patch.object(sys, "argv", ["orchestrate.py", *args]):
            runner.main()

    def test_routes_and_dependencies(self):
        for mode, expected in (("chatgpt", ["codex"] * 3), ("claude", ["claude"] * 3),
                               ("hybrid", ["claude", "codex", "claude"])):
            self.calls.clear()
            self.cli("--mode", mode, "--execute", "--task", "Check lemma X.")
            self.assertEqual([cmd[0] for cmd, _ in self.calls], expected)
            self.assertIn("Check lemma X.", self.calls[0][1])
            self.assertIn("answer-1", self.calls[1][1])
            self.assertIn("answer-2", self.calls[2][1])
            self.assertIn("answer-1", self.calls[2][1])

    def test_manual_round_and_changed_input(self):
        self.cli("--mode", "hybrid")
        folder, = self.runs.iterdir()
        self.assertTrue((folder / "1-draft.prompt.md").exists())
        draft = folder / "1-draft.md"
        draft.write_text("manual proof")
        self.cli("--resume", folder.name)
        self.assertIn("manual proof", (folder / "2-review.prompt.md").read_text())
        draft.write_text("changed proof")
        with self.assertRaisesRegex(SystemExit, "Inputs changed"):
            self.cli("--resume", folder.name)
        self.assertFalse(self.calls)

    def test_resume_failed_review(self):
        self.failure = 2
        with self.assertRaisesRegex(SystemExit, "exited"):
            self.cli("--mode", "hybrid", "--execute")
        folder, = self.runs.iterdir()
        self.assertFalse((folder / "2-review.md").exists())
        self.cli("--resume", folder.name, "--execute")
        self.cli("--resume", folder.name, "--execute")
        self.assertEqual([cmd[0] for cmd, _ in self.calls],
                         ["claude", "codex", "codex", "claude"])
        self.assertEqual((folder / "3-revision.md").read_text(), "answer-4\n")

    def test_claude_safeguard_refusal_is_not_a_draft(self):
        message = "API Error: safeguards flagged this message for a cybersecurity topic."
        failure = subprocess.CompletedProcess([], 1, json.dumps(
            dict(subtype="success", is_error=True, result=message)), "")
        with patch.object(runner, "preflight"), patch.object(subprocess, "run",
                                                             return_value=failure) as call:
            with self.assertRaisesRegex(SystemExit, "safeguards.*cybersecurity"):
                self.cli("--mode", "claude", "--execute")
        self.assertEqual(call.call_count, 1)
        folder, = self.runs.iterdir()
        self.assertFalse((folder / "1-draft.md").exists())

    def test_preflight_before_generation(self):
        os.environ["OPENAI_API_KEY"] = "fixture"
        with self.assertRaisesRegex(SystemExit, "subscription environment"):
            self.cli("--mode", "hybrid", "--execute")
        self.assertFalse(self.calls)


if __name__ == "__main__":
    unittest.main(buffer=True)
