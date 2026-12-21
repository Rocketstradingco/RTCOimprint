"""Tests for tools/memtool.py. Run: python -m unittest discover -s tests"""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import memtool  # noqa: E402


class MemtoolTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.env = {k: os.environ.get(k) for k in ("USERPROFILE", "HOME", "LOCALAPPDATA", "IMPRINT_HOME", "CODEX_HOME")}
        os.environ.update({"USERPROFILE": str(self.base), "HOME": str(self.base),
                           "LOCALAPPDATA": str(self.base / "lad")})
        os.environ.pop("IMPRINT_HOME", None); os.environ.pop("CODEX_HOME", None)
        memtool.POINTER = self.base / ".imprint-home"

    def tearDown(self):
        for k, v in self.env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        self.tmp.cleanup()

    def run_cmd(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = memtool.main(list(args))
        return code, out.getvalue() + err.getvalue()

    def home(self):
        return Path(memtool.POINTER.read_text().strip())

    def test_init_creates_home_and_tools(self):
        code, _ = self.run_cmd("init", "--name", "Nerve Center")
        self.assertEqual(code, 0)
        h = self.home()
        self.assertEqual(h.name, "nerve-center")
        for p in ("imprint.json", "STARTUP.md", "notes", "wip/done", "tools/memtool.py", "tools/dashboard/server.py",
                  "tools/terminal/terminal.ps1", "FIELD-NOTES.md", "ARCHITECTURE.md"):
            self.assertTrue((h / p).exists(), p)
        self.assertEqual(json.loads((h / "imprint.json").read_text())["name"], "Nerve Center")

    def test_init_twice_reuses_home(self):
        self.run_cmd("init", "--name", "Alpha")
        code, out = self.run_cmd("init", "--name", "Beta")
        self.assertEqual(code, 2)
        self.assertIn("already", out)
        code, _ = self.run_cmd("init", "--force")
        self.assertEqual(code, 0)
        self.assertEqual(self.home().name, "alpha")

    def test_notes_index_pinned_and_budget(self):
        self.run_cmd("init")
        self.run_cmd("new", "owner-profile", "--type", "owner", "--desc", "Who the owner is", "--body", "Sam.")
        self.run_cmd("new", "be-brief", "--type", "rule", "--desc", "Keep replies short", "--pinned",
                     "--body", "Short replies.")
        startup = (self.home() / "STARTUP.md").read_text(encoding="utf-8")
        self.assertIn("### be-brief", startup)          # pinned: full body
        self.assertIn("Short replies.", startup)
        self.assertIn("**owner-profile**: Who the owner is", startup)
        self.assertNotIn("Sam.", startup)               # unpinned: index line only

    def test_add_starter_notes_with_wildcard_and_check_clean(self):
        self.run_cmd("init")
        cwd = os.getcwd()
        try:
            os.chdir(ROOT)
            code, out = self.run_cmd("add", "imprint/starter-notes/*.md", "imprint/modules/notes/*.md")
        finally:
            os.chdir(cwd)
        self.assertEqual(code, 0, out)
        code, out = self.run_cmd("check")
        self.assertEqual(code, 0, out)
        size = len((self.home() / "STARTUP.md").read_bytes())
        self.assertLess(size, memtool.DEFAULT_BUDGET, "all starter rules together must fit the default budget")

    def test_check_flags_problems(self):
        self.run_cmd("init")
        self.run_cmd("new", "x", "--type", "fact", "--desc", "d" * 200, "--body", "see [[missing]]")
        (self.home() / "hosts.json").write_text("{broken", encoding="utf-8")
        code, out = self.run_cmd("check")
        self.assertEqual(code, 1)
        self.assertIn("description is 200 chars", out)
        self.assertIn("[[missing]]", out)
        self.assertIn("hosts.json", out)

    def test_wire_and_unwire_keep_other_content(self):
        self.run_cmd("init")
        claude = self.base / ".claude" / "CLAUDE.md"
        claude.parent.mkdir(parents=True)
        claude.write_text("# my own rules\nbe nice\n", encoding="utf-8")
        self.run_cmd("wire", "--claude", "--codex")
        text = claude.read_text(encoding="utf-8")
        self.assertIn("be nice", text)
        self.assertIn("@" + (self.home() / "STARTUP.md").as_posix(), text)
        codex = (self.base / ".codex" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("startup memory", codex)
        self.run_cmd("build")                            # rebuilding must not duplicate the block
        self.assertEqual(claude.read_text(encoding="utf-8").count("imprint:begin"), 1)
        self.run_cmd("wire", "--off")
        self.assertEqual(claude.read_text(encoding="utf-8").strip(), "# my own rules\nbe nice")

    def test_wip_lifecycle(self):
        self.run_cmd("init")
        self.run_cmd("wip", "start", "backup", "--title", "Nightly backup", "--next", "pick a drive")
        self.assertIn("**backup** (active)", (self.home() / "STARTUP.md").read_text(encoding="utf-8"))
        self.run_cmd("wip", "set", "backup", "--status", "paused")
        self.run_cmd("wip", "note", "backup", "chose D:")
        code, out = self.run_cmd("wip", "done", "backup", "--why", "ran twice")
        self.assertEqual(code, 0, out)
        self.assertTrue((self.home() / "wip" / "done" / "backup.md").exists())
        self.assertNotIn("backup", (self.home() / "STARTUP.md").read_text(encoding="utf-8"))

    def test_rename_and_rm(self):
        self.run_cmd("init", "--name", "Imprint")
        self.run_cmd("rename", "Hive")
        self.assertTrue((self.home() / "STARTUP.md").read_text(encoding="utf-8").startswith("# Hive"))
        self.run_cmd("new", "temp-note", "--type", "fact", "--desc", "temporary")
        self.run_cmd("rm", "temp-note")
        self.assertFalse((self.home() / "notes" / "temp-note.md").exists())
        self.assertTrue(any((self.home() / "notes" / ".trash").iterdir()))

    def test_say_appends_tab_separated_line(self):
        code, _ = self.run_cmd("say", "--no-open", "--kind", "level", "LEVEL 1", "go")
        self.assertEqual(code, 0)
        line = (self.base / "lad" / "imprint" / "comms.log").read_text(encoding="utf-8").strip()
        self.assertEqual(line.split("\t")[1:], ["level", "LEVEL 1 go"])

    def test_status_shape(self):
        self.run_cmd("init")
        s = memtool.status(self.home())
        for key in ("name", "notes", "startup_bytes", "budget_bytes", "wip", "problems", "agents"):
            self.assertIn(key, s)

    @unittest.skipUnless(os.name == "nt", "DPAPI is Windows-only")
    def test_secret_round_trip_is_encrypted(self):
        self.run_cmd("init")
        stdin = sys.stdin
        try:
            sys.stdin = io.StringIO("hunter2-value\n")
            code, out = self.run_cmd("secret", "set", "test-password")
        finally:
            sys.stdin = stdin
        self.assertEqual(code, 0, out)
        raw = (self.home() / "secrets" / "test-password.dpapi").read_bytes()
        self.assertNotIn(b"hunter2", raw)
        code, out = self.run_cmd("secret", "get", "test-password")
        self.assertEqual(out, "hunter2-value")
        self.run_cmd("secret", "del", "test-password")
        self.assertEqual(self.run_cmd("secret", "list")[1].strip(), "")

    def test_incidents_show_until_closed(self):
        self.run_cmd("init")
        self.run_cmd("incident", "open", "Backup drive missing", "--where", "this PC")
        startup = (self.home() / "STARTUP.md").read_text(encoding="utf-8")
        self.assertIn("#1", startup); self.assertIn("Backup drive missing", startup)
        self.assertEqual(len(memtool.status(self.home())["incidents"]), 1)
        code, out = self.run_cmd("incident", "close", "1", "--fix", "re-plugged")
        self.assertEqual(code, 0, out)
        self.assertNotIn("Backup drive missing", (self.home() / "STARTUP.md").read_text(encoding="utf-8"))
        self.assertIn("re-plugged", self.run_cmd("incident", "list", "--all")[1])

    def test_recall_finds_words_in_transcripts(self):
        proj = self.base / ".claude" / "projects" / "x"
        proj.mkdir(parents=True)
        rec = {"type": "user", "timestamp": "2026-01-02T03:04:05Z",
               "message": {"role": "user", "content": "we picked port 8420 because 8080 clashed with the printer"}}
        (proj / "s1.jsonl").write_text(json.dumps(rec) + "\n", encoding="utf-8")
        code, out = self.run_cmd("recall", "port", "printer")
        self.assertIn("8080 clashed", out)
        code, out = self.run_cmd("recall", "port", "nonexistentword")
        self.assertIn("nothing found", out)

    def test_say_quiet_kinds_do_not_pop(self):
        code, out = self.run_cmd("say", "--kind", "done", "level cleared")
        self.assertIn("no pop-up", out)

    def test_hold_zero_is_work_mode_and_a_question_ends_it(self):
        memtool.set_hold(0)
        self.assertEqual(memtool.get_hold(), 0)
        memtool.set_hold(5000)
        self.assertEqual(memtool.get_hold(), 600)            # timed holds stay clamped
        memtool.set_hold(0)
        self.run_cmd("say", "--kind", "ask", "--no-open", "which drive?")
        self.assertEqual(memtool.get_hold(), memtool.ASK_HOLD)

    def test_close_if_working_leaves_timed_popups(self):
        memtool.set_hold(8)
        code, out = self.run_cmd("terminal", "close", "--if-working")
        self.assertIn("left open", out)
        memtool.set_hold(0)
        code, out = self.run_cmd("terminal", "close", "--if-working")
        self.assertIn("already closed", out)                  # nothing running in the test

    def test_claude_stop_hook_added_once_and_removed(self):
        self.run_cmd("init")
        settings = self.base / ".claude" / "settings.json"
        settings.parent.mkdir(parents=True)
        mine = {"model": "x", "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "echo mine"}]}]}}
        settings.write_text(json.dumps(mine), encoding="utf-8")
        self.run_cmd("wire", "--claude")
        self.run_cmd("build")                                  # rebuilding must not add a second hook
        data = json.loads(settings.read_text(encoding="utf-8"))
        cmds = [x["command"] for g in data["hooks"]["Stop"] for x in g["hooks"]]
        self.assertEqual(len(cmds), 2)
        self.assertEqual(sum(memtool.HOOK_MARK in c for c in cmds), 1)
        self.run_cmd("wire", "--off")
        self.assertEqual(json.loads(settings.read_text(encoding="utf-8")), mine)

    def test_claude_hook_leaves_unparseable_settings_alone(self):
        self.run_cmd("init")
        settings = self.base / ".claude" / "settings.json"
        settings.parent.mkdir(parents=True)
        settings.write_text("{ not json", encoding="utf-8")
        code, out = self.run_cmd("wire", "--claude")
        self.assertIn("left", out)
        self.assertEqual(settings.read_text(encoding="utf-8"), "{ not json")


if __name__ == "__main__":
    unittest.main()
