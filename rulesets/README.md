# Ruleset records

The JSON of a repository's ruleset, recorded by hand as `gh api` returns it,
before and after each change (ADR-0021 §10). It lives here, in a repo other
than the one whose rules it describes. With one human, the record and the
rules have the same author, so the ruleset history endpoint is the read that
does not depend on this record:

    gh api repos/platform-factory/<repo>/rulesets/<id>/history

Files are named `<UTC time>-<step>-<before|after|history>-<change>.json`.

## edge-config, ruleset 20204888 (`main-protection`)

| Step | Change | History version |
|---|---|---|
| 01 → 02 | C-09: required reviewers, team `security`, one approval, `external/**` | 45124681 → 55281350 |
| 03 → 04 | C-10: `route files` (GitHub Actions) becomes a required status check, after it failed on #10–#17 and passed on #6–#9 | 55281350 → 55281693 |
| 05 → 06 → 08 | C-13's flip, 2026-11-03: the `security` approval for `external/**` lifted at 19:10:50Z so edge-config#7 could merge without `--admin` (merged 19:10:58Z, `b1c3f99`), and restored at 19:11:00Z; 08 equals 05. One person cannot give the approval (C-09) | 55281693 → 56118778 → 56118811 |
| 09 → 10 | ADR-0023 §2's guard, 2026-11-11: `.github/**` added to the `security` team's required-review patterns, beside `external/**`, so a pull request that edits the workflow producing `route files` needs the approval. Read on edge-config#19 afterwards: CLEAN before, BLOCKED with `security` requested after | 56118811 → 57378541 |

## svc-hello

*2026-11-29:* The files under `rulesets/svc-hello/` were recorded for M4 on
2026-11-15: `class-wall` (27338953) created, disabled (history version
57915025), and `go-test` made a required check in `main-protection`
(20204893; 45124685 → 57915741). They are records of a milestone dropped
before it was switched on
([entry](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/m4-factory-slice.md)).
`class-wall` stays disabled and is not deleted; read on 2026-11-29, neither
history has a later version. This note changes no ruleset, so it adds no
JSON.

## Compare a proposed enterprise baseline

From a trusted installation, export the effective rules for main, each source
ruleset keyed by decimal ID with its bypass actors, and a separately approved
map of check names to numeric App IDs. Run the following from the organization
defaults repository. The command reports missing requirements and exits nonzero
on drift. Never use the candidate branch for validator code or mandatory inputs.

```sh
python3 -B rulesets/enterprise.py effective.json sources.json required.json
```

Start with the following GitHub Actions jobs (App ID 15368 for GitHub.com).
Confirm names and issuers in a disposable installation before requiring them.
Preserve additional existing checks. An independent security integration must
also verify the policy approval quorum and trust pins. A workflow with a matching
name alone cannot prove which workflow revision ran.

| Repository | Required job |
| --- | --- |
| .github | rules |
| platform-policies | offline |
| platform-domains | registry |
| platform-management | render |
| platform-workflows | verify registered builds |
| platform-bootstrap | verify-registry |
| platform-config | render and refuse |
| platform-factory | evidence |
| Application and template repositories | verify |

For example the platform-config file starts with `{"render and refuse":15368}`.
Keep the policy comparison nonblocking until its separate activation conditions
are met. Use the generated repository worker for classical branch protection.
The comparison above covers rulesets only. Retain independent readbacks for
actual team membership, ownership patterns, workflow origins and permissions.
