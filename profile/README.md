# Platform Factory

Platform Factory is a working example of a developer platform on Kubernetes and Google Cloud.

**How much control does a team need to ship a fix?**

The Orders team can release [Hello World](https://github.com/platform-factory/hello-world) and roll it back from its own Git repository. Platform Factory checks which image can run and where, so the team can ship without cluster administrator rights. Giving the service a public address or access to more data takes a separate decision.

[Run the Python demo locally](https://github.com/platform-factory/platform-factory/blob/main/docs/TRY-IT.md#run-the-python-demo) · [Explore the architecture](https://github.com/platform-factory/platform-factory/blob/main/docs/diagrams/management.md) · [Review the security controls](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md)

## What happens when Orders merges a fix?

1. Hello World's [publish workflow](https://github.com/platform-factory/hello-world/blob/main/.github/workflows/publish.yml) builds, tests, scans and publishes a container image. A bot commits its tag to the development folder.
2. Argo CD in development reads that folder and deploys the image. The team promotes the same tag through [separate pull requests](https://github.com/platform-factory/platform-factory/blob/main/docs/design/workload-delivery.md#how-a-release-moves) for staging and production.
3. To roll back, the team restores the previous tag. In the [first release trial](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/live-run.md#the-release), a change reached development in 5 minutes 56 seconds. The production rollback took 1 minute 53 seconds.

[![Hello World's release path. Management creates the development, staging and production clusters. Each runs its own Argo CD. The two shared tools clusters are outside this diagram.](https://raw.githubusercontent.com/platform-factory/.github/main/profile/architecture.svg)](https://github.com/platform-factory/platform-factory/blob/main/docs/diagrams/management.md)

**Registering a new service is a separate change.** Merge [a service file](https://github.com/platform-factory/platform-apps/blob/main/orders/hello-world.yaml) and Argo CD registers the service in every approved environment on its path, including production. A [new starter](https://github.com/platform-factory/platform-domains#start-a-service) has no published image or release bot. The team sets up [image publishing](https://github.com/platform-factory/platform-workflows#publish-a-service) and chooses the image each environment runs.

The current service registry requires a public GitHub repository. The running service starts with a private endpoint. [A public route](https://github.com/platform-factory/edge-config) is a separate request. Hello World's web address [requires sign-in](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/sign-in-page.md). The local demo runs a separate Python sample without a cloud account.

## What runs on Google Cloud?

As of 31 December 2026, **six clusters** are running. [Terraform](https://github.com/platform-factory/platform-bootstrap/tree/main/management) creates the management cluster. Config Connector runs there and [builds the other five](https://github.com/platform-factory/platform-management), each with its own [network](https://github.com/platform-factory/platform-network) and Argo CD.

| Clusters | What they run |
|---|---|
| Development, staging and production | Orders is the only application domain. An [OpenTelemetry collector](https://github.com/platform-factory/platform-config/tree/main/fleet/tools) on each machine sends container logs and metrics to `shared-prod`. |
| `shared-nonprod` and `shared-prod` | Both run Loki, Mimir and Grafana in the `observe` domain. [New versions](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0041-tools-as-ordinary-services.md) go to `shared-nonprod` first, using only its own data. The `cicd` domain is reserved for build machines and is still empty. |

Each domain gets its own namespace and Google Cloud project in each environment it uses. Each workload has its own identity. [Cluster rules](https://github.com/platform-factory/platform-config/tree/main/fleet) limit what can run, and [platform-access](https://github.com/platform-factory/platform-access) controls who can publish images.

## What still needs testing?

One maintainer ran these trials with AI coding agents. Hello World runs one copy, returns fixed text and stores no data. The trials tell us little about a busy application or a team with several reviewers.

In a [development drill](https://github.com/platform-factory/platform-config/tree/main/fleet/checker#what-we-have-tried), the checker restored and tested the previous configuration in 75 seconds. The alert emails arrived. A production restore, recovery of a whole cluster and a staffed on-call response remain untested.

## Where would you require a second reviewer?

Today no rule requires a second person to approve a change. Would you let a team register a service, promote a release or expose an endpoint on its own? [Tell us which change needs another reviewer and why](https://github.com/platform-factory/platform-factory/discussions).

This is a from-scratch, generic pattern: no client or employer code, config, or data.

[Project home](https://github.com/platform-factory/platform-factory) · [Design decisions](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md) · [Plan an installation](https://github.com/platform-factory/platform-factory/blob/main/docs/installation.md) · [Report a security concern privately](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
