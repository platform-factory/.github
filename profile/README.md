# Platform Factory

**Give developers the ability to ship software without giving them the keys to the infrastructure.**

Platform Factory is an opinionated engineering environment for building, deploying and operating containerized software on Kubernetes. Product teams own their applications. Platform teams define where those applications can run and what they can access.

[Run the Python demo](https://github.com/platform-factory/platform-factory/blob/main/docs/TRY-IT.md#run-the-python-demo) · [Explore the architecture](https://github.com/platform-factory/platform-factory/blob/main/docs/diagrams/management.md) · [See the security controls](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md)

## Take away the steering wheel

When you book a ride in a Waymo, you choose the destination and leave the driving to the car. The service has limits on where it can take you. We think routine infrastructure work should feel the same way.

Suppose the Orders team needs to ship a fix. A developer or coding agent opens a pull request in the service's own repository. After the merge, the new version reaches the development cluster by itself. A pull request moves it to staging, and another moves it to production. The developer needs no permission to administer a cluster, create a VM or change the network.

Kubernetes rejects images from anywhere the platform has not approved. The service starts private. **Publishing it to the internet or giving it access to more data requires a separate decision.**

## How it works on Google Cloud

[![Terraform builds the management cluster. Management builds separate development, staging and production clusters. Each runs its own Argo CD. A merge updates development. A pull request updates staging, and another updates production.](https://raw.githubusercontent.com/platform-factory/.github/main/profile/architecture.svg)](https://github.com/platform-factory/platform-factory/blob/main/docs/diagrams/management.md)

**As of 28 December 2026, four clusters are running: management, development, staging and production.** Terraform builds management. Config Connector, which runs there, builds the other three. Each of those has its own network and its own Argo CD, the tool that keeps a cluster matching what Git says.

**Changes have gone all the way from merge to production.** The first was on 27 December 2026. A merge to [Hello World](https://github.com/platform-factory/hello-world) reached development by itself in about six minutes. One pull request moved it to staging, a second moved it to production, and a third rolled production back in under two minutes. [The live run](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/live-run.md) has the times and what went wrong. Another went through on 30 December (UTC), after [the setup changed](https://github.com/platform-factory/platform-factory/blob/main/docs/design/workload-delivery.md#status-on-30-december-2026).

**There is no public demo to click.** Hello World has a web address, but Cloudflare asks every visitor to sign in. Its rule admits only members of this project's Cloudflare account. Production's gateway [refuses anyone who goes around Cloudflare](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/sign-in-page.md).

### What this does not show

- **A second person approving anything.** The project has one maintainer, so no rule asks for a second approval of a production release, a new service or a public address today.
- **Real use.** Hello World is one small service with fixed text and no data. It runs as one copy. Our release checks sent it at most about ten requests a second.
- **Day-to-day operations.** Alerts to a person on call and recovery of a whole cluster are untested.

## One engineering environment

| Capability | What the platform provides |
|---|---|
| Compute | Four kinds of container: HTTP services, workers, batch jobs and scheduled tasks. [One short file](https://github.com/platform-factory/platform-factory/blob/main/docs/design/workload-delivery.md#add-a-service) in [platform-apps](https://github.com/platform-factory/platform-apps) puts a service on the platform. |
| Infrastructure | Each domain, such as Orders, gets its own namespace and Google Cloud project in each environment. Orders is the only one set up today. |
| Delivery | A [shared workflow](https://github.com/platform-factory/platform-workflows) builds, scans and publishes the image. [The service's own repository](https://github.com/platform-factory/platform-factory/blob/main/docs/design/workload-delivery.md#how-a-release-moves) names the image each environment runs. |
| Networking | A [network per environment](https://github.com/platform-factory/platform-network), private services and a [separate request for a public address](https://github.com/platform-factory/edge-config) |
| Security | An identity for each workload, [rules on what each cluster allows to run](https://github.com/platform-factory/platform-config/tree/main/fleet), a [list of what each cluster's machines may do in Google Cloud and who may upload images](https://github.com/platform-factory/platform-access), and an optional read-only role for the team |
| Observability | An [OpenTelemetry collector](https://github.com/platform-factory/platform-config/tree/main/fleet/observability) for logs, metrics and traces, tried in development |

## Get started

- **Try it locally.** [Run a Python service and write a new service's first files](https://github.com/platform-factory/platform-factory/blob/main/docs/TRY-IT.md) without a cloud account.
- **Follow a release.** Trace [Hello World](https://github.com/platform-factory/hello-world) from [merge to rollback](https://github.com/platform-factory/platform-factory/blob/main/docs/design/workload-delivery.md).
- **Plan an installation.** Start with the [installation guide](https://github.com/platform-factory/platform-factory/blob/main/docs/installation.md), then read how [Terraform builds management](https://github.com/platform-factory/platform-bootstrap/tree/main/management), how [management builds the environments](https://github.com/platform-factory/platform-management), where [each environment's network](https://github.com/platform-factory/platform-network) is described and how [each cluster's machines get their access](https://github.com/platform-factory/platform-access).

This is a from-scratch, generic pattern: no client or employer code, config, or data.

[Project home](https://github.com/platform-factory/platform-factory) · [Design decisions](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md) · [Discussions](https://github.com/platform-factory/platform-factory/discussions) · [Report a security concern](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
