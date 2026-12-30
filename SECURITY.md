# Security policy

Report security concerns privately. This includes problems in the workflows, review rules and configuration used to build Platform Factory. The policy covers repositories that don’t have their own security policy.

## How to report

Open the affected repository’s Security tab and choose **Report a vulnerability**. The links below go directly to GitHub’s private form.

| Repository | Report privately |
|---|---|
| `platform-factory` | <https://github.com/platform-factory/platform-factory/security/advisories/new> |
| `platform-management` | <https://github.com/platform-factory/platform-management/security/advisories/new> |
| `platform-access` | <https://github.com/platform-factory/platform-access/security/advisories/new> |
| `platform-network` | <https://github.com/platform-factory/platform-network/security/advisories/new> |
| `platform-apps` | <https://github.com/platform-factory/platform-apps/security/advisories/new> |
| `platform-blueprints` | <https://github.com/platform-factory/platform-blueprints/security/advisories/new> |
| `platform-domains` | <https://github.com/platform-factory/platform-domains/security/advisories/new> |
| `platform-workflows` | <https://github.com/platform-factory/platform-workflows/security/advisories/new> |
| `template-dotnet-webapi` | <https://github.com/platform-factory/template-dotnet-webapi/security/advisories/new> |
| `template-container` | <https://github.com/platform-factory/template-container/security/advisories/new> |
| `hello-world` | <https://github.com/platform-factory/hello-world/security/advisories/new> |
| `platform-bootstrap` | <https://github.com/platform-factory/platform-bootstrap/security/advisories/new> |
| `platform-config` | <https://github.com/platform-factory/platform-config/security/advisories/new> |
| `platform-policies` | <https://github.com/platform-factory/platform-policies/security/advisories/new> |
| `edge-config` | <https://github.com/platform-factory/edge-config/security/advisories/new> |
| `.github` | <https://github.com/platform-factory/.github/security/advisories/new> |

For a repository that is not in the table, use the [private project form](https://github.com/platform-factory/platform-factory/security/advisories/new).

If you are not sure which repository is affected, pick the closest one and
say so in the report.

Please do not open a public issue, Discussion or pull request that shows
the problem.

## In scope

Anything that could let someone outside the project change what the
platform runs, merge what it should not, or read what it should keep:

- workflows under `.github/workflows/` in any repository here, and the
  checks they run
- GitHub Apps and tokens: the permissions each App and workflow is given
- rulesets and CODEOWNERS, and any way round the approval they are meant
  to require
- the ruleset records in `.github` (`rulesets/`)
- Terraform (`platform-bootstrap`) that would expose a cloud project or grant
  more than it says, if applied as documented
- the service files in `platform-apps` and the check on them, which decide what
  each cluster runs
- the access files in `platform-access` and the check on them, which decide what
  each cluster's machines may do and who may upload images
- the network files in `platform-network` and the check on them, which decide each
  environment's network and production's public address and web firewall
- workload admission policies and the management installer
- the route files, checks and gateway settings that decide what is public
- a secret, key or personal detail committed to any repository

## Out of scope

- The project’s running clusters and cloud projects. Report concerns about their configuration using the repository files.
- Weaknesses in upstream projects (GitHub, Google Cloud, Argo CD, Config
  Connector and the rest). Please report those upstream.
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

## Operating an enterprise installation

Use the enterprise incident channel and backup responder for running workloads, misrouted audit events and suspected disclosure. Keep operational details and private exceptions in the protected case system. The enterprise security team coordinates cross-domain incidents. The owning service team handles applications and platform engineering handles shared components. Confirm delivery and acknowledgement separately. Review ownership and check changes through the existing protected authority. The adopting enterprise owns MFA and recovery assurance.
