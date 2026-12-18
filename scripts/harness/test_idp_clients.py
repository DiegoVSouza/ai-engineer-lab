"""The browser OIDC client lists every front origin exactly, and nothing wider (lab ADR-001, SEC-002)."""
import importlib.util
import unittest
from unittest.mock import Mock
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("idp_clients", ROOT / "ops/stack/idp_clients.py")
idp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(idp)

PAGES = "https://supportops-console.pages.dev"
LOCAL = "http://localhost:48080"
ADMIN_TENANT = {"name": "tenant_id", "permissions": {"view": ["admin"], "edit": ["admin"]}}


class OriginParsing(unittest.TestCase):
    def test_single_origin_keeps_working(self):
        self.assertEqual(idp.parse_origins(LOCAL + "/"), [LOCAL])

    def test_several_origins_are_split_trimmed_and_deduplicated(self):
        self.assertEqual(idp.parse_origins(f" {PAGES} , {LOCAL},{PAGES}/ "), [PAGES, LOCAL])

    def test_unsafe_values_are_refused(self):
        for bad in ("*", "https://*.pages.dev", "https://a.example/app", "http://public.example", "ftp://a.example", "", " , "):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    idp.parse_origins(bad)


class ClientDocument(unittest.TestCase):
    def test_every_origin_gets_a_redirect_a_web_origin_and_a_logout_uri(self):
        doc = idp.client_document([PAGES, LOCAL])
        self.assertEqual(doc["redirectUris"], [PAGES + "/", LOCAL + "/"])
        self.assertEqual(doc["webOrigins"], [PAGES, LOCAL])
        self.assertEqual(doc["attributes"]["post.logout.redirect.uris"], f"{PAGES}/##{LOCAL}/")
        self.assertEqual(doc["rootUrl"], PAGES)

    def test_client_stays_public_pkce_without_direct_grants(self):
        doc = idp.client_document([PAGES])
        self.assertTrue(doc["publicClient"])
        self.assertFalse(doc["directAccessGrantsEnabled"])
        self.assertFalse(doc["implicitFlowEnabled"])
        self.assertEqual(doc["attributes"]["pkce.code.challenge.method"], "S256")

    def test_no_wildcard_ever_reaches_the_document(self):
        doc = idp.client_document([PAGES, LOCAL])
        self.assertNotIn("*", str(doc["redirectUris"]) + str(doc["webOrigins"]))


class DemoAccount(unittest.TestCase):
    def test_creates_a_scoped_account_then_adds_only_missing_roles(self):
        admin = Mock()
        user = {'id': 'demo-id', 'attributes': {'tenant_id': ['tenant-demo']}}
        agent, approver, visitor = ({'name': name} for name in idp.DEMO_ROLES)
        admin.call.side_effect = [
            {'attributes': []}, None, [], None, [{'id': 'demo-id'}], user, [agent, approver], None, visitor, [agent], None,
        ]
        idp.apply_demo_account(admin, 'synthetic-password')
        self.assertEqual(admin.call.call_args_list[1].args, ('PUT', '/users/profile', {'attributes': [ADMIN_TENANT]}))
        create = admin.call.call_args_list[3].args
        self.assertEqual(create[:2], ('POST', '/users'))
        self.assertEqual(create[2]['attributes'], {'tenant_id': ['tenant-demo']})
        self.assertEqual(admin.call.call_args.args, (
            'POST', '/users/demo-id/role-mappings/realm', [approver, visitor],
        ))

    def test_refuses_an_existing_demo_username_in_another_tenant(self):
        admin = Mock()
        admin.call.side_effect = [{'attributes': [ADMIN_TENANT]}, [{'id': 'old'}], {'attributes': {'tenant_id': ['tenant-a']}}]
        with self.assertRaisesRegex(RuntimeError, 'isolated demo tenant'):
            idp.apply_demo_account(admin, 'synthetic-password')
        self.assertEqual(admin.call.call_count, 3)

    def test_refuses_a_user_editable_tenant_attribute(self):
        admin = Mock()
        admin.call.return_value = {'attributes': [{'name': 'tenant_id', 'permissions': {'edit': ['admin', 'user']}}]}
        with self.assertRaisesRegex(RuntimeError, 'only by admins'):
            idp.apply_demo_account(admin, 'synthetic-password')
        admin.call.assert_called_once_with('GET', '/users/profile')


if __name__ == "__main__":
    unittest.main()
