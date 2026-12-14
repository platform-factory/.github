# Platform Factory

**Give developers the ability to ship software without giving them the keys to the infrastructure.**

Platform Factory is an opinionated engineering environment for building, deploying and operating containerized software on Kubernetes. Product teams own their applications. Platform teams define where those applications can run and what they can access.

[Run the Python demo](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/TRY-IT.md#run-the-python-demo) · [Explore the architecture](https://github.com/platform-factory/platform-factory/blob/main/docs/diagrams/management.md) · [See the security controls](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md)

## Take away the steering wheel

When you book a ride in a Waymo, you choose the destination and leave the driving to the car. The service has limits on where it can take you. We think routine infrastructure work should feel the same way.

Suppose the Orders team needs to ship a fix. A developer or coding agent proposes a new version of the API. The team can release it to development without permission to administer the cluster, change the network or create a VM.

Kubernetes checks the approved image and workload identity. The API starts private. **Publishing it to the internet or granting it access to payment data requires a separate decision.**

## One engineering environment

| Capability | What the platform provides |
|---|---|
| Compute | [Container profiles](https://github.com/platform-factory/platform-domains#bring-your-own-container) for HTTP services, workers, batch jobs and scheduled tasks |
| Infrastructure | A Kubernetes namespace and a Google Cloud project for each domain in each environment |
| Delivery | [Builds and image scanning](https://github.com/platform-factory/platform-workflows), with separate release and rollback decisions for each environment |
| Networking | A shared network per environment, private services and [explicit route requests](https://github.com/platform-factory/edge-config/tree/main/fleet) |
| Security | Scoped team access, workload identities and [admission policies](https://github.com/platform-factory/platform-config/tree/main/fleet) |
| Observability | A [development OpenTelemetry collector](https://github.com/platform-factory/platform-config/tree/main/fleet/observability) for logs, metrics and traces |

## How the Google Cloud pilot works

[![Terraform bootstraps the management cluster. Management provisions separate development and staging clusters. Each runs its own Argo CD and selects its own release.](https://raw.githubusercontent.com/platform-factory/.github/main/profile/architecture.svg)](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/trial-layout.md)

During a [live release and rollback](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/development-pilot.md#independent-releases), we paused the management Argo CD application controller. Development deployed a new image and restored the previous one. Staging kept serving the same image from the same pod.

**[Preview 0.2.0](https://github.com/platform-factory/platform-factory/releases/tag/v0.2.0)** includes a Python demo and a [snapshot of nine repositories](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/releases/v0.2.0/README.md). In a prepared installation, one development request went from merge to a verified private response in 19 minutes 59 seconds. Replaying it kept the same projects, cluster and running pod. The test used a preapproved workload and a registry watcher. [Results and limits](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/validation.md)

## Get started

- **Try it locally.** [Run a Python service and simulate registration](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/TRY-IT.md#try-a-domain-registration) without a cloud account.
- **Follow a release.** Trace [Hello World](https://github.com/platform-factory/hello-world) from [build to rollback](https://github.com/platform-factory/platform-factory/blob/main/docs/design/workload-delivery.md).
- **Plan an installation.** Start with the [installation guide](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/installation.md), then review [Terraform bootstrap](https://github.com/platform-factory/platform-bootstrap/tree/b32823c70b1f29936e7de1138b1f2d68d2b8e264/management) and [environment provisioning](https://github.com/platform-factory/platform-management/tree/52e439c7bd28d2fd14502dfa9e6b0a9fac1e18f9).

[Project home](https://github.com/platform-factory/platform-factory) · [Eight design decisions](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md) · [Discussions](https://github.com/platform-factory/platform-factory/discussions) · [Report a security concern](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
