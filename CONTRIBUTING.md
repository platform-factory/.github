# Contribute to Platform Factory

This file is the default for every repository in the organization that has
no `CONTRIBUTING.md` file of its own.

## Propose a change

[Try the platform on a laptop](https://github.com/platform-factory/platform-factory/blob/main/docs/TRY-IT.md) or [review the security controls](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md). Open a pull request in the repository that owns the change.

For a larger change, [start a discussion](https://github.com/platform-factory/platform-factory/discussions). Include what you tried, the result you expected, and a way to verify the change. For a problem in a published result, link the original evidence and your proposed test.

Before you publish a commit, do the following:

- Check the author name and email. If you prefer, use a GitHub no-reply address.
- Leave session links, local paths, and machine names out of the commit message.

Before you share example output, remove credentials, account IDs, and private hostnames from it.

Report vulnerabilities through the [private reporting process](SECURITY.md). Ronak Patel maintains the project. Replies can take several days.

## The project's rules for changes

The following rules hold for every contribution, whether it comes from the
maintainer or anyone else:

- **A decision that changes gets a new record.** Each architecture
  decision record (ADR) explains one design choice. If the choice turns out
  to be wrong, a new ADR says so and links to the old one. Fixing a link or a typo
  in an ADR is fine.
- **Test results stay as recorded.** A build-log entry reports what happened
  on its date. Correct a mistake with a dated note, not by rewording the
  result.
- **Commit history is rewritten only to remove private information.** Fix
  any other mistake at the latest commit.
- **Provenance.** This is a from-scratch, generic pattern: no client or
  employer code, config, or data. Keep it that way: don't name
  clients, employers, or internal projects, and don't claim that any of this
  ran in production.

A pull request that breaks one of these rules is closed with a pointer to the
rule, not merged with a fix-up.

## License of contributions

Every repository here is under the
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
Under its section 5, anything you intentionally submit for inclusion is
contributed under the same license, unless you say otherwise. There's no
contributor license agreement to sign.

## AI-assisted contributions

This project is built with AI agents, so it would be odd to refuse help
written the same way. The rule is about responsibility, not tools:

- You can use AI tools for an issue, a Discussion post, or a pull request.
- You must have read and checked every line you submit, and you must be able
  to explain it without the tool.
- You must say so in one line of the description, such as "Drafted
  with an AI assistant. I checked every line and ran the commands." A plain
  "no AI used" is welcome too.
- You must check facts, numbers, and links against the repositories, not take
  them from the tool's memory.

Submissions that read as unchecked generated text are closed without a
detailed reply, because checking them would cost more than writing the
fix.

## Enterprise installations

By default, use the organization members team for reading and proposing changes.
For a restricted repository, the approved private list controls who can discover,
read, or propose changes. Where available, use a private fork and a pull request.
If you can't access a repository, contact the owning team through the internal
channel. Don't disclose restricted names or contents in public issues.

An organization member can propose a change without joining the review team.
Only the existing owners can approve a final revision. Required checks run on
every proposed change. Review ownership files, check definitions, and workflow
edits under existing platform authority. For policy authority changes, require
independent security and platform reviewers. A contribution or review never
grants cloud access. The enterprise identity administrator retains responsibility
for membership, multi-factor authentication (MFA) coverage, recovery, and
offboarding evidence.
