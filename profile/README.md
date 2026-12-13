# Platform Factory

An opinionated engineering environment for building, deploying and operating containerized software on Kubernetes.

Imagine the Orders team needs to ship a fix. A developer or coding agent proposes the change in the API’s repository. The team can release it to development without getting credentials to administer the cluster, create a network or grant database access.

The platform gives each domain a namespace and a cloud project in each environment. It limits where a workload can run, which identity it uses and which image it can deploy. Publishing an API requires a separate route decision.

## Explore the platform

- [Run the Python demo](https://github.com/platform-factory/platform-factory/blob/main/docs/TRY-IT.md#run-the-python-demo) on your laptop, then simulate registration. No cloud account needed.
- [Try a container profile](https://github.com/platform-factory/platform-domains#bring-your-own-container) for an HTTP service, worker, Job or CronJob. Teams choose their application language.
- [Follow an image from build to rollback](https://github.com/platform-factory/platform-factory/blob/main/docs/design/workload-delivery.md) across development and staging.
- [See which controls the platform enforces](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md) and what still needs human judgment.
- [Explore the three-cluster architecture](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/trial-layout.md) and [plan a Google Cloud installation](https://github.com/platform-factory/platform-factory/blob/main/docs/installation.md).

## Start with these repositories

| I want to | Start here |
|---|---|
| Understand the design and try it locally | [platform-factory](https://github.com/platform-factory/platform-factory) |
| Register a workload and inspect the running example | [platform-domains](https://github.com/platform-factory/platform-domains) · [hello-world](https://github.com/platform-factory/hello-world) |
| Review deployment controls | [platform-config](https://github.com/platform-factory/platform-config/tree/main/fleet) |
| Set up the management cluster and add an environment | [platform-bootstrap](https://github.com/platform-factory/platform-bootstrap/tree/main/management) · [platform-management](https://github.com/platform-factory/platform-management) |

**[Preview 0.1.0](https://github.com/platform-factory/platform-factory/releases/tag/v0.1.0)** covers a private Google Cloud pilot using a separate .NET service. Development deployed and rolled back while the management Argo CD application controller was paused. Staging kept its original image and pod. [See the results and limits](https://github.com/platform-factory/platform-factory/blob/main/docs/validation.md).

[Project home](https://github.com/platform-factory/platform-factory) · [Repository guide](https://github.com/platform-factory/platform-factory#the-repos) · [Discussions](https://github.com/platform-factory/platform-factory/discussions) · [Security](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
