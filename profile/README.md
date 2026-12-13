# Platform Factory

Platform Factory is an opinionated engineering environment for teams that build and operate containerised applications on Kubernetes. It brings infrastructure, CI/CD, access, networking and monitoring into one design.

A team that owns Orders can run an API, a worker and a scheduled job in the same namespace. The design gives that domain its own Google Cloud project in each environment. The team keeps code, deployment settings and data requests with each workload. The platform team manages the cluster and shared network.

## Explore the development pilot

[See the architecture](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/diagrams/management.md) or follow the [Hello World test](https://github.com/platform-factory/hello-world). Terraform bootstraps management. Management provisions a development cluster with its own Argo CD. A [build and scan workflow](https://github.com/platform-factory/platform-workflows) publishes the image, and a [separate release change](https://github.com/platform-factory/platform-config/tree/main/fleet/dev) selects its digest.

The pilot tests one private HTTP workload. Independent domain approval, production releases and recovery still need live validation. The earlier single-cluster build [traced a monitoring alert to its owner](https://github.com/platform-factory/platform-factory-concept/blob/main/docs/build-log/m3-approval-boundary.md#c-12--the-spine-joins-an-alert-to-a-team-and-a-repo).

[Try registration locally](https://github.com/platform-factory/platform-domains#run-the-local-trial) · [Review the evidence](https://github.com/platform-factory/platform-factory-concept/tree/main/docs/build-log) · [Join the discussion](https://github.com/platform-factory/platform-factory-concept/discussions)

Maintained by Ronak Patel. [Project history and methods](https://github.com/platform-factory/platform-factory-concept#how-this-was-built) · [Security](https://github.com/platform-factory/.github/blob/main/SECURITY.md) · [Licence](https://github.com/platform-factory/platform-factory-concept/blob/main/LICENSE)
