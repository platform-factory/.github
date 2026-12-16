"""Compare protected, authenticated exports. Offline only, no update operation."""

import argparse
import json
from pathlib import Path


def _unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("Duplicate field in protection evidence")
        obj[key] = value
    return obj


def positive_id(value):
    return type(value) is int and value > 0


def differences(rules, sources, required):
    """Compare effective rules and all referenced source rulesets, including inherited ones."""
    issues = []
    if not required:
        issues.append("no required checks specified")
    kinds = {r["type"] for r in rules}
    issues.extend(sorted({"deletion", "non_fast_forward"} - kinds))
    for rule in rules:
        identifier = rule["ruleset_id"]
        key = str(identifier)
        source = sources.get(key, {})
        if (
            not positive_id(identifier)
            or not positive_id(source.get("id"))
            or source["id"] != identifier
            or source.get("enforcement") != "active"
            or source.get("bypass_actors") != []
        ):
            issues.append("source missing, inactive or permits bypass")
    reviews = [r["parameters"] for r in rules if r["type"] == "pull_request"]
    if not any(
        positive_id(p.get("required_approving_review_count"))
        and p.get("require_code_owner_review") is True
        and p.get("dismiss_stale_reviews_on_push") is True
        and p.get("require_last_push_approval") is True
        for p in reviews
    ):
        issues.append("final independent owner review")
    checks = [r["parameters"] for r in rules if r["type"] == "required_status_checks"]
    for context, issuer in required.items():
        matching = [
            c.get("integration_id")
            for p in checks
            if p.get("strict_required_status_checks_policy") is True
            for c in p["required_status_checks"]
            if c["context"] == context
        ]
        if (
            not isinstance(context, str)
            or not context.strip()
            or not positive_id(issuer)
            or not matching
            or any(not positive_id(app) or app != issuer for app in matching)
        ):
            issues.append(f"missing strict check or issuer: {context}")
    return sorted(set(issues))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for field in ("rules", "sources", "required"):
        cli.add_argument(field, type=Path)
    args = cli.parse_args()
    missing = differences(
        *(
            json.loads(path.read_text(), object_pairs_hook=_unique)
            for path in vars(args).values()
        )
    )
    print(json.dumps({"mode": "offline", "gaps": missing}))
    raise SystemExit(bool(missing))
