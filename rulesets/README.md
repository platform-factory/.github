# Ruleset records

A ruleset is GitHub's list of conditions a change must meet before it can
merge. The files here are the JSON of one repository's ruleset, recorded by
hand as `gh api` returns it, before and after each change. They live in a
different repository from the one they describe. With one maintainer, the
records and the rules have the same author, so check GitHub's own history too:

    gh api repos/platform-factory/<repo>/rulesets/<id>/history

Files are named `<UTC time>-<step>-<before|after|history>-<change>.json`.

## edge-config, ruleset 20204888 (`main-protection`)

`edge-config` decides which services have a public address.

| Step | Change | History version |
|---|---|---|
| 01 → 02 | 29 October 2026: a change under `external/` needs one approval from the `security` team | 45124681 → 55281350 |
| 03 → 04 | 29 October 2026: `route files` becomes a required check, after it had failed on bad routes and passed on good ones | 55281350 → 55281693 |
| 05 → 06 → 08 | 3 November 2026: the approval lifted for ten seconds so [edge-config#7](https://github.com/platform-factory/edge-config/pull/7) could merge, then restored. The only member of `security` had written that pull request and cannot approve their own. 08 equals 05 | 55281693 → 56118778 → 56118811 |
| 09 → 10 | 11 November 2026: the approval also covers `.github/`, so a pull request cannot weaken the workflow that checks it | 56118811 → 57378541 |

**The approval has been off since 26 December 2026**, because `security` still
has one member. That change has no file here. `route files` is still required.
To switch the approval back on, use the required reviewers in the
[step 10 file](edge-config/20261111T215153Z-10-after-workflow-reviewers.json).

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
Preserve additional existing checks. A workflow with a matching
name alone cannot prove which workflow revision ran.

| Repository | Required job |
| --- | --- |
| .github | rules |
| platform-apps | service files |
| platform-blueprints | chart |
| edge-config | route files |
| platform-domains | registry |
| platform-management | render |
| platform-access | access files |
| platform-network | network files |
| platform-workflows | verify image builds |
| platform-bootstrap | management mock plans |
| platform-config | render and refuse |
| platform-factory | links |
| Application and template repositories | verify |

For example the platform-config file starts with `{"render and refuse":15368}`.
The comparison above covers rulesets only. Retain independent readbacks for
actual team membership, ownership patterns, workflow origins and permissions.
