import json
import unittest

from enterprise import _unique, differences


class Protection(unittest.TestCase):
    def test_strict_checks_and_review(self):
        sources = {"1": {"id": 1, "enforcement": "active", "bypass_actors": []}}
        required = {"render and refuse": 15368}
        review = {
            "required_approving_review_count": 1,
            "require_code_owner_review": True,
            "dismiss_stale_reviews_on_push": True,
            "require_last_push_approval": True,
        }
        checks = {
            "strict_required_status_checks_policy": True,
            "required_status_checks": [
                {"context": "render and refuse", "integration_id": 15368}
            ],
        }
        rules = [
            {"type": kind, "ruleset_id": 1, "parameters": parameters}
            for kind, parameters in (
                ("non_fast_forward", {}),
                ("deletion", {}),
                ("pull_request", review),
                ("required_status_checks", checks),
            )
        ]
        self.assertEqual(differences(rules, sources, required), [])
        for value in (True, 1.0):
            review["required_approving_review_count"] = value
            self.assertTrue(differences(rules, sources, required))
            review["required_approving_review_count"] = 1
            sources["1"]["id"] = value
            self.assertTrue(differences(rules, sources, required))
            sources["1"]["id"] = 1
        rows = checks["required_status_checks"]
        rows.append({"context": "render and refuse", "integration_id": 2})
        self.assertTrue(differences(rules, sources, required))
        rows.pop()
        rows[0]["integration_id"] = 15368.0
        self.assertTrue(differences(rules, sources, required))
        rows[0]["integration_id"] = 15368
        self.assertTrue(differences(rules, sources, {"render and refuse": 2}))
        self.assertTrue(differences(rules, {}, required))
        self.assertTrue(differences(rules[:-1], sources, required))
        review["required_approving_review_count"] = 0
        self.assertEqual(
            differences(rules, sources, required), ["final independent owner review"]
        )
        review["required_approving_review_count"] = 1
        sources["1"]["bypass_actors"] = ["sample"]
        self.assertEqual(
            differences(rules, sources, required),
            ["source missing, inactive or permits bypass"],
        )

    def test_duplicate_export_keys_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate field"):
            json.loads('{"required": 12, "required": 34}', object_pairs_hook=_unique)
