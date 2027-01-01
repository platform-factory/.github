# Platform Factory

Platform Factory is a developer platform for Kubernetes on Google Cloud. Teams bring a container. The platform handles where it runs, how it's released, and who can reach it, so each team doesn't have to solve those again.

Shipping a fix and opening a service to the internet are different decisions, so they're separate changes here. A team can release and roll back on its own, and different people can review who gets access.

This is a reference implementation. Fork it and change what doesn't fit.

## Everything runs in a container

Every kind of compute needs its own way to deploy, secure, and monitor it. Supporting one kind means the platform team can do it well, and every service gets the same protections.

That one kind is a container. It can be a web service, a worker, a job, or a scheduled job, in any language. Virtual machines and cloud functions are left out on purpose.

Services are grouped into domains, such as Orders. Each domain gets [its own namespace and Google Cloud project](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md#3-a-domain-gets-a-namespace-and-a-project-in-each-environment) in every environment where it runs, so a team's access can stop at its own domain.

## Git decides what runs

Releases use GitOps: Git holds what should run in each environment, and Argo CD makes the cluster match it. A release is a commit, and a rollback is reverting that commit. Both leave a record of who changed what, and neither one needs administrator access to the cluster.

Each environment has its own folder in the service's repository, and the folders [share no settings](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0032-one-chart-and-separate-environments.md). A setting that belongs in all three has to be changed three times, but a change meant for development can't reach production by accident.

Here's how a change reaches production:

1. Merge the change. GitHub Actions builds, tests, scans, and publishes an image.
2. Point the development folder at that image. A bot can do this step.
3. Point the staging folder at the same image in a pull request.
4. Point the production folder at it in another pull request.

For jobs and scheduled jobs, a person also starts each release.

A release replaces a web service while people are using it. The old copy keeps answering while traffic moves to the new one. That behavior is in [a shared chart](https://github.com/platform-factory/platform-blueprints), so each team doesn't have to work it out.

## One front door, and no way out by default

A new service can't be reached from the internet, and it can't reach the internet either. Both take a separate change, so they happen because someone decided they should.

The goal is to limit the damage from a mistake or an attack. Every public address is a way in, and AI makes the weak ones faster to find. Every open way out is a path for data to leave.

Production has one public gateway. Development and staging have none. A service gets [a public route](https://github.com/platform-factory/edge-config) through that gateway. [Network policies](https://github.com/platform-factory/platform-config/blob/main/fleet/dev/templates/domains.yaml) block the way out, and any exception is a separate change to the platform's configuration.

## Separate environments, built from one place

Each environment has its own cluster, network, and Google Cloud projects. A change can be tried in development without touching production, and a person can have access to one without getting the others.

Building each one by hand would let them drift apart, so [one management cluster](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0026-management-and-domain-boundaries.md) builds them all from files in Git. It has authority over everything it builds, so it's the one to protect most. Each environment [runs its own Argo CD](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md#2-each-environment-runs-its-own-cluster-and-argo-cd), so releases don't depend on it.

[Config Connector](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0042-config-connector-builds-the-cloud-resources.md) builds the cloud resources. It's Google's own tool for managing Google Cloud from Kubernetes. Crossplane can cover more than one cloud, but its compositions are another layer to design and maintain. The trade-off is that Config Connector works only with Google Cloud.

This diagram shows how [Hello World](https://github.com/platform-factory/hello-world), the example service, gets from development to production.

[![Hello World's release path. Management creates the development, staging, and production clusters, and each one runs its own Argo CD.](https://raw.githubusercontent.com/platform-factory/.github/main/profile/architecture.svg)](https://github.com/platform-factory/platform-factory/blob/main/docs/diagrams/management.md)

Logs, metrics, and build runners aren't tied to one environment, so they run in [clusters of their own](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/0038-two-shared-services-environments.md). You can skip those and use Google Cloud's logging and GitHub's runners instead.

[All the design decisions](https://github.com/platform-factory/platform-factory/blob/main/docs/adr/README.md) · [Security controls and their limits](https://github.com/platform-factory/platform-factory/blob/main/docs/security.md)

## Try it

[Run the Python demo on your laptop](https://github.com/platform-factory/platform-factory/blob/main/docs/TRY-IT.md#run-the-python-demo). It doesn't need a cloud account.

[Find the right repository](https://github.com/platform-factory/platform-factory#the-repos) · [Plan an installation](https://github.com/platform-factory/platform-factory/blob/main/docs/installation.md) · [Discussions](https://github.com/platform-factory/platform-factory/discussions) · [Report a security concern privately](https://github.com/platform-factory/.github/blob/main/SECURITY.md)
