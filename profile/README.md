# Platform Factory

A design for organising a company's developer platform across git repos by
one rule: a change stays in the team's repo unless someone outside the team
must approve it, and every review rule is backed by an admission rule in the
cluster. The repos in this org are a reference build on Google Cloud (GKE,
Argo CD, Config Connector, Kyverno) that tests the design as a pre-registered
experiment: claims are written down before each milestone and graded in
public after it, misses included. What an outsider can check of that
ordering, milestone by milestone, is in
[the concept README](https://github.com/platform-factory/platform-factory-concept#what-pre-registered-means-here).
It is meant to be read, argued with and copied in part; it is one person's
build, on one cloud, with
[the limits the concept README lists](https://github.com/platform-factory/platform-factory-concept#what-this-does-not-show).

Designed by **Ronak Patel**
([ORCID 0009-0002-3753-2193](https://orcid.org/0009-0002-3753-2193),
thecloudgeek LLC). Built, tested and graded with AI coding agents under his
direction; M4's human reviewer is his own second account. Cite by DOI:
[10.5281/zenodo.22848132](https://doi.org/10.5281/zenodo.22848132).

## Status, 2026-11-28

| Milestone | When | Grades |
|---|---|---|
| [M1 Spine](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m1-spine.md) | closed 2026-08-28 | 3 HELD, 2 deferred |
| [M2 Paved road](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m2-paved-road.md) | closed 2026-09-17 | 2 HELD, 3 ADJUSTED, 1 not attempted |
| [M2b Engine swap](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m2b-engine-swap.md) | closed 2026-10-31 | 6 HELD, 1 ADJUSTED, 1 not run |
| [M3 Approval boundary](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m3-approval-boundary.md) | closed 2026-11-03 | 2 HELD, 5 ADJUSTED, 1 PARTIAL, 1 NOT REACHED |
| M4 Factory slice ([ADR-0024](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/adr/0024-the-ladder-on-one-ci-only-change-class.md)) | pre-registered 2026-11-11, tag `m4-preregistered` | 8 claims, ungraded: controls built and probed, agent run not started |

Of 34 claims, 24 are graded: 13 HELD (five scoped in the register), 9
ADJUSTED (held only after a design change), 1 PARTIAL, 1 NOT REACHED, none
WRONG. The other ten are M4's eight, C-25 (its subject was removed by
ADR-0017) and C-32 (its test did not run)
([scoreboard](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/claims-register.md#scoreboard)).

## How this was built

One maintainer, with AI coding agents: Claude Code sessions, under his
direction, wrote much of the code and the documents (the design docs, the
ADRs and the claims register among them), ran the tests and graded the
claims. On 2026-11-28, 258 of 273 non-merge commits on the default branches
of the org's 14 repos carried a Claude co-author trailer. M4's "listed human"
reviewer is the maintainer's second GitHub account, not a second person. So
nothing here shows separated duties; from M3 on, grade ceilings fixed before
each run cap what one person's tests can claim.

## Start here

1. [The concept README](https://github.com/platform-factory/platform-factory-concept#readme):
   what this is, the pattern in five sentences, what it does not show, and a
   map of all 14 repos.
2. [A 37-minute reading path](https://github.com/platform-factory/platform-factory-concept#a-reading-path)
   and the [glossary](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/GLOSSARY.md).
3. [Try it without a cloud account](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/TRY-IT.md).
4. [The latest graded entry, M3](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m3-approval-boundary.md).

## Feedback

Questions, challenges and ideas:
[Discussions](https://github.com/platform-factory/platform-factory-concept/discussions).
Defects are issues on the repo concerned, except that until M4 closes
`svc-hello`, `factory-controls`, `platform-knowledge` and `m4-probe` take
nothing from outside: use Discussions for those. Security reports go
privately, as
[SECURITY.md](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
describes.

## Provenance and license

A from-scratch, generic pattern: no client or employer code, config, or data,
and not written for any one industry. Apache-2.0 throughout. Copyright
thecloudgeek LLC.
