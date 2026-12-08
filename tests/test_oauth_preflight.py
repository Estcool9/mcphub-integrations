import json
import unittest

from scripts.check_oauth_endpoint import CheckError, check, well_known


ENDPOINT = "https://mcp.example.org/mcp/overleaf"
ISSUER = "https://auth.example.org/"


class OAuthPreflightTests(unittest.TestCase):
    def fixture(self):
        return {
            ENDPOINT: (401, {"WWW-Authenticate": 'Bearer resource_metadata="https://mcp.example.org/.well-known/oauth-protected-resource/mcp/overleaf"'}, {}),
            well_known(ENDPOINT, "oauth-protected-resource"): (200, {}, {"resource": ENDPOINT, "authorization_servers": [ISSUER]}),
            well_known(ISSUER, "oauth-authorization-server"): (200, {}, {
                "issuer": ISSUER, "authorization_endpoint": ISSUER + "authorize",
                "token_endpoint": ISSUER + "token", "registration_endpoint": ISSUER + "register",
                "code_challenge_methods_supported": ["S256"], "response_types_supported": ["code"],
                "grant_types_supported": ["authorization_code", "refresh_token"],
            }),
        }

    def run_fixture(self, data):
        visited = []
        def fetch(url, body=None):
            visited.append(url)
            status, headers, value = data[url]
            return status, headers, json.dumps(value).encode()
        result = check(ENDPOINT, ISSUER, fetch)
        self.assertEqual(len(visited), 3)
        return result

    def test_valid(self):
        self.assertTrue(self.run_fixture(self.fixture())["pkce_s256"])

    def test_anonymous_access(self):
        d = self.fixture()
        d[ENDPOINT] = (200, {}, {})
        with self.assertRaises(CheckError):
            self.run_fixture(d)

    def test_resource_mismatch(self):
        d = self.fixture()
        d[well_known(ENDPOINT, "oauth-protected-resource")][2]["resource"] += "/"
        with self.assertRaises(CheckError):
            self.run_fixture(d)

    def test_issuer_mismatch(self):
        d = self.fixture()
        d[well_known(ISSUER, "oauth-authorization-server")][2]["issuer"] = ISSUER.rstrip("/")
        with self.assertRaises(CheckError):
            self.run_fixture(d)

    def test_pkce_missing(self):
        d = self.fixture()
        d[well_known(ISSUER, "oauth-authorization-server")][2]["code_challenge_methods_supported"] = ["plain"]
        with self.assertRaises(CheckError):
            self.run_fixture(d)

    def test_external_metadata_not_followed(self):
        d = self.fixture()
        d[ENDPOINT] = (401, {"WWW-Authenticate": 'Bearer resource_metadata="https://unexpected.example.org/metadata"'}, {})
        with self.assertRaises(CheckError):
            self.run_fixture(d)

    def test_insecure_url(self):
        with self.assertRaises(CheckError):
            check("http://mcp.example.org/mcp", ISSUER)


if __name__ == "__main__":
    unittest.main()
