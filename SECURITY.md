# Security policy

Report security concerns privately. This includes problems in the workflows, review rules, and configuration used to build Platform Factory. The policy covers repositories that don't have their own security policy.

## Report a vulnerability

In the affected repository, open the **Security** tab, and then click **Report a vulnerability**. The following links go directly to GitHub's private form for each repository:

- [`platform-factory` private form](https://github.com/platform-factory/platform-factory/security/advisories/new)
- [`platform-management` private form](https://github.com/platform-factory/platform-management/security/advisories/new)
- [`platform-access` private form](https://github.com/platform-factory/platform-access/security/advisories/new)
- [`platform-network` private form](https://github.com/platform-factory/platform-network/security/advisories/new)
- [`platform-apps` private form](https://github.com/platform-factory/platform-apps/security/advisories/new)
- [`platform-blueprints` private form](https://github.com/platform-factory/platform-blueprints/security/advisories/new)
- [`platform-domains` private form](https://github.com/platform-factory/platform-domains/security/advisories/new)
- [`platform-workflows` private form](https://github.com/platform-factory/platform-workflows/security/advisories/new)
- [`template-python-webapi` private form](https://github.com/platform-factory/template-python-webapi/security/advisories/new)
- [`template-container` private form](https://github.com/platform-factory/template-container/security/advisories/new)
- [`hello-world` private form](https://github.com/platform-factory/hello-world/security/advisories/new)
- [`platform-bootstrap` private form](https://github.com/platform-factory/platform-bootstrap/security/advisories/new)
- [`platform-config` private form](https://github.com/platform-factory/platform-config/security/advisories/new)
- [`edge-config` private form](https://github.com/platform-factory/edge-config/security/advisories/new)
- [`loki` private form](https://github.com/platform-factory/loki/security/advisories/new)
- [`mimir` private form](https://github.com/platform-factory/mimir/security/advisories/new)
- [`grafana` private form](https://github.com/platform-factory/grafana/security/advisories/new)
- [`.github` private form](https://github.com/platform-factory/.github/security/advisories/new)

For a repository that isn't in the list, use the [private project form](https://github.com/platform-factory/platform-factory/security/advisories/new).

If you aren't sure which repository is affected, pick the closest one and
say so in the report.

Don't open a public issue, Discussion, or pull request that shows
the problem.

## In scope

Report anything that could let someone outside the project change what the
platform runs, merge what it shouldn't, or read what it should keep. The
following areas are in scope:

- Workflows under `.github/workflows/` in any repository here, and the
  checks they run.
- GitHub Apps and tokens: the permissions each App and workflow is given.
- Rulesets and `CODEOWNERS` files, and any way around the approval they're
  meant to require.
- The ruleset records under `rulesets/` in the `.github` repository.
- Terraform in `platform-bootstrap` that, if applied as documented, would
  expose a cloud project or grant more than it says.
- The service files in `platform-apps` and the check on them, which decide what
  each cluster runs.
- The access files in `platform-access` and the check on them, which decide what
  each cluster's machines can do and who can upload images.
- The network files in `platform-network` and the check on them, which decide each
  environment's network and production's public address and web firewall.
- Workload admission policies and the management installer.
- The route files, checks, and gateway settings that decide what is public.
- A secret, key, or personal detail committed to any repository.

## Out of scope

The following are out of scope:

- The project's running clusters and cloud projects. To report concerns about their configuration, use the repository files.
- Weaknesses in upstream projects, such as GitHub, Google Cloud, Argo CD, and
  Config Connector. Report those upstream.
- Findings that need an account that already has write access here.
- Automated scanner output with no explanation of how it could be used.

## What to expect

- **No bounty.** This is an unpaid, one-maintainer project.
- **Best-effort response from one maintainer.** The aim is an
  acknowledgment within 7 days, then a fix or a written decision, and
  credit in the published advisory if you want it.
- **Supported version: `main`.** Milestone tags and releases record the
  state at a point in time and aren't patched. Fixes land on `main`.
  History is rewritten only to remove private information.

## Operate an enterprise installation

Use the enterprise incident channel and backup responder for running workloads, misrouted audit events, and suspected disclosure. Keep operational details and private exceptions in the protected case system. The enterprise security team coordinates cross-domain incidents. The owning service team handles applications, and platform engineering handles shared components. Confirm delivery and acknowledgment separately. Review ownership and check changes through the existing protected authority. The adopting enterprise owns multi-factor authentication (MFA) and recovery assurance.
