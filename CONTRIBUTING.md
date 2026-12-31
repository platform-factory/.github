# Contributing to Platform Factory

This file is the default for every repository in the organisation that has
no CONTRIBUTING file of its own.

## Propose a change

[Try it on a laptop](https://github.com/platform-factory/platform-factory/blob/main/docs/TRY-IT.md) or [review the security controls](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md). Open a pull request in the repository that owns the change.

For a larger change, [start a discussion](https://github.com/platform-factory/platform-factory/discussions). Include what you tried, the result you expected and a way to verify the change. For a problem in a published result, link the original evidence and your proposed test.

Before publishing a commit, check the author name and email. Use a GitHub no-reply address if you prefer. Leave session links, local paths and machine names out of commit messages. Remove credentials, account IDs and private hostnames from example output before sharing it.

Report vulnerabilities through the [private reporting process](SECURITY.md). Ronak Patel maintains the project. Replies can take several days.

## The project's rules for changes

These hold for every contribution, from the maintainer or anyone else:

- **A decision that changes gets a new record.** Each ADR (architecture
  decision record) explains one design choice. If the choice turns out
  wrong, a new ADR says so and links the old one. Fixing a link or a typo
  in an ADR is fine.
- **Test results stay as recorded.** A build-log entry reports what happened
  on its date. Correct a mistake with a dated note, not by rewording the
  result.
- **Commit history is rewritten only to remove private information.** Any
  other mistake is fixed at the latest commit.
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

## Enterprise installations

Use the organization members team for reading and proposing changes by default.
For a restricted repository the approved private list controls who can discover,
read or propose changes. Use a private fork and a pull request where available.
Contact the owning team through the internal channel for a repository you cannot
access. Do not disclose restricted names or contents in public issues.

An organization member can propose a change without joining the review team.
Only the existing owners can approve a final revision. Required checks run on
every proposed change. Review ownership files, check definitions and workflow
edits under existing platform authority. Require independent security and
platform reviewers for policy authority changes. A contribution or review never
grants cloud access. The enterprise identity administrator retains responsibility
for membership, MFA coverage, recovery and offboarding evidence.
