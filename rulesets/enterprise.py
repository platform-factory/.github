"""Compare protected, authenticated exports. Offline only, no update operation."""

import argparse
import json
from pathlib import Path


def differences(rules, sources, required):
    """Compare effective rules and all referenced source rulesets, including inherited ones."""
    issues = []
    if not required:
        issues.append("no required checks specified")
    kinds = {r["type"] for r in rules}
    issues.extend(sorted({"deletion", "non_fast_forward"} - kinds))
    for rule in rules:
        key = str(rule["ruleset_id"])
        source = sources.get(key, {})
        if (
            str(source.get("id")) != key
            or source.get("enforcement") != "active"
            or source.get("bypass_actors") != []
        ):
            issues.append("source missing, inactive or permits bypass")
    reviews = [r["parameters"] for r in rules if r["type"] == "pull_request"]
    if not any(
        p.get("required_approving_review_count", 0) >= 1
        and p.get("require_code_owner_review") is True
        and p.get("dismiss_stale_reviews_on_push") is True
        and p.get("require_last_push_approval") is True
        for p in reviews
    ):
        issues.append("final independent owner review")
    checks = [r["parameters"] for r in rules if r["type"] == "required_status_checks"]
    trusted = {
        (c["context"], c["integration_id"])
        for p in checks
        if p.get("strict_required_status_checks_policy") is True
        for c in p["required_status_checks"]
    }
    for context, issuer in required.items():
        if type(issuer) is not int or issuer <= 0 or (context, issuer) not in trusted:
            issues.append(f"missing strict check or issuer: {context}")
    return sorted(set(issues))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for field in ("rules", "sources", "required"):
        cli.add_argument(field, type=Path)
    args = cli.parse_args()
    missing = differences(
        *(json.loads(path.read_text()) for path in vars(args).values())
    )
    print(json.dumps({"mode": "offline", "gaps": missing}))
    raise SystemExit(bool(missing))
