import sqlite3
import unittest
from unittest.mock import Mock
from run import deliver, event_target, validate


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.recipe = validate({"name": "Onboarding", "event": "device.enrolled",
                                "match": {"name": "Pilot"}, "steps": [
                                    {"assign_group": 3}, {"assign_profile": 2}, {"verify_app": "com.example"}]})
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)

    def test_paginated_verification_and_duplicate(self):
        event = {"type": "device.enrolled", "at": "2025-11-01T12:00:00Z", "data": {"device_id": 7}}
        target = event_target(self.recipe, event)
        request = Mock(side_effect=[{"data": {"id": 7, "attributes": {"name": "Pilot"}}}, None, None,
                                    {"data": [{"id": 10, "attributes": {}}], "has_more": True},
                                    {"data": [{"id": 12, "attributes": {"identifier": "com.example"}}], "has_more": False}])
        for _ in range(2):
            self.assertEqual(deliver(self.db, self.recipe, *target, request=request), "completed")
        self.assertEqual([call.args for call in request.call_args_list], [
            ("devices/7",), ("assignment_groups/3/devices/7", True),
            ("custom_configuration_profiles/2/devices/7", True), ("devices/7/installed_apps",),
            ("devices/7/installed_apps?starting_after=10",)])

    def test_filter_prevents_writes(self):
        request = Mock(return_value={"data": {"id": "7", "attributes": {}}})
        self.assertEqual(deliver(self.db, self.recipe, 7, request=request), "skipped")
        request.assert_called_once()

    def test_invalid_step_and_failed_delivery(self):
        with self.assertRaises(ValueError):
            validate(dict(self.recipe, steps=[{"assign_group": True}]))
        with self.assertRaises(OSError):
            deliver(self.db, self.recipe, 7, "unique", Mock(side_effect=OSError()))
        self.assertEqual(deliver(self.db, self.recipe, 7, "unique"), "failed")

    def test_custom_department_and_pending_inventory(self):
        recipe = dict(self.recipe, match={"custom.department": "Support"}, steps=[{"verify_app": "com.example"}])
        request = Mock(side_effect=[{"data": {"id": 7, "attributes": {}}},
                                    {"data": [{"id": "department", "attributes": {"value": "Support", "secret": False}}]},
                                    {"data": [], "has_more": False}])
        self.assertEqual(deliver(self.db, recipe, 7, request=request), "awaiting_app")

    def test_unrelated_event_ignored_and_missing_id_rejected(self):
        self.assertIsNone(event_target(self.recipe, {"type": "device.unenrolled", "data": {}}))
        with self.assertRaises(ValueError):
            event_target(self.recipe, {"type": "device.enrolled", "at": "2026-01-01T12:00:00Z", "data": {}})

    def test_cgi_requires_authenticated_post_and_valid_event(self):
        import json
        import os
        import subprocess
        import sys
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            recipe = Path(directory) / "rule.json"
            recipe.write_text(json.dumps(self.recipe))
            command = [sys.executable, str(Path(__file__).with_name("run.py")), str(recipe),
                       "--db", str(Path(directory) / "runs.sqlite"), "--cgi"]
            for principal, method, body, status in [
                ("", "POST", b"{}", "403"), ("sender", "GET", b"{}", "405"),
                ("sender", "POST", b"{", "400"),
                ("sender", "POST", b'{"type":"device.unenrolled","data":{}}', "204")
            ]:
                env = dict(os.environ, GATEWAY_INTERFACE="CGI/1.1", REMOTE_USER=principal,
                           REQUEST_METHOD=method, CONTENT_TYPE="application/json", CONTENT_LENGTH=str(len(body)))
                response = subprocess.run(command, input=body, capture_output=True, env=env, check=True)
                self.assertTrue(response.stdout.startswith(f"Status: {status}".encode()), response.stdout)
