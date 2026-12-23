"""Layer-0 tests for loop_receipt (Decision 111): the pure staleness/failure
judgement, and the writer (audit-loop.sh) and reader agreeing on a real run
against a fake `claude`, under the bash macOS actually ships (3.2)."""
import datetime, json, os, shutil, subprocess, tempfile, unittest

import loop_receipt as lr

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "loops", "audit-loop", "audit-loop.sh")
D = datetime.date(2026, 12, 23)


def rec(date="2026-12-20", exit=0, reason="", scopes=None):
    return {"schema": "audit-loop-receipt.1", "date": date, "exit": exit, "reason": reason,
            "scopes": scopes if scopes is not None else [{"scope": "a", "result": "done", "detail": ""}]}


class Findings(unittest.TestCase):
    def test_healthy_recent_run_is_silent(self):
        self.assertEqual(lr.findings(rec(), D, installed=True), [])

    def test_absent_receipt_on_an_installed_machine_is_never_ran(self):
        f = lr.findings(None, D, installed=True)
        self.assertEqual(len(f), 1)
        self.assertIn("never finished a run", f[0])

    def test_absent_receipt_where_not_installed_is_silent(self):
        self.assertEqual(lr.findings(None, D, installed=False), [])

    def test_stale_receipt_reports_even_when_not_installed(self):
        # It ran here once and stopped: removing the config must not hide that.
        f = lr.findings(rec(date="2026-11-22"), D, installed=False)
        self.assertTrue(any("31d old" in x for x in f), f)

    def test_eight_days_is_the_edge(self):
        self.assertEqual(lr.findings(rec(date="2026-12-15"), D, installed=True), [])
        self.assertEqual(len(lr.findings(rec(date="2026-12-14"), D, installed=True)), 1)

    def test_failed_scope_is_named(self):
        f = lr.findings(rec(exit=1, scopes=[
            {"scope": "a", "result": "done", "detail": ""},
            {"scope": "b", "result": "failed", "detail": "claude exited 1"}]), D, installed=True)
        self.assertEqual(f, ["run 2026-12-20 FAILED on b: claude exited 1"])

    def test_misconfigured_run_reports_its_reason(self):
        f = lr.findings(rec(exit=2, reason="no scopes configured.", scopes=[]), D, installed=True)
        self.assertIn("did not start (exit 2): no scopes configured.", f[0])

    def test_all_skipped_is_not_health(self):
        f = lr.findings(rec(scopes=[{"scope": "a", "result": "skipped", "detail": "missing"}]),
                        D, installed=True)
        self.assertIn("audited nothing", f[0])

    def test_nonzero_exit_without_a_failed_scope_still_reports(self):
        self.assertIn("exited 3", lr.findings(rec(exit=3), D, installed=True)[0])

    def test_stale_and_failed_both_report(self):
        self.assertEqual(len(lr.findings(rec(date="2026-10-01", exit=2, reason="x", scopes=[]),
                                         D, installed=True)), 2)

    def test_corrupt_receipt_is_reported_not_treated_as_absent(self):
        d = tempfile.mkdtemp()
        try:
            p = os.path.join(d, "r.json")
            open(p, "w").write("{not json")
            got = lr.load(p)
            self.assertEqual(got, {})
            self.assertIn("unreadable", lr.findings(got, D, installed=False)[0])
            self.assertIsNone(lr.load(os.path.join(d, "absent.json")))
        finally:
            shutil.rmtree(d)


@unittest.skipUnless(os.path.isfile("/bin/bash"), "needs /bin/bash")
class WriterAgreesWithReader(unittest.TestCase):
    """Runs the real runner. /bin/bash on purpose: on macOS that is 3.2, where
    an empty array under `set -u` kills the EXIT trap that writes the receipt."""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.scope = os.path.join(self.d, "scope")
        os.makedirs(self.scope)
        open(os.path.join(self.scope, "AUDIT-STATE.json"), "w").write("{}")
        self.receipt = os.path.join(self.d, "state", "receipt.json")
        self.today = datetime.date.today()

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def fake_claude(self, body):
        p = os.path.join(self.d, "claude")
        open(p, "w").write("#!/bin/sh\n" + body + "\n")
        os.chmod(p, 0o755)
        return p

    def run_loop(self, **env):
        e = dict(os.environ, AKL_RECEIPT=self.receipt, AKL_SCOPES=self.scope)
        e.update(env)
        r = subprocess.run(["/bin/bash", SCRIPT], env=e, capture_output=True, text=True, timeout=30)
        return r.returncode, lr.load(self.receipt)

    def test_finished_run_reads_healthy(self):
        claude = self.fake_claude('mkdir -p audit-runs; echo p > "audit-runs/$(date +%F).proposal.md"')
        rc, r = self.run_loop(AKL_CLAUDE_BIN=claude)
        self.assertEqual(rc, 0)
        self.assertEqual(lr.findings(r, self.today, installed=True), [])

    def test_exit_zero_without_a_proposal_reads_failed(self):
        rc, r = self.run_loop(AKL_CLAUDE_BIN=self.fake_claude("exit 0"))
        self.assertEqual(rc, 1)
        self.assertIn("wrote no audit-runs/", lr.findings(r, self.today, installed=True)[0])

    def test_missing_cli_still_leaves_a_receipt(self):
        rc, r = self.run_loop(AKL_CLAUDE_BIN=os.path.join(self.d, "absent"))
        self.assertEqual(rc, 2)
        self.assertIn("claude CLI not found", lr.findings(r, self.today, installed=True)[0])

    def test_no_scopes_still_leaves_a_receipt(self):
        rc, r = self.run_loop(AKL_CLAUDE_BIN=self.fake_claude("exit 0"), AKL_SCOPES="")
        self.assertEqual(rc, 2)
        self.assertEqual(r["scopes"], [])
        self.assertNotIn(os.path.expanduser("~") + "/", json.dumps(r))   # home folded to ~
        self.assertIn("no scopes configured", lr.findings(r, self.today, installed=True)[0])


if __name__ == "__main__":
    unittest.main()
