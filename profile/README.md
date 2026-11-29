# Platform Factory

A design for organising a company's developer platform across git repos by
one rule: a change stays in the team's repo unless someone outside the team
must approve it. The repos in this org are a reference build of it on Google
Cloud (GKE, Argo CD, Config Connector, Kyverno). For routes and cloud
resources the build backs the rule in the cluster: Kubernetes RBAC, the
tenant's Argo CD project and Kyverno refuse them when a team makes them
itself, by git or by `kubectl`. The approvals themselves are enforced by
GitHub alone, where they are enforced at all
([the limits](https://github.com/platform-factory/platform-factory-concept#what-this-does-not-show)).
The build tests the design as a pre-registered experiment: claims are written
down before each milestone and graded in public after it, misses included.
It is for platform engineers and architects at the point where several teams
ship through one platform and some of their changes need an approver outside
the team; a single team should keep one repo, as the rule itself says. It is
meant to be read, argued with and copied in part, not installed.

Designed by **Ronak Patel**
([ORCID 0009-0002-3753-2193](https://orcid.org/0009-0002-3753-2193),
thecloudgeek LLC). Built, tested and graded with AI coding agents under his
direction.

## Start here

- The rule on one page: [ADR-0001](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/adr/0001-repo-boundary-is-approval-boundary.md).
- Run its pull-request checks on a laptop, with Docker and no cloud account:
  [TRY-IT](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/TRY-IT.md).
  The admission rules do not run offline.
- Eleven things that broke in the build and what fixed them, each one
  paragraph with a link to the file:
  [LESSONS](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/LESSONS.md).
- Questions a reader asks, such as whether it can be installed and why the
  grades should be believed:
  [FAQ](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/FAQ.md).
- Say where it is wrong:
  [Discussions](https://github.com/platform-factory/platform-factory-concept/discussions).
- Everything else, with a map of all 14 repos:
  [the concept README](https://github.com/platform-factory/platform-factory-concept#readme).

## How this was built

One maintainer, with AI coding agents: Claude Code sessions, under his
direction, wrote much of the code and the documents (the design docs, the
ADRs and the claims register among them), ran the tests and graded the
claims. On 2026-11-28, before this change merged, 259 of 274 non-merge
commits on the default branches of the org's 14 repos carried a Claude
co-author trailer. The maintainer's second GitHub account (`vishdev-ai`)
is not a second person, and that account's name is on 52 commits in 11
repos, as
[the concept README](https://github.com/platform-factory/platform-factory-concept#how-this-was-built)
sets out. So nothing here shows separated duties; from M3 on, grade ceilings
fixed before each run cap what one person's tests can claim.

## Status, 2026-11-29

| Milestone | When | Grades |
|---|---|---|
| [M1 Spine](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m1-spine.md) | closed 2026-08-28 | 3 HELD, 2 deferred |
| [M2 Paved road](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m2-paved-road.md) | closed 2026-09-17 | 2 HELD, 3 ADJUSTED, 1 not attempted |
| [M2b Engine swap](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m2b-engine-swap.md) | closed 2026-10-31 | 6 HELD, 1 ADJUSTED, 1 not run |
| [M3 Approval boundary](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m3-approval-boundary.md) | closed 2026-11-03 | 2 HELD, 5 ADJUSTED, 1 PARTIAL, 1 NOT REACHED |
| [M4 Factory slice](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m4-factory-slice.md) | closed 2026-11-29, dropped before it was switched on | 7 NOT REACHED, 1 PARTIAL |

The sessions that built it gave these grades; they are self-awarded, not an
outside check. Of 34 claims, 32 are graded: 13 HELD (five scoped in the
register), 9 ADJUSTED (held only after a design change), 2 PARTIAL, 8 NOT
REACHED, none WRONG, which is not a result to rely on. The other two were
never run
([scoreboard](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/claims-register.md#scoreboard),
[glossary](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/GLOSSARY.md)).
An agent layer, in which an AI agent was to earn merge rights for one
change class, was designed and dropped on 2026-11-29 before it was
switched on: its controls were built and probed, and no agent pull request
was opened on `svc-hello`
([entry](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m4-factory-slice.md),
[ADR-0025](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/adr/0025-the-agent-layer-is-not-pursued.md)).
What an outsider can check of the ordering is in
[the concept README](https://github.com/platform-factory/platform-factory-concept#what-pre-registered-means-here).

## Feedback

Questions, challenges and ideas:
[Discussions](https://github.com/platform-factory/platform-factory-concept/discussions).
Defects are issues on the repo concerned, except on `factory-controls`,
`m4-probe` and `platform-knowledge`, records of the dropped agent work,
where a pull request or issue is not acted on: use Discussions for those.
Security reports go
privately, as
[SECURITY.md](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
describes.

## Citing, provenance and license

Cite by DOI: [10.5281/zenodo.22848132](https://doi.org/10.5281/zenodo.22848132).
A from-scratch, generic pattern: no client or employer code, config, or data,
and not written for any one industry. Apache-2.0 throughout. Copyright
thecloudgeek LLC.
