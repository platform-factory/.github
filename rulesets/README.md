# Ruleset records

A ruleset is GitHub's list of conditions a change must meet before it can
merge. The files here are the JSON of one repository's ruleset, recorded by
hand as `gh api` returns it, before and after each change. They're stored in a
different repository from the one they describe. With one maintainer, the
records and the rules have the same author, so check GitHub's own history too:

```bash
gh api repos/platform-factory/REPO/rulesets/RULESET_ID/history
```

Replace the following:

- `REPO`: the name of the repository that the ruleset protects
- `RULESET_ID`: the numeric ID of the ruleset

Filenames follow the pattern `UTC_TIME-STEP-KIND-CHANGE.json`, where `KIND` is
`before`, `after`, or `history`. For a `before` or `after`
file, `CHANGE` names the change, such as `required-reviewers`. For a `history`
file, it is `before` or `after`.

## History of the `edge-config` ruleset

The `edge-config` repository decides which services have a public address. Its
ruleset is `main-protection`, with ID 20204888. The following table lists the
recorded changes:

| Step | Change | History version |
|---|---|---|
| 01 to 02 | October 29, 2026: a change under `external/` needs one approval from the `security` team | 45124681 to 55281350 |
| 03 to 04 | October 29, 2026: `route files` becomes a required check, after it had failed on bad routes and passed on good ones | 55281350 to 55281693 |
| 05 to 06 to 08 | November 3, 2026: the approval is lifted for ten seconds so that [`edge-config` pull request #7](https://github.com/platform-factory/edge-config/pull/7) can merge, and is then restored. The only member of `security` had written that pull request and can't approve their own. Step 08 equals step 05 | 55281693 to 56118778 to 56118811 |
| 09 to 10 | November 11, 2026: the approval also covers `.github/`, so a pull request can't weaken the workflow that checks it | 56118811 to 57378541 |

> **Note:** The approval has been off since December 26, 2026, because `security` still
> has one member. That change has no file here. `route files` is still required.
> To switch the approval back on, use the required reviewers in the
> [step 10 file](edge-config/20261111T215153Z-10-after-workflow-reviewers.json).

## Compare a proposed enterprise baseline

> **Warning:** Never use the candidate branch for validator code or mandatory
> inputs.

To run the comparison, follow these steps:

1. From a trusted installation, export the following inputs:

   - `effective.json`: the effective rules for `main`
   - `sources.json`: each source ruleset, keyed by decimal ID, with its bypass
     actors
   - `required.json`: a separately approved map of check names to numeric App
     IDs

1. From the organization defaults repository, compare the inputs:

   ```bash
   python3 -B rulesets/enterprise.py effective.json sources.json required.json
   ```

   The command reports missing requirements and exits with a nonzero status on
   drift.

Before you require a GitHub Actions job, confirm its name and issuer in a
disposable installation. Preserve additional existing checks. A workflow with a
matching name alone can't prove which workflow revision ran.

The following table lists the GitHub Actions jobs to start with. For GitHub.com,
the App ID is 15368.

| Repository | Required job |
| --- | --- |
| `.github` | `rules` |
| `platform-apps` | `service files` |
| `platform-blueprints` | `chart` |
| `edge-config` | `route files` |
| `platform-domains` | `registry` |
| `platform-management` | `render` |
| `platform-access` | `access files` |
| `platform-network` | `network files` |
| `platform-workflows` | `verify image builds` |
| `platform-bootstrap` | `management mock plans` |
| `platform-config` | `render and refuse` |
| `platform-factory` | `links` |
| Application and template repositories | `verify` |

For example, the `required.json` file for `platform-config` starts with `{"render and refuse":15368}`.
The preceding comparison covers rulesets only. Retain independent readbacks for
actual team membership, ownership patterns, workflow origins, and permissions.
