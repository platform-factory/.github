# Platform Factory

**Give developers the ability to ship software without giving them the keys to the infrastructure.**

Platform Factory is an opinionated engineering environment for building, deploying and operating containerized software on Kubernetes. Product teams own their applications. Platform teams define where those applications can run and what they can access.

[Run the Python demo](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/TRY-IT.md#run-the-python-demo) · [Explore the architecture](https://github.com/platform-factory/platform-factory/blob/main/docs/diagrams/management.md) · [See the security controls](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md)

## Take away the steering wheel

When you book a ride in a Waymo, you choose the destination and leave the driving to the car. The service has limits on where it can take you. We think routine infrastructure work should feel the same way.

Suppose the Orders team needs to ship a fix. A developer or coding agent proposes a release in Git. After approval, the development cluster’s Argo CD deploys the selected version. The developer needs no permission to administer the cluster, create a VM or change the network.

Kubernetes checks the approved image and workload identity. The API starts private. **Publishing it to the internet or granting it access to payment data requires a separate decision.**

## One engineering environment

| Capability | What the platform provides |
|---|---|
| Compute | [Try four profiles locally](https://github.com/platform-factory/platform-domains/tree/bc92863f054a097a82ec68052dd44acfc3836dcb#bring-your-own-container) for HTTP services, workers, batch jobs and scheduled tasks |
| Infrastructure | Each domain gets its own namespace and Google Cloud project per environment. The pilot provisions Orders. |
| Delivery | [Build and scan Hello World](https://github.com/platform-factory/platform-workflows), then select a release or rollback separately in each environment |
| Networking | A shared network per environment, private services and [explicit route requests](https://github.com/platform-factory/edge-config/tree/main/fleet) |
| Security | Workload identities, [admission policies](https://github.com/platform-factory/platform-config/tree/main/fleet) and an optional read-only role for the team |
| Observability | A [development OpenTelemetry collector](https://github.com/platform-factory/platform-config/tree/main/fleet/observability) for logs, metrics and traces |

## How the Google Cloud pilot works

The pilot runs a private, platform-owned Hello World service in Orders. The demo creates a repository on your laptop after simulated owner approval. The [validation summary](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/validation.md) covers what still needs a real team.

[![Terraform bootstraps the management cluster. Management provisions separate development and staging clusters. Each runs its own Argo CD and selects its own release.](https://raw.githubusercontent.com/platform-factory/.github/main/profile/architecture.svg)](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/trial-layout.md)

During a [live release and rollback](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/development-pilot.md#independent-releases), we paused the management Argo CD application controller. Development deployed a new image and restored the previous one. Staging kept serving the same image from the same pod.

**[Preview 0.2.0](https://github.com/platform-factory/platform-factory/releases/tag/v0.2.0)** includes a Python demo and a [snapshot of nine repositories](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/releases/v0.2.0/README.md). In a prepared installation, one development request went from merge to a verified private response in 19 minutes 59 seconds. Replaying it kept the same projects, cluster and running pod. The test used a preapproved workload and a registry watcher. [Results and limits](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/validation.md)

## Get started

- **Try it locally.** [Run a Python service and simulate registration](https://github.com/platform-factory/platform-factory/blob/v0.2.0/docs/TRY-IT.md#run-the-python-demo) without a cloud account.
- **Follow a release.** Trace [Hello World](https://github.com/platform-factory/hello-world) from [build to rollback](https://github.com/platform-factory/platform-factory/blob/main/docs/design/workload-delivery.md).
- **Plan an installation.** Start with the [installation guide](https://github.com/platform-factory/platform-factory/blob/4f83542086c82b1a6b646b2a186db197bf6708b3/docs/installation.md), then review [Terraform bootstrap](https://github.com/platform-factory/platform-bootstrap/tree/3ba295c2eb24033fcec347cf5c367ad200e16ed0/management) and [environment provisioning](https://github.com/platform-factory/platform-management/tree/6ecfe5fd7c6096d877b6c1649a9d2cbb790a8a86).

[Project home](https://github.com/platform-factory/platform-factory) · [Eight design decisions](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md) · [Discussions](https://github.com/platform-factory/platform-factory/discussions) · [Report a security concern](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
