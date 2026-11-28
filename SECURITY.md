# Security policy

This file is the default for every repository in the organisation that has
no security policy of its own.

## Why this matters here

These repositories are a from-scratch, generic pattern for a developer
platform: no client or employer code, config, or data. They are built in
public as a pre-registered experiment. Much of what they hold, such as the
CI workflows, the GitHub App permissions, the rulesets and the controls
around an AI agent, is itself what the experiment tests. A weakness there
is a result we want to hear about, and to hear about privately first.

## How to report

Use GitHub's private vulnerability reporting on the affected repository:
its Security tab, then **Report a vulnerability**. It is switched on for
every repository here. The direct links:

| Repository | Report privately |
|---|---|
| `platform-factory-concept` | <https://github.com/platform-factory/platform-factory-concept/security/advisories/new> |
| `platform-bootstrap` | <https://github.com/platform-factory/platform-bootstrap/security/advisories/new> |
| `platform-config` | <https://github.com/platform-factory/platform-config/security/advisories/new> |
| `platform-roles` | <https://github.com/platform-factory/platform-roles/security/advisories/new> |
| `systems` | <https://github.com/platform-factory/systems/security/advisories/new> |
| `edge-config` | <https://github.com/platform-factory/edge-config/security/advisories/new> |
| `svc-hello` | <https://github.com/platform-factory/svc-hello/security/advisories/new> |
| `svc-ledger` | <https://github.com/platform-factory/svc-ledger/security/advisories/new> |
| `svc-onboard` | <https://github.com/platform-factory/svc-onboard/security/advisories/new> |
| `template-service` | <https://github.com/platform-factory/template-service/security/advisories/new> |
| `platform-knowledge` | <https://github.com/platform-factory/platform-knowledge/security/advisories/new> |
| `factory-controls` | <https://github.com/platform-factory/factory-controls/security/advisories/new> |
| `m4-probe` | <https://github.com/platform-factory/m4-probe/security/advisories/new> |
| `.github` | <https://github.com/platform-factory/.github/security/advisories/new> |

If you are not sure which repository is affected, pick the closest one and
say so in the report.

Please do not open a public issue, Discussion or pull request that shows
the problem. Please do not test against `svc-hello`, `factory-controls`,
`platform-knowledge` or `m4-probe` directly: until M4 closes, pull
requests, issues and labels there feed a running experiment's
measurements. A private report about them is welcome.

## In scope

Anything that could let someone outside the project change what the
platform runs, merge what it should not, or read what it should keep:

- workflows under `.github/workflows/` in any repository here, and the
  checks they run
- GitHub Apps and tokens: the permissions each App and workflow is given,
  and the App permissions and rulesets recorded in `factory-controls`
  (`apps/`, `rulesets/`)
- rulesets and CODEOWNERS, and any way round the approval they are meant
  to require
- the M4 controls in `factory-controls`: the agent's workflow, the
  detector, the ratchet and the records they write; and the `class-scope`
  check in `svc-hello`
- Terraform (`platform-bootstrap`, `platform-roles`) that would expose a
  cloud project or grant more than it says, if applied as documented
- admission policies (Kyverno, in `platform-config`) that admit what they
  are meant to refuse
- a secret, key or personal detail committed to any repository

## Out of scope

- The reference cluster and cloud project themselves: they serve no users,
  and testing against them is not needed to show a problem in the code
  that defines them.
- Weaknesses in upstream projects (GitHub, Google Cloud, Argo CD, Config
  Connector, Kyverno and the rest). Please report those upstream.
- Findings that need an account that already has write access here.
- Automated scanner output with no explanation of how it could be used.

## What to expect

- **No bounty.** This is an unpaid, one-maintainer project.
- **Best-effort response from one maintainer.** The aim is an
  acknowledgement within 7 days, then a fix or a written decision, and
  credit in the published advisory if you want it.
- **Supported version: `main`.** Milestone tags and releases record the
  state at a point in time and are not patched. Fixes land on `main`,
  without rewriting history.
