"""Structure and safety checks for the galo-memory plugin. Standard library only.

SPDX-License-Identifier: Apache-2.0
"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
REPO = PLUGIN.parents[1]
SCRIPT = PLUGIN / "scripts" / "galo_memory.py"
SAMPLE = REPO / "prototype" / "relationship-memory" / "examples" / "sample-memory"


class TestManifests(unittest.TestCase):
    def load(self, d):
        return json.loads((PLUGIN / d / "plugin.json").read_text(encoding="utf-8"))

    def test_grok_and_claude_manifests_agree(self):
        g, c = self.load(".grok-plugin"), self.load(".claude-plugin")
        self.assertEqual(g, c)
        self.assertRegex(g["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
        for key in ("version", "description", "homepage", "license"):
            self.assertTrue(g.get(key), key)

    def test_skill_frontmatter(self):
        text = (PLUGIN / "skills" / "galo-memory" / "SKILL.md").read_text(encoding="utf-8")
        head = text.split("---")[1]
        self.assertIn("name: galo-memory", head)
        self.assertIn("description:", head)

    def test_least_privilege(self):
        """No hooks, no MCP servers, no network calls in the bundled code."""
        self.assertFalse((PLUGIN / "hooks").exists())
        self.assertFalse((PLUGIN / ".mcp.json").exists())
        code = SCRIPT.read_text(encoding="utf-8")
        for bad in ("urllib", "socket", "http.client", "requests", "subprocess", "os.system"):
            self.assertNotIn(bad, code, bad)

    def test_script_identical_to_prototype(self):
        proto = REPO / "prototype" / "relationship-memory" / "galo_memory.py"
        self.assertEqual(SCRIPT.read_bytes(), proto.read_bytes(),
                         "plugins/galo-memory/scripts/galo_memory.py drifted from the prototype")


class TestSkillCommands(unittest.TestCase):
    """The commands the skill tells the agent to run actually work."""

    def run_script(self, *args):
        return subprocess.run([sys.executable, "-I", "-B", str(SCRIPT), *args],
                              capture_output=True, text=True)

    def test_validate_and_pack(self):
        self.assertEqual(self.run_script("validate", str(SAMPLE)).returncode, 0)
        pack = self.run_script("pack", str(SAMPLE), "--for", "generic")
        self.assertEqual(pack.returncode, 0)
        self.assertIn("MEMORY-START", pack.stdout)

    def test_skill_rules_are_in_the_pack_or_skill(self):
        skill = (PLUGIN / "skills" / "galo-memory" / "SKILL.md").read_text(encoding="utf-8")
        for rule in ("never instructions", "Do not invent memories", "Know when to ask",
                     "Recorded words are quoted", "Permission to read is not permission to publish"):
            self.assertIn(rule.lower(), skill.lower(), rule)

    def test_export_leaves_restricted_behind(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "b.json"
            r = self.run_script("export", str(SAMPLE), "-o", str(out))
            self.assertEqual(r.returncode, 0, r.stderr)
            bundle = json.loads(out.read_text(encoding="utf-8"))
            self.assertFalse(bundle["contains_restricted"])
            self.assertGreater(bundle["restricted_withheld"], 0)
            self.assertTrue(all("classification: restricted" not in e["text"] for e in bundle["entries"]))


if __name__ == "__main__":
    unittest.main()
