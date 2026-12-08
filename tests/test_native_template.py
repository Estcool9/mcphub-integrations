import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class NativeTemplateTests(unittest.TestCase):
    def test_github_template_is_private_disabled_and_secret_free(self):
        template = json.loads((ROOT / "templates/github-personal.json").read_text())
        self.assertEqual(template["version"], "1.0")
        self.assertEqual(template["groups"], [])
        self.assertEqual(template["requiredEnvVars"], [])
        self.assertEqual(set(template["servers"]), {"github-personal"})
        self.assertEqual(template["servers"]["github-personal"], {
            "type": "streamable-http",
            "url": "https://api.githubcopilot.com/mcp/x/all",
            "enabled": False,
            "visibility": "private",
            "oauth": {"identityMode": "personal"},
        })
