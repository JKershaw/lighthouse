"""Offline tests for robots_gate's --stop-at-walls setting: python3 scripts/test_robots_gate.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from robots_gate import RobotsGate  # noqa: E402

URL = "https://example.org/page"


def gate(status, body=b"", **kw):
    g = RobotsGate("test", provider="anthropic", **kw)
    g.cache["https://example.org/robots.txt"] = {
        "robots_url": "https://example.org/robots.txt", "status": status, "sha256": "x",
        "truncated": False, "body": body}
    return g


class StopAtWalls(unittest.TestCase):
    def test_off_by_default(self):
        for st in (401, 403, 404, 429):
            ok, info = gate(st).check(URL)
            self.assertTrue(ok)
            self.assertEqual(info["reason"], "robots.txt answered %d: no rules" % st)
            self.assertTrue(info["keep_body"])

    def test_walls_refused_when_on(self):
        for st in (401, 403, 429):
            g = gate(st, stop_at_walls=True)
            ok, info = g.check(URL)
            self.assertFalse(ok)
            self.assertIn("a wall", info["reason"])
            self.assertFalse(info["keep_body"])
            self.assertFalse(g.may_keep(URL)[0])

    def test_everything_else_unchanged_when_on(self):
        for st, body in ((404, b""), (410, b""), (503, b""), ("error", b""),
                         (200, b"User-agent: *\nDisallow: /page\n"), (200, b"User-agent: *\nAllow: /\n")):
            self.assertEqual(gate(st, body).check(URL), gate(st, body, stop_at_walls=True).check(URL))
            self.assertEqual(gate(st, body).may_keep(URL), gate(st, body, stop_at_walls=True).may_keep(URL))


if __name__ == "__main__":
    unittest.main()
