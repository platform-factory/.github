# Platform Factory

I want an application team to be able to ship a fix, and roll it back, without calling a cluster administrator. I don't want that same permission to let them put a private API on the internet or read more data.

Platform Factory is a reference implementation of that idea on Kubernetes and Google Cloud. Fork it and change what doesn't fit.

The example team is Orders. It has one small service, [Hello World](https://github.com/platform-factory/hello-world), and releases it from that service's repository. The public address is one file in a different repository, [edge-config](https://github.com/platform-factory/edge-config). On December 27, 2026, that file was removed. The address went away, and [Hello World kept running](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/live-run.md#the-public-address) inside the cluster. The address is back now, behind a sign-in page.

I also think this matters more now that attackers use AI. Fewer entry points, and one standard way to run things, should reduce the exposure.

## What a team can run

Give the platform a container. It can be a web service, a worker, a job, or a scheduled job, in any language. Virtual machines and cloud functions are left out on purpose. Each one would be another thing to deploy, secure, and check.

Services are grouped into domains, such as Orders. Each domain gets [a namespace and a Google Cloud project](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md#3-a-domain-gets-a-namespace-and-a-project-in-each-environment) in every environment where it runs.

## How a release works

It's GitOps. A service's repository has a folder for each environment, and Argo CD deploys what the folder says. For jobs and scheduled jobs, a person starts each release.

Here's how a change to Hello World reaches production:

1. Merge the change. GitHub Actions builds, tests, scans, and publishes an image, and a bot writes its tag to the development folder.
2. Copy that tag to staging in a pull request.
3. Copy the same tag to production in another pull request.

To roll back, revert the commit.

The folders [share no settings](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0032-one-chart-and-separate-environments.md). They used to have a common `k8s/base`, and editing it changed production at the same moment as development. Now a setting that belongs in all three gets changed three times.

The [first production release](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/live-run.md#errors-during-a-release) returned three 503 errors. The old copy had stopped while the load balancer was still sending it requests. The Helm chart that services share now keeps the old copy answering for another minute.

## One front door, and no way out by default

Production has one public gateway, behind [Cloudflare's sign-in page](https://github.com/platform-factory/platform-factory/blob/main/docs/build-log/sign-in-page.md). Services in development and staging have no public address.

Each environment has one exit to the internet, a Cloud NAT gateway. [Network policies](https://github.com/platform-factory/platform-config/blob/main/fleet/dev/templates/domains.yaml) keep a team's services from using it. By default, they can look up names and reach Google's metadata service, and that's all. Loki and Mimir are the only services allowed out to the internet. They keep data in a Google storage bucket, which has no fixed address, so their rule allows HTTPS to any public address.

## Why there are six clusters

Terraform creates a [management cluster](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0026-management-and-domain-boundaries.md). Argo CD and Config Connector run there and build the other five, with their networks and projects. Whoever controls the management cluster can act as every identity on it, so it's the one to protect.

An earlier version used Crossplane for cloud resources. It worked, but I also had to manage its resource definitions and Compositions, and that made it more complex than it needed to be. Config Connector is Google's own, and I find it [much easier to understand and operate](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0042-config-connector-builds-the-cloud-resources.md). The price is that it works only with Google Cloud.

Development, staging, and production [each run their own Argo CD](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md#2-each-environment-runs-its-own-cluster-and-argo-cd), so a release doesn't wait on management. In one test, management's Argo CD controller was stopped while development released a new image and rolled it back.

This diagram shows Hello World's release path, without the two clusters for shared tools.

[![Hello World's release path. Management creates the development, staging, and production clusters, and each one runs its own Argo CD.](https://raw.githubusercontent.com/platform-factory/.github/main/profile/architecture.svg)](https://github.com/platform-factory/platform-factory/blob/main/docs/diagrams/management.md)

The last two clusters run Loki, Mimir, and Grafana. One collects logs and metrics from development, staging, and production, and the other is [where upgrades go first](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0038-two-shared-services-environments.md). They cost money, and you can skip both and use Google Cloud's logging instead.

[All the design decisions](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md) · [Security controls and their limits](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md)

## Try it

[Run the Python demo on your laptop](https://github.com/platform-factory/platform-factory/blob/main/docs/TRY-IT.md#run-the-python-demo). It doesn't need a cloud account.

I'm Ronak Patel. I run this myself, with AI coding agents that write code, tests, and documentation. Nobody else has to approve a change. Hello World returns fixed text and stores no data, and the project page lists [what this example doesn't show](https://github.com/platform-factory/platform-factory#what-this-does-not-show).

This is a from-scratch, generic pattern: no client or employer code, config, or data.

[Find the right repository](https://github.com/platform-factory/platform-factory#the-repos) · [Plan an installation](https://github.com/platform-factory/platform-factory/blob/main/docs/installation.md) · [Discussions](https://github.com/platform-factory/platform-factory/discussions) · [Report a security concern privately](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
