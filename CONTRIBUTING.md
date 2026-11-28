# Contributing to Platform Factory

This file is the default for every repository in the organisation that has
no CONTRIBUTING file of its own.

## Why the rules look the way they do

Platform Factory is a developer-platform pattern with a GCP reference
implementation, built in public as a pre-registered experiment. Claims were
written into an append-only
[claims register](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/claims-register.md)
before the build that tests them, and each milestone grades its claims in a
build-log entry, misses included. The record is only worth something if it
cannot be quietly rewritten afterwards. So most of what follows is about
keeping that record honest, while still making it easy to tell us where we
are wrong.

## How this is built, and what it means for you

One maintainer builds this with AI coding agents: Claude Code sessions did
much of the writing, building and grading, under the maintainer's direction.
In M4, the "listed human" who reviews the agent's pull requests is the
maintainer's second GitHub account, not a second person.

There is no team behind it, so replies are best effort. Please expect days,
not hours.

## What helps most

1. **Feedback and claim challenges.** Start a thread in the concept repo's
   [Discussions](https://github.com/platform-factory/platform-factory-concept/discussions).
   "This grade is too generous, and here is the test I would have
   registered" is the most useful thing you can write. A challenge is
   answered with data. It does not edit an ADR or a grade; if it changes
   something, the change arrives through the project's own rules below.
2. **Factual errors and defects, as issues.** A wrong number, a broken link,
   a command that fails, a policy or workflow that does not do what its
   README says. Use the issue forms in the affected repository.
3. **Pull requests for factual fixes**, on the repositories outside the M4
   freeze (next section). For anything larger than a factual fix, please
   open a Discussion first, so that no one spends an evening on a change
   the rules below would not let in.

Security problems go through private reporting, never a public issue: see
[SECURITY.md](https://github.com/platform-factory/.github/blob/main/SECURITY.md).

Two pages help before you start:
[docs/TRY-IT.md](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/TRY-IT.md)
(what you can run without a cloud account) and
[docs/GLOSSARY.md](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/GLOSSARY.md)
(the project's terms and the grade words).

## The M4 freeze

M4, the "Factory slice", is a pre-registered run in which an AI agent opens
one class of change on `svc-hello`, under controls held in
`factory-controls`. Its claims (C-15 to C-22) are in the register, with the
tests that grade them. Pull requests, issues, labels and comments in the
repositories that host the run are part of what it measures, so an outside
one could change a result.

Until M4 closes, on these four repositories a pull request or issue from
outside the project is **closed without review**, and a comment from outside
is left as it stands and not answered there:

- `svc-hello`
- `factory-controls`
- `platform-knowledge`
- `m4-probe`

If you spot something there, say so in the concept repo's Discussions. It
is logged and answered when M4 closes. The one exception is a security
problem: report it privately as SECURITY.md describes.

## The project's rules for changes

These hold for every contribution, from the maintainer or anyone else:

- **ADRs are never edited once they are on `main`.** A decision that turns
  out wrong is superseded by a new ADR that says so and links the old one.
- **The claims register is append-only.** New text goes in as a dated
  section; earlier text is never reworded or deleted.
- **Grades change only through a build-log entry** that links the
  evidence.
- **History is not rewritten.** A mistake is fixed at the latest commit,
  with a dated note where the repository's practice calls for one.
- **Provenance:** this is a from-scratch, generic pattern: no client or
  employer code, config, or data. Please keep it that way: no names of
  clients, employers or internal projects, and no claim that any of this
  ran in production.

A pull request that breaks one of these is closed with a pointer to the
rule, not merged with a fix-up.

## Licence of contributions

Every repository here is under the
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
Under its section 5, anything you intentionally submit for inclusion is
contributed under the same licence, unless you say otherwise. There is no
contributor licence agreement to sign.

## AI-assisted contributions

This project is built with AI agents, so it would be odd to refuse help
written the same way. The rule is about responsibility, not tools:

- You may use AI tools for an issue, a Discussion post or a pull request.
- You must have read and checked every line you submit, and be able to
  explain it without the tool.
- Say so: one line in the description, such as "Drafted with an AI
  assistant; I checked every line and ran the commands." A plain "no AI
  used" is welcome too.
- Facts, numbers and links must be checked against the repositories, not
  taken from the tool's memory.

Submissions that read as unchecked generated text are closed without a
detailed reply, because checking them would cost more than writing the
fix.
