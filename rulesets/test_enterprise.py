import unittest

from enterprise import differences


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
