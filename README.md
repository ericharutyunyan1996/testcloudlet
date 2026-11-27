# TestCloudlet

**Reproducible test environments for the whole team.** Start your applications with their databases, queues, and
mocks in one click; file bug reports that capture logs, versions, and configuration automatically; and give anyone an
exact copy of the environment where a bug happened. Self-hosted, on Docker, Kubernetes, or remote agents.

> **Beta: free 30-day trial, feedback wanted.** Download the Windows installer from
> [Releases](https://github.com/ericharutyunyan1996/testcloudlet/releases/latest), try it with your own application or
> the [Notes example](examples/notes-app), and tell us what you think in
> [Issues](https://github.com/ericharutyunyan1996/testcloudlet/issues/new/choose).

[Հայերեն](README.hy.md)

## Video tutorial (8 minutes, no sound, English subtitles)

Step by step: create an environment with the wizard, test with it (app, logs, health, snapshots, SQL console,
reset data), report a bug, share it, a tour of the other features, and a developer getting their own copy.

**[▶ Watch the tutorial](https://github.com/ericharutyunyan1996/testcloudlet/releases/latest/download/TestCloudlet-demo-en.mp4)**

![Dashboard](media/screenshots/light-page-dashboard.png)

## Who it is for

- **QA engineers:** test on complete environments, reset data in one click, and file bugs that developers can
  actually reproduce.
- **Developers:** get an exact copy of the environment where a bug happened, or connect the code running in your IDE
  to it.
- **DevOps and platform teams:** one self-hosted service with roles, policies, quotas, audit, and image scanning
  instead of hand-made staging servers.
- **Team leads:** less "can't reproduce", less waiting for shared environments, and a clear view of what runs where.

## How it is different

| | Usual approach | TestCloudlet |
|---|---|---|
| Setting up | Compose files and scripts that one person understands | A wizard, 36 ready components, templates; Compose files can be imported |
| Reproducing bugs | "Works on my machine" | The bug report carries the environment: versions, configuration, logs, data |
| Sharing | One staging server, everyone waits | Everyone gets their own copy in one click, with 4 sharing levels |
| Test data | Dumps passed around by hand | Snapshots, reset to a baseline, imports, sanitizing, database console |
| Where it runs | A vendor's cloud | Your Docker, Kubernetes, or agents; nothing leaves your network |
| Who uses it | Mostly developers | QA, developers, DevOps, and leads, each with the right permissions |

## What you can do

- **Environments in minutes:** applications from images, Git, folders, uploads, Compose files, Procfiles, monorepos,
  or executables, plus 36 ready components (PostgreSQL, MySQL, MongoDB, Redis, Kafka, RabbitMQ, Keycloak, MinIO,
  WireMock, and more). A wizard builds the definition; no YAML needed. Builds work with or without a Dockerfile.
- **Bug reports with evidence:** logs, component versions, configuration, and optional data snapshots, with secrets
  redacted; links to Jira and other trackers.
- **Sharing in four levels:** the blueprint, plus the artifacts, plus sanitized test data, or live access to the
  running environment; private links with expiry.
- **Copies for developers:** duplicate or clone an environment, or connect code running in your IDE to it
  (`testcloudlet env connect`).
- **Data:** snapshots, reset to a baseline, imports from dumps or live databases, sanitizing, and a database console.
- **Safety:** roles and permissions, secrets encrypted and never shown in logs, image vulnerability scanning, audit
  log, TTLs and quotas.
- **Portability:** signed `.tcpkg` packages recreate an environment on another server.
- **Everywhere:** web UI (light and dark), REST API, CLI for CI pipelines, and an MCP server for AI assistants.
- **Optional AI:** Claude, OpenAI, Gemini, Azure OpenAI, Bedrock, Vertex AI, or your own model; off by default.

| | |
|---|---|
| ![Wizard](media/screenshots/light-wizard-03-applications.png) | ![Architecture](media/screenshots/light-env-03-architecture.png) |
| New environment wizard | Architecture of a running environment |
| ![Logs](media/screenshots/light-env-05-logs.png) | ![Bug report](media/screenshots/light-bug-create-modal.png) |
| Live logs, secrets redacted | Bug report with captured evidence |
| ![Sharing](media/screenshots/light-env-14-sharing.png) | ![Catalog](media/screenshots/light-page-catalog.png) |
| Sharing an environment | Component catalog |

## Install on Windows

1. Install and start [Docker Desktop](https://www.docker.com/products/docker-desktop/) (TestCloudlet runs your
   environments on it).
2. Download `TestCloudlet-1.0.0-x64.msi` from
   [Releases](https://github.com/ericharutyunyan1996/testcloudlet/releases/latest) and run it. Windows may show
   "Windows protected your PC" because the beta installer is not code-signed yet: choose **More info → Run anyway**.
   Check the file first if you like: the release lists its SHA-256.
3. Keep the defaults (**Only me, on this computer**). The installer starts the TestCloudlet service and opens
   http://127.0.0.1:7600.
4. Create your account on the first page. Your **30-day trial** starts with every feature on.

Requirements: 64-bit Windows 10 or 11 (or Windows Server 2019+), Docker Desktop, 8 GB RAM recommended.

TestCloudlet is built for Windows, Linux, and macOS. The first beta test starts with the Windows installer; the
Linux and macOS packages come next.

## Try the Notes example

[examples/notes-app](examples/notes-app) is a small application (web page, REST API, PostgreSQL). Download this
repository (**Code → Download ZIP**) and unpack it. Then, in a new PowerShell window (the installer adds the
`testcloudlet` command), go to the unpacked folder and run:

```powershell
testcloudlet login --server http://127.0.0.1:7600
testcloudlet environment create -f examples\notes-app\testcloudlet.yaml
```

The CLI uploads the `app` folder, TestCloudlet builds it on Docker, and prints the app's URL when it is ready.
Then try **Create bug report**, **Share**, and **More → Duplicate** in the web UI. You can also build your own
environment with **New environment** in the web UI.

## Documentation

- [User guide (PDF, 148 pages)](docs/TestCloudlet-User-Guide.pdf)
- [User guide (Markdown, readable here on GitHub)](docs/user-guide.md)

## Feedback

This is a beta, and your feedback decides what comes next.

- [Report a bug](https://github.com/ericharutyunyan1996/testcloudlet/issues/new?template=bug.yml)
- [Share feedback or an idea](https://github.com/ericharutyunyan1996/testcloudlet/issues/new?template=feedback.yml)
- Need more time after the trial? Open **Settings → License**, choose **Copy the license request**, and paste it into
  a new issue.

## Terms

Free to download and evaluate: see [EVALUATION-LICENSE.md](EVALUATION-LICENSE.md). TestCloudlet sends no data to us;
see [PRIVACY.md](PRIVACY.md). The source code is not public.
