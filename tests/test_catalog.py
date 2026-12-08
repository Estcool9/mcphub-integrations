import copy
import unittest
from scripts.catalog import CatalogError, load, validate_manifest, plan, normalize_hub, register


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load()
        self.github = self.catalog["github"]

    def test_manifest_count(self):
        self.assertEqual(set(self.catalog), {"github", "google-workspace", "overleaf"})

    def test_plan_disabled_private(self):
        p = plan(self.github)["payload"]["config"]
        self.assertIs(p["enabled"], False)
        self.assertEqual(p["visibility"], "private")
        self.assertEqual(p["oauth"], {"identityMode": "personal"})
        self.assertEqual(p["url"], "https://api.githubcopilot.com/mcp/x/all")
        self.assertNotIn("headers", p)

    def test_unsafe_configs_rejected(self):
        for key, value in [("enabled", True), ("enabled", 0), ("visibility", "public"), ("url", "https://example.org/mcp"), ("oauth", {"identityMode": "shared"}), ("headers", {"Authorization": "example"})]:
            with self.subTest(key=key):
                m = copy.deepcopy(self.github)
                m["registration"][key] = value
                with self.assertRaises(CatalogError):
                    validate_manifest(m)

    def test_path_traversal(self):
        m = copy.deepcopy(self.github)
        m["instructions"] = "../README.md"
        with self.assertRaises(CatalogError):
            validate_manifest(m)

    def test_bad_revision(self):
        m = copy.deepcopy(self.catalog["overleaf"])
        m["revision"] = "main"
        with self.assertRaises(CatalogError):
            validate_manifest(m)

    def test_hub_url(self):
        self.assertEqual(normalize_hub("https://hub.example.org/"), "https://hub.example.org")
        self.assertEqual(normalize_hub("http://127.0.0.1:3000"), "http://127.0.0.1:3000")
        for url in ["http://hub.example.org", "https://user:pass@hub.example.org", "https://hub.example.org/path", "https://hub.example.org?x=y", "file:///etc/passwd"]:
            with self.assertRaises(CatalogError):
                normalize_hub(url)

    def test_dry_run_never_calls_api(self):
        def blocked(*args):
            self.fail("Dry run called API or prompted")
        p = register(self.github, "https://hub.example.org", "github", request=blocked, prompt=blocked, confirm=blocked)
        self.assertIn("payload", p)

    def test_registration_create_only(self):
        calls = []
        def request(origin, token, method, path, body=None):
            calls.append((method, path, body))
            return 404 if method == "GET" else 201
        out = register(self.github, "https://hub.example.org", "github", True, request, lambda _: "test", lambda _: "CREATE github")
        self.assertEqual([x[0] for x in calls], ["GET", "POST"])
        self.assertFalse(out["enabled"])
        self.assertEqual(calls[-1][2], plan(self.github)["payload"])

    def test_existing_server_no_post(self):
        methods = []
        def request(origin, token, method, path, body=None):
            methods.append(method)
            return 200
        with self.assertRaises(CatalogError):
            register(self.github, "https://hub.example.org", "github", True, request, lambda _: "test", lambda _: "CREATE github")
        self.assertEqual(methods, ["GET"])

    def test_cancel_no_api(self):
        with self.assertRaises(CatalogError):
            register(self.github, "https://hub.example.org", "github", True, lambda *a: self.fail("API called"), lambda _: "test", lambda _: "no")

    def test_other_integrations_not_registered(self):
        for name in ("overleaf", "google-workspace"):
            with self.assertRaises(CatalogError):
                register(self.catalog[name], "https://hub.example.org", name)

    def test_invalid_name(self):
        with self.assertRaises(CatalogError):
            plan(self.github, "../bad")

    def test_failed_write_not_replayed(self):
        methods = []
        def request(origin, token, method, path, body=None):
            methods.append(method)
            if method == "GET":
                return 404
            raise CatalogError("ambiguous response")
        with self.assertRaises(CatalogError):
            register(self.github, "https://hub.example.org", "github", True, request, lambda _: "test", lambda _: "CREATE github")
        self.assertEqual(methods, ["GET", "POST"])


if __name__ == "__main__":
    unittest.main()
