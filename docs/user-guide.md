---
title: TestCloudlet User Guide
subtitle: Create, isolate, test, reproduce, and share complete QA environments
version: 1.0.0
---

# Welcome

TestCloudlet creates complete, isolated test environments for you. You describe what you need: your applications,
plus the databases, caches, message queues, and mock services they use. TestCloudlet builds or pulls every part,
starts it, connects the parts, checks that they work, and gives you the addresses to test.

When you find a bug, you create a bug report from the environment. TestCloudlet saves the exact versions, the
configuration, the logs, and the events with it. A developer can then recreate the same environment with one click and
see the bug for themselves.

This guide describes TestCloudlet version 1.0.0.

## What TestCloudlet does for you

TestCloudlet handles the infrastructure work around your application, so you do not have to:

- build or pull your applications (from images, Git repositories, folders, uploaded files, or executables);
- create databases, caches, message brokers, search engines, object storage, and mocks from a catalog of 36
  ready-made components;
- connect the parts: every application gets the addresses and passwords of the services it uses;
- load test data: SQL scripts, seed files, database backups, copies of other databases, or snapshots;
- check that every part is healthy, and explain failures in plain language;
- collect logs and events, with passwords and tokens removed;
- stop or delete environments automatically when their time is up;
- share environments and bug reports, and recreate them on another computer or cluster.

You can do all of this in the web interface, without writing configuration files. The same actions are available in
the `testcloudlet` command-line tool (CLI), in the REST API, and for AI assistants through an MCP server.

![TestCloudlet connects the people and tools you use with the places where environments run.](images/overview.svg)

## Who this guide is for

- **QA engineers** (the main readers) create environments, test in them, and report bugs. Start with
  [Getting started](#getting-started), then read [Creating environments](#creating-environments) and
  [Working with an environment](#working-with-an-environment).
- **Developers** receive bug reports and environments. Read
  [Bug reports and collaboration](#bug-reports-and-collaboration) and
  [For developers: reproduce a bug and connect from your computer](#for-developers-reproduce-a-bug-and-connect-from-your-computer).
- **Administrators** install TestCloudlet, invite people, and configure where environments run. Read
  [Administration](#administration) and [Security and privacy in practice](#security-and-privacy-in-practice).

How to read the instructions:

- Words in **bold** are labels in the web interface: buttons, tabs, menus, and fields. **Settings → Members and
  invitations** means: click **Settings** in the sidebar, then **Members and invitations**.
- Text in `code` is something you type, a command, a file name, or a value.
- Most procedures end with the CLI command that does the same thing. Install the CLI as described in
  [The command-line tool (CLI)](#the-command-line-tool-cli).

> **Note:** A note gives extra information that helps you understand a step.

> **Tip:** A tip shows a faster or better way to do something.

> **Warning:** A warning tells you about something that cannot be undone, such as deleting data.

## Key ideas

These words appear everywhere in TestCloudlet. The [Glossary](#glossary) at the end of this guide lists more.

| Term | Meaning |
|---|---|
| **Workspace** | Your team's area in TestCloudlet. Every project, environment, secret, and bug report belongs to exactly one workspace. You can belong to several workspaces and switch between them. |
| **Project** | One application or product that you test, for example "Customer Portal". A project groups its environments. |
| **Environment** | One running (or saved) instance of a project, for example "Customer Portal QA". Each environment is isolated: it has its own network, its own databases, and its own passwords. |
| **Definition** | The description of an environment: which components it has, how they connect, and which data they start with. The wizard writes it for you; you can also see and edit it as a YAML file. |
| **Revision** | A numbered version of the definition. Every saved change creates a new revision. The environment remembers which revision runs right now. |
| **Component** | One part of an environment. There are three kinds: **applications** (the software you test), **services** (infrastructure from the catalog, such as PostgreSQL or Redis), and **external dependencies** (services outside the environment, such as a payment provider's sandbox). |
| **Connection** | A "uses" relationship between two components, for example "the API uses PostgreSQL". A connection gives the application the variables it needs to reach the service, and makes it wait until the service is ready. |
| **Runtime target** | A place where environments run: the Docker engine of the server, a Kubernetes cluster, a computer with a remote agent, or the simulator. |
| **Remote agent** | A small TestCloudlet program on another computer or next to a cluster. It runs environments there and connects to the server over HTTPS. |
| **Operation** | A long-running action, such as creating, starting, or deleting an environment. Operations continue on the server when you close the browser. |
| **Snapshot** | A saved copy of the data of a database or another service, made with the service's own backup tool. You can restore it later or share it. |
| **Share** | Access to an environment or a bug report that you give to another person, a team, or a private link. Shares have levels from 1 to 4. |
| **Bug report** | A report of a problem, with the technical context of the environment captured automatically: versions, configuration, logs, events, and health. |
| **Package** | A signed file (`.tcpkg`) that contains a bug report or an environment, so it can be recreated in another workspace or installation. |
| **TTL** | Time to live: how long an environment exists before it stops or is deleted automatically. |

## Roles

Your role in a workspace decides what you can do. An Owner or Admin gives each member one role.

| Role | Typical person | What the role can do |
|---|---|---|
| **Owner** | The team lead or the person who set up TestCloudlet | Everything, including the license and changing other Owners |
| **Admin** | A team administrator | Manage members, projects, environments, runtime targets, agents, templates, integrations, secrets, and policies |
| **QA Engineer** | A tester | Create projects and environments; manage their own environments; operate the team's environments; create and share bug reports and environments |
| **Developer** | A developer who receives bugs | Create environments; inspect shared environments and reproduce bugs; manage their own environments and copies; comment and update the status of bugs |
| **Viewer** | A manager or a stakeholder | Read only |

The full list of permissions is in [Roles and permissions](#roles-and-permissions).

Above the workspaces there are **installation administrators**: the person who set up the TestCloudlet server, and the
people they promote. Only they create workspaces, install licenses, and configure runtime targets that use the server's
own Docker engine or cluster access. See [Installation administrators](#installation-administrators).

## Licensing

Every new TestCloudlet installation starts with a **30-day trial** that includes everything. After the trial, the
installation needs a **license** from your vendor. Without one, it continues as the **free edition**: one person keeps
working with their environments and data, and team features (more people, sharing, remote agents, Kubernetes, single
sign-on, the audit log viewer, and a few more) pause until a license is installed. A license unlocks everything for a
number of people (seats) until its expiry date. Nothing is ever deleted when a trial or license ends. See
[Trial and licenses](#trial-and-licenses).

# Getting started

You can use TestCloudlet in two ways:

- **On your own computer.** You install TestCloudlet and use it alone. Environments run on your computer's Docker
  engine.
- **On a team server.** Your company runs one TestCloudlet server for everybody. You receive an invitation by email
  and sign in with your browser. Environments run on the server's runtime targets.

## Install TestCloudlet

Choose the installation that fits how you work:

| Installation | For | Section |
|---|---|---|
| Windows installer (MSI) | One person, or a team server on Windows | [Windows installer](#windows-installer) |
| Linux packages and `install.sh` | One person, or a team server on Linux | [Linux packages](#linux-packages) |
| macOS package | One person on a Mac, or a team server on a Mac | [macOS package](#macos-package) |
| Python package and `testcloudlet server` | One person, on any computer with Python | [On your computer with Python](#on-your-computer-with-python) |
| Docker Compose | A team on one Linux server | [Team server with Docker Compose](#team-server-with-docker-compose) |
| Helm chart | A team on a Kubernetes cluster | [Team server on Kubernetes with Helm](#team-server-on-kubernetes-with-helm) |

The installers contain everything TestCloudlet needs, Python included. They install TestCloudlet as a service that
starts with the computer, and ask how it will be used: by **one person** on this computer, or by **a team** whose
computers connect to it. Whichever installation you choose, you finish by creating the first account, as described in
[Create the first account](#create-the-first-account).

### Requirements

| Part | Supported |
|---|---|
| Server and CLI | Windows 10 or later, Windows Server 2019 or later, macOS 13 or later, Linux (x86_64 and arm64); Python 3.12, 3.13, or 3.14 |
| Docker runtime | Docker Engine 24 or later, Docker Desktop, rootless Docker, or Podman with the Docker API |
| Kubernetes runtime and Helm chart | Kubernetes 1.29 or later; Helm 3.13 or later, or Helm 4 |
| Team database | PostgreSQL 15 or later (17 in the provided deployments) |
| Browsers | The latest two versions of Chrome, Edge, Firefox, and Safari |
| Installers | Windows MSI: 64-bit Windows 10 or 11, or Windows Server 2019 and later. Linux packages: x86_64 with systemd. macOS package: macOS 13 or later, Apple silicon or Intel |

### Windows installer

1. Download `TestCloudlet-<version>-x64.msi` and open it. Windows asks for administrator rights, because TestCloudlet
   runs as a Windows service.
2. Accept the license agreement, and choose the program folder (default `C:\Program Files\TestCloudlet`).
3. On the **Configuration** page, choose who will use TestCloudlet:
   - **Only me, on this computer**: TestCloudlet listens on this computer only, so nobody else can connect.
   - **A team: other computers connect to this server**: TestCloudlet listens on the network. Enter the **Public URL**
     that people will open (when empty: `http://<this computer's name>:<port>`), and tick **Open the port in Windows
     Defender Firewall** so that other computers can connect.

   You can also change the **Port** (default 7600) and the **Data folder** (default
   `C:\ProgramData\TestCloudlet\data`), and choose a **License file** from your vendor. The license file is
   optional: you can install it later in **Settings → License**.

   ![The installer's Configuration page, set up for a team server.](images/windows-configuration-team.png)

4. Click **Install**. When it is done, the last page shows the address and opens TestCloudlet in your browser.
5. Create the first account. A team server asks for the setup code: it is the line `TESTCLOUDLET_SETUP_CODE` in
   `C:\ProgramData\TestCloudlet\testcloudlet.env` (open the file as an administrator).

The Start menu gets **TestCloudlet**, which opens the web interface, and new terminals know the `testcloudlet`
command. Control the service in a terminal that runs as administrator:

```powershell
testcloudlet service status        # is it running, and does it answer?
testcloudlet service restart       # after you change the settings
```

**Upgrade:** open the installer of the new version. **Keep the current settings of this computer** is ticked, so the
program is replaced and the settings and the data stay.

**Uninstall:** **Settings → Apps → TestCloudlet → Uninstall**. The settings, the data, and the logs stay, so a new
installation continues with them.

**Silent installation** for deployment tools such as Intune or Configuration Manager: every field of the wizard is an
installer property.

```powershell
msiexec /i TestCloudlet-1.0.0-x64.msi /qn `
  MODE=team PUBLICURL=https://qa.example.com OPENFIREWALL=1
```

| Property | Meaning |
|---|---|
| `MODE` | `local` (only this computer; the default) or `team` |
| `PORT`, `DATADIR`, `PUBLICURL` | The port, the data folder, and the public URL |
| `OPENFIREWALL` | `1` opens the port in Windows Defender Firewall (team servers) |
| `LICENSEFILE` | The full path of a license file to install |
| `INSTALLFOLDER` | The program folder |

### Linux packages

Install the package for your distribution (x86_64 with systemd):

```bash
sudo apt install ./testcloudlet_1.0.0-1_amd64.deb          # Debian, Ubuntu
sudo dnf install ./testcloudlet-1.0.0-1.x86_64.rpm         # RHEL, Rocky, Alma, Fedora
sudo zypper install ./testcloudlet-1.0.0-1.x86_64.rpm      # openSUSE
```

The package creates the account `testcloudlet` and the service `testcloudlet`, and starts TestCloudlet for this
computer only (`http://127.0.0.1:7600`). To make it a team server:

```bash
sudo testcloudlet configure --mode team --public-url https://testcloudlet.example.com
sudo systemctl restart testcloudlet
sudo grep TESTCLOUDLET_SETUP_CODE /etc/testcloudlet/testcloudlet.env    # the setup code
```

On other distributions, on arm64, and on older systems, use `install.sh`. It asks the same questions as the Windows
installer, or takes the answers as options. On x86_64, unpack `testcloudlet-<version>-linux-x86_64.tar.gz` and run
`sudo ./install.sh` in it; elsewhere, `install.sh` installs TestCloudlet from PyPI into a Python virtual environment:

```bash
sudo bash install.sh --version 1.0.0                         # asks the questions
sudo bash install.sh --version 1.0.0 --non-interactive \
  --mode team --public-url https://qa.example.com --open-firewall
```

Upgrade by installing the new package, or by running `install.sh` again: the settings and the data stay.
`sudo apt remove testcloudlet` or `sudo dnf remove testcloudlet` removes the program and keeps the settings and the
data. `sudo journalctl -u testcloudlet -f` shows the log.

### macOS package

Open `TestCloudlet-<version>-macos-arm64.pkg` (Apple silicon) or `TestCloudlet-<version>-macos-x86_64.pkg` (Intel)
and follow the installer. TestCloudlet starts for you at `http://127.0.0.1:7600`, and again whenever you sign in. To
run a team server on the Mac instead, which starts with the Mac:

```bash
sudo /usr/local/testcloudlet/install.sh --mode team --public-url https://testcloudlet.example.com
```

`sudo /usr/local/testcloudlet/uninstall.sh` removes TestCloudlet and keeps the settings and the data (add `--purge` to
remove them too).

> **Note:** When the package is not signed by your company, macOS refuses to open it with a double click. Right-click
> the package and choose **Open**, or allow it in **System Settings → Privacy & Security**.

### Change the settings later

The installers keep the server's settings in one file, `testcloudlet.env`:

| System | File |
|---|---|
| Windows | `C:\ProgramData\TestCloudlet\testcloudlet.env` |
| Linux | `/etc/testcloudlet/testcloudlet.env` |
| macOS, for you | `~/Library/Application Support/testcloudlet/testcloudlet.env` |
| macOS, team server | `/Library/Application Support/TestCloudlet/testcloudlet.env` |

Change it with `testcloudlet configure`: with `sudo` on Linux and macOS, and in a terminal that runs as administrator
on Windows. Without options it asks a few questions, with the current values as the defaults; with options it changes
only what you give:

```bash
sudo testcloudlet configure                      # answer the questions
sudo testcloudlet configure --port 8000          # change one value
sudo testcloudlet configure --mode team --public-url https://qa.example.com
sudo testcloudlet configure --print              # show the settings (secrets masked)
```

Then restart TestCloudlet: `testcloudlet service restart` on Windows, `sudo systemctl restart testcloudlet` on Linux.
`testcloudlet configure` checks every value before it writes anything, and the file stays readable only by
TestCloudlet's account and administrators. The configuration guide (`docs/configuration.md`) lists every setting, and
the installation guide (`docs/installation.md`) every option of the installers.

### On your computer with Python

1. Open a terminal (on Windows: PowerShell or Command Prompt).
2. Install the package:

   ```bash
   pip install testcloudlet
   ```

   You can also use `uv tool install testcloudlet` or `pipx install testcloudlet`. To add the optional features
   (PostgreSQL as the server database, Kubernetes, S3 storage, AI providers, OpenTelemetry), install
   `"testcloudlet[all]"` instead.

3. Start the server and open your browser:

   ```bash
   testcloudlet server --open
   ```

   TestCloudlet opens `http://127.0.0.1:7600`. The server listens only on your own computer, so nobody else on the
   network can reach it.

4. Create your account on the Setup screen, as described in [Create the first account](#create-the-first-account).

When Docker runs on your computer, TestCloudlet adds the runtime target **Local Docker**, and your environments run
there. Published ports listen on `127.0.0.1` only.

**Without Docker:** start the server with the simulator. It shows every screen and every step, but it creates no
containers. Simulated environments are marked **Simulated** everywhere.

```bash
testcloudlet server --simulator --open
```

Useful options of `testcloudlet server`:

| Option | What it does |
|---|---|
| `--port 7700` | Listen on another port (default 7600) |
| `--data-dir D:\testcloudlet` | Keep the data in another folder |
| `--simulator` | Turn on the simulator runtime |
| `--no-worker` | Run only the API and the web interface |

TestCloudlet keeps its database, its master key (the key that encrypts your secrets), and uploaded files in a data
folder:

| System | Data folder |
|---|---|
| Windows | `%LOCALAPPDATA%\TestCloudlet` |
| macOS | `~/Library/Application Support/TestCloudlet` |
| Linux | `~/.local/share/TestCloudlet` |

> **Tip:** Back up your installation with `testcloudlet admin backup`. See [Backups and restore](#backups-and-restore).

### Team server with Docker Compose

The folder `deploy/compose/` of the TestCloudlet repository installs a team server on one Linux host: PostgreSQL 17,
the API and web interface, workers, and Caddy for automatic HTTPS. You need Docker Engine 24 or later with Docker
Compose 2.24 or later, a DNS name for the server, and ports 80 and 443 open to your users.

1. Copy `env.example` to `.env` and fill in the required values: `TC_DOMAIN` (the DNS name),
   `POSTGRES_PASSWORD`, `TESTCLOUDLET_MASTER_KEY` (32 random bytes in base64, for example from
   `openssl rand -base64 32`), and `TESTCLOUDLET_SETUP_CODE`.
2. Start it with `docker compose up -d`. The `migrate` service prepares the database, then the other services start.
3. Open `https://<TC_DOMAIN>` and create the first account with the setup code.

Keep a copy of the master key outside the server: without it, stored secrets cannot be decrypted. The installation
guide (`docs/installation.md`) describes the HTTPS modes, scaling, firewall rules, and how to give the server
somewhere to run environments.

### Team server on Kubernetes with Helm

The Helm chart `oci://ghcr.io/testcloudlet/charts/testcloudlet` installs TestCloudlet on Kubernetes: the API, the
workers, a database migration job, an Ingress or a Gateway API route, and network policies. A values file sets at
least `publicUrl` and the master key (`secrets.masterKey` or `secrets.existingSecret`).

```bash
helm install testcloudlet oci://ghcr.io/testcloudlet/charts/testcloudlet --version 1.0.0 \
  --namespace testcloudlet --create-namespace -f testcloudlet-values.yaml --wait --timeout 15m
```

The chart generates a setup code for the first account. The installation guide (`docs/installation.md`) shows how to
read it, and how to use an external PostgreSQL database and S3 storage.

### Create the first account

The first account becomes the Owner of the first workspace and the installation administrator.

1. Open TestCloudlet in your browser. The **Set up TestCloudlet** screen appears.
2. Enter **Your name**, **Email**, a **Password** of at least 12 characters, and a **Workspace name** (usually your
   team's name, for example "Payments QA").
3. On a team server, the screen also asks for the **Setup code**. Enter the value of `TESTCLOUDLET_SETUP_CODE`. When
   you start `testcloudlet server` by hand without it, the server prints a code of its own; a server that runs as a
   service writes only where its code is, for example in its configuration file or in `setup-code.txt` in its data
   folder, readable only by the service and administrators. On your own computer, no setup code is needed.
4. Click **Create account and workspace**.

![The Set up TestCloudlet screen creates the first account and workspace.](images/light-auth-setup.png)

On a server without a browser, you can create the first account from the command line instead:

```bash
export TC_PASSWORD='a long passphrase of your own'
testcloudlet admin setup --email you@example.com --name "Your Name" --workspace QA \
  --password-env TC_PASSWORD
```

## Join a team server

On a team server, an administrator invites you. You never need the setup code.

### Accept your invitation

An Owner or Admin invites you with your email address and a role. When the server can send email, you receive this
message:

> **Subject:** Invitation to Payments QA on TestCloudlet
>
> You were invited to the TestCloudlet workspace Payments QA. Open this link to join (valid for 7 days): ...

When the server cannot send email, the administrator copies the invitation link and sends it to you another way.

1. Open the link in the invitation. The page shows the workspace, your email address, and your role.
2. If you are new, enter **Your name** and a **Password** of at least 12 characters, then click **Create account and
   join**.
3. If you already have an account on this server, click **Sign in to accept**. After you sign in, the invitation is
   accepted for you. If you are already signed in, click **Accept the invitation**.

![The invitation page. New users create their account here.](images/light-auth-invitation.png)

An invitation link works once and expires after 7 days. If it expired, ask the person who invited you for a new one.

### Sign in

1. Open the address of your TestCloudlet server, for example `https://testcloudlet.example.com`.
2. Enter your **Email** and **Password**, and click **Sign in**.
3. If your company uses single sign-on, click **Sign in with single sign-on** instead. This button appears only when
   an administrator has set it up.

If you forget your password, ask an administrator to reset it. Installation administrators set a new password on the
server with `testcloudlet admin reset-password`. After 10 failed sign-in attempts, the account is paused for 5
minutes.

To change your password, open your account menu (your initials in the top-right corner), click **Profile and access
tokens**, and use the **Password** section. Changing it signs out your other sessions.

## A tour of the interface

![The dashboard after sign-in. The sidebar is on the left, the header at the top.](images/light-page-dashboard.png)

**The sidebar** on the left has three groups:

| Group | Page | What you find there |
|---|---|---|
| | **New environment** (button) | The creation wizard |
| Work | **Dashboard** | Your environments, what needs attention, recent activity, and templates |
| | **Environments** | Every environment of the workspace, with filters |
| | **Projects** | Projects with their environments and blueprints |
| | **Bug reports** | Every bug report, with filters |
| | **Sharing** | Items shared with you, items you shared, and packages |
| | **Operations** | Every long-running action and its progress |
| Library | **Component catalog** | The services you can add: databases, queues, mocks, and more |
| | **Environment templates** | Ready-made environments to start from |
| Workspace | **Settings** | Workspace, members, targets, secrets, policies, AI, integrations, data, audit log, license |

At the bottom of the sidebar you see the version and the state of **live updates**: **Live** means pages update the
moment something changes; **Paused** or **Reconnecting** means pages refresh every 15 seconds instead. You can turn
live updates on or off in your profile, for example when a proxy blocks streaming connections.

**The header** at the top has, from left to right:

- the **workspace menu**, with the workspace name and your role. Click it to switch to another workspace or to open
  the workspace settings;
- the **search** box (**Ctrl+K**);
- the **Simulator enabled** badge, when the server runs the simulator;
- the **notifications** bell, with the number of unread notifications;
- the **theme** button (light, dark, or the same as your system);
- your **account menu**, with **Profile and access tokens**, **Notifications**, and **Sign out**.

**The dashboard** greets you and shows:

- counters: **Running**, **In progress**, **Need attention**, **Expiring soon**, **CPU in use**, and **Memory in
  use**;
- **Environments by state**, as a bar;
- **Failed and degraded** environments, so you can fix them first;
- **Your recent environments**, **Recent bug reports**, **Recent activity**, and items **Shared with you**;
- **Available templates** to start a new environment.

When the workspace has no environments yet, the dashboard shows three ways to start instead: **Start the wizard**,
**Browse templates**, and **Infrastructure only**.

When one of your environments expires within the next hour, a banner appears at the top of every page, with an
**Extend** button.

### Search and commands (Ctrl+K)

Press **Ctrl+K** (on a Mac: **Cmd+K**) or **/**, or click the search box in the header. The command palette opens.
Type a few letters to find a page, an environment, or a project, then press **Enter** to open it. The first entry,
**New environment**, starts the creation wizard.

![The command palette finds pages, environments, and projects.](images/light-page-command-palette.png)

### Notifications

The bell in the header shows your latest notifications. Click **Show all** to open the **Notifications** page, where
you can filter **All** or **Unread** and click **Mark all as read**.

You receive notifications when:

- an environment you own is ready, has failed, is degraded, or expires soon (60 and 10 minutes before);
- someone shares a bug report or an environment with you;
- someone mentions you in a comment (`@name`), assigns a bug to you, comments on a bug you take part in, or changes
  its status;
- a linked issue tracker changes the status of a bug.

When the server can send email, you also receive an email for shares (when the sender chooses **Notify them**),
mentions, and bugs assigned to you.

### Light and dark theme

Click the theme button in the header and choose **Light**, **Dark**, or **Same as the system**. You can also set it in
**Profile and access tokens → This browser → Theme**. The choice is saved in your browser only.

![The dark theme.](images/dark-env-01-overview.png)

## Your first environment in 10 minutes

In this example you create a complete web application from a template: a React frontend, an API, and a PostgreSQL
database. You only fill in the two application images.

1. On the dashboard, click **Start from a template**. (Or open **Environment templates** in the sidebar.)
2. Find **Single-page app + API + PostgreSQL** and click **Use template**. The creation wizard opens at step 2,
   **Mode and basics**. A yellow banner reminds you that templates leave the application images empty.

   ![Built-in environment templates.](images/light-page-templates.png)

3. Under **Names**, type a **Project** name (for example `customer-portal`) and an **Environment display name** (for
   example `Customer Portal QA`). TestCloudlet fills in the **Environment name** (`customer-portal-qa`).
4. Under **Where and how long**, keep the **Runtime target** (for example **Local Docker**) and the **Time to live**
   (the team default, for example 8 hours). Click **Next**.
5. On **Applications**, fill in the **Image** of the `frontend` and of the `api`, for example
   `ghcr.io/example/customer-portal-web:2.5.0` and `ghcr.io/example/customer-portal-api:2.5.0`. Click **Next**.
6. On **Infrastructure**, the template already added `postgres` (PostgreSQL 17). Keep the defaults. Click **Next**.
7. On **Connections**, you see that the frontend uses the API and the API uses PostgreSQL. Click **Next**.
8. On **Variables**, you see the variables each application receives, for example `DATABASE_URL`. Passwords are
   generated and hidden. Click **Next**.
9. On **Initialization**, you can add migrations or test data. For now, click **Review and validate**.
10. On **Review and validate**, check that **No problems found** appears, and look at the startup plan. Click
    **Create environment**.
11. Watch the progress: TestCloudlet prepares the runtime, creates the network, starts PostgreSQL, deploys the
    applications, checks readiness, and publishes the endpoints. You can close the browser; the work continues on the
    server.
12. When the environment is ready, its addresses appear, for example `http://localhost:20000` for the frontend.
    Click an address to open it, or click **Open the environment**.

![The environment is ready, with its published addresses.](images/light-wizard-10-ready.png)

**CLI:** you can create the same environment from a definition file. Save this as `customer-portal.yaml`:

```yaml
version: "1"
project:
  name: customer-portal
environment:
  name: customer-portal-qa
  ttl: 8h
applications:
  frontend:
    kind: frontend
    source: {type: docker, image: ghcr.io/example/customer-portal-web:2.5.0}
    ports:
      - {name: http, container: 80}
  api:
    kind: backend
    source: {type: docker, image: ghcr.io/example/customer-portal-api:2.5.0}
    ports:
      - {name: http, container: 8080}
    readiness: {type: http, path: /health}
services:
  postgres:
    type: postgresql
connections:
  - {from: frontend, to: api}
  - {from: api, to: postgres}
```

Then run:

```bash
testcloudlet login --server http://127.0.0.1:7600
testcloudlet env create -f customer-portal.yaml        # waits until every component is ready
testcloudlet env endpoints customer-portal-qa
```

When you are done, delete the environment so it frees its resources:
`testcloudlet env destroy customer-portal-qa --yes`. If you forget, the time to live stops it for you.

# Creating environments

You can create an environment in three ways:

- with the **creation wizard** in the web interface (no YAML needed);
- from an **environment template** or a **project blueprint**, which fills in the wizard for you;
- from a **definition file** (YAML or JSON), in the wizard or with the CLI.

All three produce the same definition, and the same validation checks it.

## The creation wizard

Open the wizard in any of these ways:

- click **New environment** at the top of the sidebar;
- on the **Environments** page or the dashboard, click **New environment**;
- press **Ctrl+K** and choose **New environment**;
- on a project page, click **New environment from blueprint** (or **New environment**).

The wizard has nine steps. The steps are listed on the left. You can move between steps freely with **Back** and
**Next**, or by clicking a step in the list. Each step shows how many problems it has ("2 to fix"), and the list shows
the total number of errors.

Nothing is created on the server until the last step. The wizard saves your draft in your browser every few seconds
("Draft saved at ..."). If you close the browser and open the wizard again, it asks **Continue where you left off?**
Click **Continue the draft** or **Start over**. Secret values are never saved in the browser; enter them again.

At the top right you find two more controls:

- **Forms** and **YAML** switch between the forms and the definition as YAML text. Both edit the same definition, so
  you can switch at any time.
- **Discard draft** deletes the draft from your browser.

![The steps of the wizard, and step 1, Start.](images/light-wizard-01-start.png)

### Step 1: Start

Choose how you want to start:

| Choice | What happens |
|---|---|
| **Blank environment** | You start with nothing and add your applications and services. |
| **Environment template** | You pick a ready-made stack, for example "Web app + PostgreSQL + Redis". Templates leave your application images empty; you fill them in on the Applications step. |
| **Project blueprint** | You start from the saved standard definition of a project. |
| **Import YAML or JSON** | You open or paste a TestCloudlet definition file, then click **Load into the wizard**. |
| **Import Docker Compose** | You convert a `docker-compose.yml` file. See [Import Docker Compose, Procfile, and .env files](#import-docker-compose-procfile-and-env-files). |
| **Existing environment** | You copy the definition of another environment. No data is copied, and new passwords are generated. To copy the data too, use **Clone with data** on the environment page. |
| **Describe it** | You describe the environment in your own words, and AI drafts it. This choice appears only when AI assistance is on. See [AI assistance](#ai-assistance). |

### Step 2: Mode and basics

![Step 2, Mode and basics.](images/light-wizard-02-basics.png)

**What do you want TestCloudlet to manage?**

- **Deploy my application.** TestCloudlet builds or pulls your applications and creates their databases, caches, and
  queues. This is called full mode.
- **Connect an existing application.** Your application already runs somewhere. TestCloudlet creates only fresh
  dependencies and shows you how to connect your application to them. This is called infrastructure-only mode. See
  [Infrastructure-only mode](#infrastructure-only-mode).

You can change the mode later. When you apply the change, TestCloudlet shows exactly what it creates, replaces, or
removes.

**Names:**

- **Project**: choose an existing project, or type a new name. A new project is created with the environment.
- **Project display name** and **Environment display name**: the names shown in lists. They can contain spaces.
- **Environment name**: lowercase letters, digits, and hyphens, unique within the project. TestCloudlet suggests it
  from the display name. You use it in the CLI, for example `customer-portal-qa`.
- **Description (optional)**.

**Where and how long:**

- **Runtime target**: where the environment runs. Individual components can choose other targets in their advanced
  options. When you pick the simulator, the badge **Simulated — no containers are created** appears.
- **Time to live**: how long the environment exists. You can choose 2 hours, 8 hours, 24 hours, 3 days, or 7 days,
  up to the workspace maximum. The team default is marked. **No expiration** appears only if your role may create
  environments without expiration.
- **When it expires**: **Stop the components and keep the data** (the default), or **Delete the environment**.

### Step 3: Applications

Applications are the software you test. Click **Add application** and choose a kind:

| Kind | Use it for |
|---|---|
| **Frontend** | A web frontend. It gets a public port automatically. |
| **Backend / API** | An API or a server-rendered web application. It gets a public port automatically. |
| **Worker** | A process that consumes queues or does background work. |
| **Scheduler** | A process that runs scheduled work. |
| **Job** | A program that runs to completion when you start it, with parameters (for example a report or a data import). |
| **Function** | A serverless function: AWS Lambda, Azure Functions, or Google Cloud Functions. |
| **Toolbox** | A container with tools, used by test runners. |
| **Other service** | Any other application component. |
| **External application** | An application that is already deployed elsewhere, for example a shared identity service. |

![Step 3, Applications, with a frontend and an API from Docker images.](images/light-wizard-03-applications.png)

Each application has:

- a **Name**. It is also the application's host name inside the environment. Other components reach it by this name,
  for example `http://api:8080`.
- a **Kind** and an optional **Description**;
- a **Source**: where the application comes from (see below);
- **Ports**: the ports it listens on;
- **Ready when**: how TestCloudlet checks that it is ready;
- **Advanced options**.

#### Sources

Choose the source with the buttons under **Source**. Each source shows only the fields it needs.

| Source | Fields | Notes |
|---|---|---|
| **Docker image** | **Image** (for example `registry.example.com/payments/api:2.5.0`), **Pull policy** (**If not present**, **Always**, or **Never** for local images only), **Registry credentials** | Registry credentials are only needed for private registries. They are a secret, never a plain value. |
| **Git repository** | **Repository URL** (`https://...` or SSH such as `git@git.example.com:payments/api.git`), **Branch, tag, or commit**, **Folder in the repository**, **Authentication** (**Public repository**, **Access token**, **User name and password**, or **SSH key**) with a **Credential secret**, **Include submodules**, **Fetch Git LFS files**, and the build strategy | `http://`, `git://`, and `file://` URLs are not allowed. |
| **Dockerfile** | **Build context**, **Dockerfile**, **Build target (stage)**, **Build context archive (optional)**, **Build arguments** | Upload the folder as `.zip` or `.tar.gz` when the build host cannot read it. |
| **Local project** | **Project archive** (upload the folder as `.zip` or `.tar.gz`), **Path**, and the build strategy | TestCloudlet builds the uploaded folder on the runtime target. A path alone only works when the server runs on your own computer. The CLI uploads folders for you. |
| **Executable** | **Runtime** (Java `.jar`, Node.js, Python, .NET framework-dependent `.dll`, Linux binary, or static files served by Nginx), **Runtime version**, a **Download URL** with its **SHA-256**, or an uploaded **Executable or archive**, **Start command (archives)**, **Arguments** | A download URL always needs its SHA-256 checksum. Windows executables cannot run in Linux containers. |
| **Function** | **Platform** (AWS Lambda, Azure Functions, Google Cloud Functions), **Runtime** (for example `python3.12`), **Handler**, **Code folder** or a Git repository with a branch | Functions are built on the provider's official base images. |
| **External app** | **URL of the running application**, **Health check path (optional)**, **Expected status** | TestCloudlet does not deploy or change it. It only checks that it answers. |
| **Helm chart** | **Chart**, **Chart repository**, **Chart version**, **Values files** | Only on Kubernetes targets. |
| **Manifests** | **Manifests folder or file**, **Use Kustomize** | Only on Kubernetes targets. |

#### Builds with and without a Dockerfile

Git repositories and local projects are built into images. Choose the **Build strategy**:

| Build strategy | What TestCloudlet does |
|---|---|
| **Automatic** (default) | Uses the project's Dockerfile when there is one. Otherwise it detects the stack and generates the build. |
| **Dockerfile** | Builds the Dockerfile you name (**Dockerfile path**, **Build target (stage)**). |
| **Runtime and commands I choose** | Uses the **Runtime**, **Version**, **Install command**, **Build command**, **Start command**, **Port**, **Output folder (static sites)**, **Java application server (WAR/EAR)**, and **System packages** that you enter. |
| **Cloud Native Buildpacks** | Builds with a buildpacks **Builder image** on the build host. |

Stack detection recognizes Node.js (npm, Yarn, pnpm, Bun), Python (uv, Poetry, PDM, pip, Pipenv), Java (Maven and
Gradle), .NET, Go, Ruby, PHP, Rust, Elixir, Deno, and static sites. It reads versions from the project when they are
declared (for example `.nvmrc` or `requires-python`); otherwise it uses the current long-term-support version. When the
project has a `Procfile`, its `web` process becomes the start command. The build step of the creation progress shows
the detected build plan.

**Build arguments** are values passed to the build, for example `NODE_ENV`. Never put secrets in build arguments: they
can be read from the image history. Use **Build secrets** instead: they are passed as BuildKit secrets, and their
value must be a secret reference such as `${secret.NPM_TOKEN}`.

If TestCloudlet cannot detect how to build the project, validation reports `TC-SRC-012`. Choose **Runtime and
commands I choose** and enter the commands, or add a Dockerfile. When AI assistance is on, the **Build help** box can
propose a build from the project's file list or README; click **Apply these settings** to use it.

#### Ports and publishing

Under **Ports**, click **Add port** and enter:

- **Name**: a short name such as `http`;
- **Container port**: the port the application listens on inside its container;
- **Published**: **Automatic** (a free port from the target's range), **Fixed port** (you choose the **Public port**),
  or **Internal only**. Frontends and APIs are published on an automatic port unless you choose otherwise; other
  kinds are internal unless you publish them;
- **Protocol**: `http`, `https`, `tcp`, `udp`, or `grpc`.

Published ports can be opened from your computer. Internal ports can only be reached by other components of the
environment, by component name.

> **Tip:** Prefer automatic ports. Two environments can never get the same automatic port, while a fixed port fails
> when something else uses it (`TC-NET-002`).

#### Ready when

TestCloudlet waits until each component is ready before it starts the components that depend on it. Choose how it
checks:

| Choice | Check |
|---|---|
| **HTTP request succeeds** | An HTTP request to **Path** on **Port** returns a status from 200 to 399 |
| **TCP port accepts connections** | The port accepts a connection (the default for applications with ports) |
| **gRPC health check passes** | The standard gRPC health check answers |
| **Command succeeds** | A command inside the container exits with code 0 |
| **Container is running** | The container runs (the default for applications without ports) |
| **Immediately** | No check |

**Maximum wait** is 5 minutes by default. Raise it for slow starts, such as large Java applications or long migrations.

#### Advanced options

Click **Advanced options** to see:

- **Command** and **Entrypoint**: replace the image defaults. Arguments are split at spaces; use quotes for
  arguments with spaces.
- **Working folder**;
- **CPU limit** (for example `0.5`) and **Memory limit** (for example `512Mi`);
- **GPUs** (only on targets with GPUs) and **Replicas**;
- **Platform**: `linux/amd64`, `linux/arm64` (emulated on amd64 targets), or `windows/amd64` (Windows targets). See
  [Platforms and runtime targets per component](#platforms-and-runtime-targets-per-component).
- **Runtime target**: run this application on another target than the environment's;
- **Starts after**: components that must be ready first (connections already do this);
- **Requires**: capabilities the application needs, for example `postgresql` or `message-broker`. Validation checks
  that a matching service is connected (`TC-DEP-004`).
- **Extra host names**: more DNS names for the application inside the environment, for example `api.shop.local`.

Sidecars, mounted files, and volumes are set in the YAML view.

#### Jobs and their parameters

A **Job** does not start with the environment. You run it when you need it, on the **Jobs** tab of the environment.
Turn on **Run once when the environment is created** to run it once at creation. Under **Parameters**, click **Add
parameter** to define values that are asked for when you run the job. Use them as `${param.NAME}` in the command or in
variables.

### Step 4: Infrastructure

Infrastructure services are created for this environment only, with their own data and generated passwords.

![Step 4, Infrastructure: a PostgreSQL service and its initial data.](images/light-wizard-04-infrastructure.png)

To add a service:

1. Under **Add a service**, type in the search box (for example `postgres`, `queue`, or `mail`), or click a category:
   AI, Cache, Cloud emulation, Database, Messaging, Observability, Search, Storage, Test support, or Web.
2. Click **Add** on the service.

Each service has:

- a **Name** (also its host name inside the environment), a **Version**, and a **Storage size**;
- the settings of its template. For PostgreSQL these are **Database name**, **Username**, **Password**, **Extra
  databases**, and **Extensions**. Passwords are **Generated** for each environment by default and stored as secrets;
  click **Use my own secret** to use one of yours.
- **Publish the main port to the runtime host**: turn it on to connect a database tool or an application outside the
  environment. It is on by default in infrastructure-only mode. In a definition file this is `expose: true`.
- **Initial data**: how the service starts. You can start empty, run scripts or load files, upload a backup, copy from
  an existing database, restore a snapshot, or use an existing database instead. See
  [Where data comes from](#where-data-comes-from).
- **Advanced options**: **CPU limit**, **Memory limit**, **Custom image** (a compatible team image, for example with
  data inside), **Platform**, **Runtime target**, **Extra host names**, and **Extra container variables**.

The [Component catalog](#the-component-catalog) describes every service, with its versions, settings, connection
presets, and snapshot support. A service marked **Needs approval** can be used only after an Admin approves its
template.

#### External dependencies

External dependencies are services outside the environment: payment gateways, email providers, identity providers, or
an existing database. Click **Add external dependency** and choose a **Mode**:

| Mode | Use it when |
|---|---|
| **Real** | The application must use the real service. Enter its **URL**. |
| **Sandbox** | The provider has a test endpoint. Enter its **URL**. |
| **Mock** | A local mock inside the environment replaces the service. |

For a mock, choose the **Mock** template: `wiremock` (HTTP APIs), `mailpit` (email), `keycloak` (identity),
`localstack` (AWS services), `minio` (object storage), `stripe-mock` (payments), or `azurite` (Azure Storage). Under
**Intercept host names**, list host names that should point to the mock inside the environment, for example
`api.stripe.com`. Under **Recorded mappings (optional)**, upload WireMock mappings recorded from the real or sandbox
service; the mock replays them offline.

TestCloudlet never replaces an external dependency with a mock on its own: you always choose the mode. Every external
dependency shows a badge, **Real**, **Sandbox**, or **Mock**, and bug reports record the mode.

When the dependency is an existing database, choose its type under **Is it a database or another catalog service?**
and enter its **Host**, **Port**, **Database**, **User name**, and **Password**. See
[Use an existing database](#use-an-existing-database).

### Step 5: Connections

A connection tells TestCloudlet that one component uses another. It does three things:

1. It injects environment variables into the application, so it knows how to reach the service.
2. It makes the application wait until the service is ready.
3. It draws an arrow in the architecture graph.

![Step 5, Connections: the graph and the list.](images/light-wizard-05-connections.png)

TestCloudlet suggests connections under **Suggested connections**. Click **Accept**, **Reject**, or **Accept all**.
It suggests these, in this order:

1. applications to services that match what they **Require**;
2. backends to every database, cache, message broker, search, storage, and cloud emulation service;
3. workers, schedulers, and jobs to every message broker and database;
4. server-side applications to an observability stack;
5. frontends to every backend;
6. applications to external dependencies whose names appear in their variables.

To add a connection yourself, drag from the edge of one component to another in the graph, or click **Add
connection** and choose **From** and **To**.

Each connection has a **Variable preset**: the set of variables it injects. The default fits most applications:

| Connected to | Preset | Injected variables |
|---|---|---|
| PostgreSQL | Generic (default) | `DATABASE_HOST`, `DATABASE_PORT`, `DATABASE_NAME`, `DATABASE_USER`, `DATABASE_PASSWORD`, `DATABASE_URL` |
| PostgreSQL | libpq | `PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER`, `PGPASSWORD` |
| PostgreSQL | Spring Boot | `SPRING_DATASOURCE_URL`, `SPRING_DATASOURCE_USERNAME`, `SPRING_DATASOURCE_PASSWORD` |
| PostgreSQL | .NET | `ConnectionStrings__Default` |
| Redis | Generic | `REDIS_HOST`, `REDIS_PORT`, `REDIS_URL` |
| RabbitMQ | Generic | `RABBITMQ_HOST`, `RABBITMQ_PORT`, `RABBITMQ_USER`, `RABBITMQ_PASSWORD`, `RABBITMQ_URL` |
| An application, from a frontend | Browser (public URL) | `API_BASE_URL`: the public address, because browser code calls it |
| An application, from anything else | Internal address | `<NAME>_URL`, `<NAME>_HOST`, `<NAME>_PORT` |
| An external dependency | Generic | `<NAME>_URL` |

The catalog page of each service lists all its presets. Click the arrow at the end of a row (**More options**) to set:

- **Variable prefix**: renames the injected variables, for example `ORDERS_DB` gives `ORDERS_DB_HOST`. Use it when two
  connections would inject the same variable (`TC-CON-004`).
- **Reachable on localhost port**: for applications that expect a dependency on `localhost`, for example
  `localhost:5432`. A small forwarder makes that address reach the service.
- **Wait until ... is ready before starting ...**: on by default.
- **Capture HTTP traffic (HAR)**: records the HTTP traffic of this connection.
- **Add or override variables of this connection**.

To slow down or break a connection while you test (fault injection), use the **Architecture** tab of the running
environment. See [Architecture tab](#architecture-tab).

### Step 6: Variables

This step lists the environment variables of every application.

![Step 6, Variables: generated values and their sources.](images/light-wizard-06-variables.png)

- Rows with the source **Automatically generated (connection to ...)** come from connections. Click **Override** to
  set your own value; the row then shows **Overridden**, and **Reset to the generated value** brings the generated
  value back.
- Click **Add variable** to add your own, for example a feature flag.
- Values from secrets are always masked.
- If you type a value that looks like a credential into a normal variable (for example a variable named `PASSWORD` or
  `TOKEN`), TestCloudlet asks **This looks like a credential. Store it as a secret?** Click **Store as secret**. The
  value goes into the secret store, and the definition keeps only a reference such as `${secret.PAYMENT_API_KEY}`.
- Click **Import .env** to read a `.env` file into an application. Values that look like credentials (passwords,
  tokens, keys) become secrets.
- Under **Defaults for all applications**, add settings that every application gets, such as the time zone (`TZ`) or
  the log level. A value set on an application wins over the default.

### Step 7: Initialization

Initialization steps prepare the environment after its services start: migrations, SQL scripts, test data, and setup
calls.

![Step 7, Initialization, and Schedules.](images/light-wizard-07-initialization.png)

Click **Add step** and choose one:

| Step | What it does |
|---|---|
| **Run database migrations** | Runs a one-off job with the application's image, before the application starts |
| **Execute an SQL script** | Runs SQL inside a database service: **Write SQL**, or **Upload a file** |
| **Load seed data** | Loads seed files, for example SQL, CSV, JSON, or NDJSON, depending on the service (see [Run scripts or load seed files](#run-scripts-or-load-seed-files)) |
| **Restore a snapshot** | Restores a known database state |
| **Run a setup command** | Runs a command inside a running component, for example a cache warm-up |
| **Call an HTTP endpoint** | Calls a setup endpoint and checks the status code |

Each step has:

- **Step name** and **Runs in** (the component it runs in);
- **Runs after**: components or steps that must be ready or finished first. The default is "its target is ready";
- **Must finish before**: components that wait for this step. For example, migrations must finish before the API
  starts;
- **When**: **On first creation only** (the default) or **On every start**;
- **Timeout**: 10 minutes by default.

Steps run in the order of the list. Drag them, or use **Move up** and **Move down**, to change the order. Uploaded
files are stored by their checksum.

**Schedules** run a command in a component, or a job, on a cron schedule. Click **Add schedule**, enter a **Name** and
a **Cron** expression (five fields, for example `*/15 * * * *` for every 15 minutes), and choose what **Runs**: **A
command in a component** or **A job**. Schedules use the environment's time zone: the `TZ` variable under **Defaults
for all applications**, or UTC. Runs that fall while the environment is stopped are skipped.

### Step 8: Review and validate

TestCloudlet checks the whole definition before anything is created.

![Step 8, Review and validate.](images/light-wizard-08-review.png)

- **Validation** lists every problem in plain language with a suggested solution. Click **Go to the field** to jump to
  the field. Common problems have a one-click fix, for example **Store as a secret** or **Use an automatic port**.
  Warnings do not block creation; errors do.
- **Architecture** shows the components and their connections.
- **Startup plan** shows the waves: each wave starts after the previous wave is ready. Initialization steps run
  between the waves.
- **Published endpoints** lists the ports that will be published. The addresses are allocated when the environment
  is created.
- **Estimated resources** adds up CPU, memory, and storage, and shows the team quota.
- **Definition (YAML)** shows what the forms produced. Click the copy button or **Download** to keep it, for example
  in your repository.

When **No problems found** appears, click **Create environment**.

### Step 9: Create

TestCloudlet saves the draft, stores the secrets you entered, and starts the creation. The progress shows each phase
and step with its duration:

1. Preparing runtime
2. Creating network
3. Starting infrastructure
4. Initializing databases
5. Building application images
6. Scanning images for vulnerabilities (when the workspace scans images; see [Image scanning](#image-scanning))
7. Deploying application components
8. Checking readiness
9. Publishing endpoints

Click **Output** next to a step to read its log. Builds and the start of infrastructure run in parallel where
possible. You can close the browser: the creation continues on the server, and you find it again on the
**Operations** page. **Cancel** stops the creation and removes what was created.

![Step 9, Create: the live progress.](images/light-wizard-09-progress.png)

When the environment is ready, its published addresses appear with **Open the environment** and **Create another**.
If the creation fails, see [When something fails](#when-something-fails).

## Environment templates

An environment template is a complete, reusable stack. Open **Environment templates** in the sidebar.

TestCloudlet includes these built-in templates:

| Template | Contains |
|---|---|
| AI service + Ollama + pgvector | An AI application with local models from Ollama and embeddings in PostgreSQL |
| Data pipeline (job + object storage + PostgreSQL) | A batch job that reads files from MinIO and writes results to PostgreSQL |
| .NET API + SQL Server | An ASP.NET Core API with Microsoft SQL Server |
| Event-driven workers with RabbitMQ | An API that publishes messages, workers that consume them, and PostgreSQL |
| Infrastructure for an existing application | New PostgreSQL, Redis, and RabbitMQ for an application that runs elsewhere |
| IoT backend + MQTT | An ingestion backend with Mosquitto (MQTT), PostgreSQL, and a worker |
| Microservices with Kafka | Several services that talk through Kafka, with an observability stack |
| Mobile backend + Android emulator | An API with PostgreSQL, an Android emulator, and Appium |
| SaaS integration with mocks | An application with local mocks for a payment API, email, and single sign-on |
| Serverless functions + LocalStack | AWS Lambda functions with S3, SQS, SNS, and DynamoDB from LocalStack |
| Single-page app + API + PostgreSQL | A React, Vue, or Angular frontend, a backend API, and PostgreSQL |
| Spring Boot + Oracle | A Spring Boot application with Oracle Database Free |
| Web app + PostgreSQL + Redis | A server-rendered web application or API with PostgreSQL and Redis |
| WordPress + MySQL | A WordPress site with MySQL and an email inbox |

On a template card:

- click **Use template** to open the wizard with the template;
- click the code icon to see the template's YAML.

**Save your own template:** open an environment, click **More → Save as environment template…**, and enter a
**Template name**, a **Key**, a **Category**, and a **Description**. Click **Save template**. Your teammates find it
under **Saved by your team** on the templates page. Secret values are never part of a template; references stay.
Saving with the key of an existing template replaces it. Only Owners and Admins can replace other people's templates.
To delete a saved template, click its delete icon on the templates page.

## Project blueprints

A project blueprint is the standard definition of a project. New environments of the project start from it.

- **Save a blueprint:** open an environment of the project and click **More → Save as project blueprint**.
- **Use it:** open the project (**Projects** in the sidebar), and click **New environment from blueprint**. Or choose
  **Project blueprint** on the wizard's first step.

The project page shows the blueprint as YAML, with **Copy YAML** and **Download**. It also lists the project's
environments, and has **Edit** (display name and description) and **Delete** (only when the project has no
environments).

![A project page with its environments and blueprint.](images/light-page-project.png)

**CLI:** `testcloudlet project create customer-portal --display-name "Customer Portal"` creates a project, and
`testcloudlet project list` lists them. Projects are also created automatically with their first environment.

## The component catalog

Open **Component catalog** in the sidebar to see every service you can add. Search, or filter by category. Click a
service to see its details:

- a description and how to connect to it;
- **Versions**, with the image of each version and the default;
- **Settings**, with types and defaults;
- **Connection presets** and the variables they inject;
- **Outputs**: the values other components can reference, such as `host`, `port`, `url`, and `password`;
- **Snapshot strategies**: how its data is backed up, and whether the backup is application-consistent;
- default resources and minimum memory, and security notes.

![The details of the PostgreSQL template in the catalog.](images/light-page-catalog-postgresql.png)

The catalog contains 36 components:

| Category | Components |
|---|---|
| Database | PostgreSQL (with PostGIS, pgvector, and TimescaleDB variants), MySQL, MariaDB, Microsoft SQL Server, Oracle Database Free, MongoDB, Apache Cassandra, Neo4j, ClickHouse, DynamoDB Local |
| Cache | Redis, Valkey, Memcached |
| Messaging | RabbitMQ, Apache Kafka, ActiveMQ Artemis, NATS, Mosquitto (MQTT) |
| Search | Elasticsearch, OpenSearch |
| Storage | MinIO |
| Cloud emulation | LocalStack (AWS), Azurite (Azure Storage) |
| Observability | Observability stack (Grafana LGTM: OpenTelemetry collector, Prometheus, Loki, Tempo, Grafana) |
| AI | Ollama (local language models) |
| Web | Nginx |
| Test support | WireMock, Mailpit, Keycloak, Stripe mock, Selenium browser, Android emulator, Appium server, Toxiproxy, mitmproxy, Adminer |

**CLI:** `testcloudlet template list` lists the catalog, and `testcloudlet template show postgresql` shows one
template with its documentation.

Owners and Admins can install more component templates with **Install template**. Templates are YAML data, not code.
An installed template is marked **Needs approval** until an Owner or Admin opens it and clicks **Approve this
template**; until then, validation reports `TC-SVC-006` for environments that use it.

## Definition files (YAML)

Every environment has a definition. You can see and edit it on the **Definition** tab, download it from the wizard,
and create environments from it with the CLI. YAML is never required, but it is handy when you want to keep the
definition in your repository or create environments in a pipeline.

A definition has these sections:

```yaml
version: "1"                  # always "1"
project:
  name: payment-platform
environment:
  name: payment-qa
  mode: full                  # or infrastructure-only
  ttl: 8h
  on_expire: stop             # or destroy
applications:                 # the software you test
  payment-api:
    kind: backend
    source:
      type: git
      repository: https://git.example.com/payments/api.git
      ref: release/2.5
      auth: {type: token, secret: "${secret.GIT_TOKEN}"}
    environment:
      PAYMENT_API_KEY: ${secret.PAYMENT_API_KEY}
    ports:
      - {name: http, container: 8081}
    readiness: {type: http, path: /health}
services:                     # infrastructure from the catalog
  postgres:
    type: postgresql
    version: "16"
    settings: {database: payment_db}
    storage: 5Gi
externals:                    # dependencies outside the environment
  payment-gateway:
    mode: sandbox
    url: https://sandbox.payments.example.com
connections:
  - {from: payment-api, to: postgres}
  - {from: payment-api, to: payment-gateway}
initialization:
  - name: migrate
    action: job
    target: payment-api
    command: ["alembic", "upgrade", "head"]
    after: [postgres]
    before: [payment-api]
```

The [Definition file quick reference](#definition-file-quick-reference) lists every section and field.

### References

Values can refer to other components with `${...}`. TestCloudlet fills them in when the environment starts.

| Reference | Value |
|---|---|
| `${service.postgres.host}`, `.port`, `.url`, `.username`, `.password`, `.database` | An output of a service (each template lists its outputs) |
| `${app.api.host}`, `.port`, `.internal_url` | The internal address of an application |
| `${app.api.public_url}`, `.public_host`, `.public_port` | The published address of an application |
| `${app.api.port.http}` | A named port of an application |
| `${external.payment-gateway.url}` | The URL of an external dependency (or of its mock) |
| `${secret.NAME}` | A secret, looked up in the environment, then the project, then the workspace |
| `${environment.name}`, `${environment.id}`, `${environment.short_id}`, `${project.name}` | Names and IDs |
| `${param.NAME}` | A parameter of a job (only in jobs) |

A value can mix text and references, for example
`jdbc:postgresql://${service.postgres.host}:${service.postgres.port}/payments`. Write `$${` for a literal `${`. When
any part of a value is secret, the whole value is treated as a secret: it is masked and never exported.

### Validate a definition

Validation checks every rule and explains each problem with a code, the field, and a suggested fix. It runs in the
wizard, on the **Definition** tab, in the API, and in the CLI:

```bash
testcloudlet validate testcloudlet.yaml            # exit code 3 when the file has errors
# without a server: the built-in catalog, and no checks of secrets
testcloudlet validate testcloudlet.yaml --offline
testcloudlet validate testcloudlet.yaml --set services.postgres.version=16
```

`--set path=value` overrides any field without changing the file. It works with `env create` and `env apply` too, for
example `--set applications.api.source.image=registry.example.com/api:$GIT_SHA` in a pipeline.

For autocompletion in your editor, use the JSON Schema of the definition at `/api/v1/definitions/schema` on your
server.

These validation messages are the most common:

| Code | Message (shortened) | What to do |
|---|---|---|
| `TC-DEF-002` | "A field" is required. | Fill in the field. |
| `TC-DEF-003` | Unknown field "...". | Remove it or check the spelling; the message suggests the closest name. |
| `TC-DEF-005` | "..." is not a valid name. | Use lowercase letters, digits, and hyphens, starting with a letter. |
| `TC-DEF-009` | The file is not valid YAML or JSON. | Fix the syntax at the line shown. |
| `TC-REF-002` | The reference refers to "...", which does not exist. | Check the component name. |
| `TC-REF-004` | The secret "..." does not exist. | Create the secret in **Settings → Secrets**, or enter it in the wizard. |
| `TC-CON-004` | A variable is injected by more than one connection. | Set a **Variable prefix** on one connection. |
| `TC-DEP-002` | Dependency cycle: a → b → a. | Remove one of the dependencies. |
| `TC-DEP-004` | "api" requires postgresql, but no postgresql service is connected. | Add the service and connect it, or connect an existing one. |
| `TC-NET-001`, `TC-NET-002` | A public port is used twice, or already used on the target. | Use an automatic port. |
| `TC-NET-004` | Docker cannot publish ports when outbound traffic is denied. | Allow egress, or remove the published ports. |
| `TC-ENV-003` | "..." looks like a secret but has a plain value. | Store it as a secret (a warning). |
| `TC-SRC-010` | The image uses the `latest` tag. | Pin a version (a warning). |
| `TC-SRC-012` | TestCloudlet could not detect how to build "...". | Choose a runtime and enter the commands, or add a Dockerfile. |
| `TC-SRC-016` | The path refers to the server's own disk. | Upload the folder (the CLI and the web interface do this), or use a Git repository. |
| `TC-SVC-002` | The template does not support version "...". | Choose a supported version; the message lists them. |
| `TC-MODE-001` | Infrastructure-only environments cannot deploy applications. | Switch to full mode, or use an external source. |
| `TC-TTL-001` | The TTL is longer than the workspace maximum. | Use the maximum or less. |
| `TC-EXT-001` | An external dependency is not reachable from the target. | Check the URL, the VPN, or the firewall (a warning, unless the policy requires reachability). |

The complete list of codes users meet is in [Error codes](#error-codes).

### Export a definition

On the environment page, click **More** and choose **Export YAML**, **Export YAML with pinned versions**, or **Export
JSON**. Pinned versions write the exact image digests and template versions, so the export recreates exactly this
environment. An export never contains secret values or generated passwords; it keeps secret references.

**CLI:** `testcloudlet env export customer-portal-qa --pin --out customer-portal.yaml`

## Import Docker Compose, Procfile, and .env files

### Docker Compose

TestCloudlet converts a `docker-compose.yml` file into a definition:

- well-known images (for example `postgres`, `mysql`, `redis`, `rabbitmq`, `mongo`, Kafka, Elasticsearch, MinIO,
  Keycloak, Mailpit, and more) become catalog services, and their settings (database name, user, password) are
  copied;
- other services become applications: `image:` becomes a Docker image source, and `build:` becomes a Dockerfile
  source;
- ports, environment variables, and `depends_on` are mapped;
- literal passwords are moved to secrets;
- anything that cannot be mapped is listed in an import report: bind mounts (use files or initialization steps
  instead), volumes shared by several services, and keys such as `privileged` or `network_mode`.

In the web interface:

1. Open the wizard and choose **Import Docker Compose**.
2. Enter the **Project name** and the **Environment name**.
3. Click **Open docker-compose.yml**, or paste the file into **Compose file**.
4. Keep **Turn well-known images (postgres, redis, rabbitmq, …) into catalog services** on, unless you want to keep
   them as plain images.
5. Click **Convert**. Read the **Import report: review these items**. If literal passwords were found, store them as
   secrets on the Variables step.
6. Click **Continue with this definition**.

**CLI:**

```bash
testcloudlet import compose docker-compose.yml --project shop --environment qa \
  --out testcloudlet.yaml
```

Add `--profile NAME` to include Compose profiles, and `--offline` to convert without a server.

### Procfile

When TestCloudlet generates the build of a Git repository or local project (the **Automatic** build strategy without
a Dockerfile), the `web` process of the project's `Procfile` becomes the start command.

### .env files

On the **Variables** step, click **Import .env** next to an application, open or paste the file, and click
**Import**. Normal values become variables; values that look like credentials become secrets, and the definition only
references them.

### Monorepos

A monorepo contains several applications in one repository. Add one application per app, all with the same
**Repository URL** and **Branch, tag, or commit**, and set **Folder in the repository** to each app's folder (for
example `apps/web` and `services/api`). Each application is built from its own folder.

## Platforms and runtime targets per component

Most environments run on one runtime target and on its native platform. When you need more, each application and
service can choose its own **Platform** and **Runtime target** in its advanced options:

```yaml
applications:
  legacy-portal:              # ASP.NET on IIS
    platform: windows/amd64
    target: windows-lab       # a Windows Docker host in Windows-container mode
    source: {type: docker, image: registry.example.com/portal:4.2-ltsc2022}
  edge-agent:
    platform: linux/arm64
    target: graviton-pool     # an arm64 Docker host
    source: {type: git, repository: https://git.example.com/edge/agent.git}
  api:                        # the environment's own target
    source: {type: docker, image: registry.example.com/api:2.5.0}
```

| Situation | What happens |
|---|---|
| The platform matches the target | The component runs natively. |
| Another CPU architecture (amd64 and arm64) on the same target | It runs under emulation when the target supports it, with the warning `TC-RT-003` (slower). Without emulation, validation stops with `TC-RT-004`. |
| A Windows application | It needs a Windows target in Windows-container mode. |
| Components on different targets | Each target gets its own network. Connections between targets use the published address of the component, so the service you connect to must publish its port (`expose: true`), or validation reports `TC-CON-008`. |
| Source builds for Kubernetes | Clusters do not build images. The target needs a registry and a build target, or validation reports `TC-SRC-009`. |
| A component needs a host device or extra rights | For example an Android emulator needs `/dev/kvm`. The target's administrator must allow the device (`TC-RT-005`) or the Linux capability (`TC-RT-006`). |

The architecture graph colors components by target, and the environment is ready only when the components on all its
targets are ready. Deleting the environment cleans up every target.

## Infrastructure-only mode

Use infrastructure-only mode when your application already runs somewhere (a development server, a shared QA
environment, or your own computer) and you only need fresh databases, caches, and queues for it.

1. In the wizard, choose **Connect an existing application** on **Mode and basics**. (Or click **Infrastructure
   only** on the empty dashboard, or use the template **Infrastructure for an existing application**.)
2. On **Applications**, enter where your application runs: the **URL of the running application** and, optionally, a
   health check path. You can also skip this and only create infrastructure.
3. On **Infrastructure**, add the services. Their main ports are published to the runtime host by default, so your
   application can reach them.
4. Create the environment.
5. Open the **Endpoints** tab. Under **Configure your application with these values**, you find the host, port, and
   credentials of each service. Point your application to them.

TestCloudlet does not deploy or change your application. If your application cannot be reconfigured, the new services
are still useful for separate test clients and tools, but TestCloudlet cannot replace the dependencies your
application already uses.

**CLI:** this definition creates PostgreSQL and Redis for an existing application.

```yaml
version: "1"
project:
  name: shop
environment:
  name: qa
  mode: infrastructure-only
  ttl: 8h
services:
  postgres:
    type: postgresql
    version: "17"
  redis:
    type: redis
```

```bash
testcloudlet env create -f testcloudlet.yaml
testcloudlet env endpoints shop/qa
testcloudlet env credentials shop/qa postgres
```

# Working with an environment

## Find your environments

Open **Environments** in the sidebar. The list shows every environment of the workspace with its **State**,
**Components** (how many are ready), **Owner**, **Target**, **Expires**, and **Updated**. Use the filters at the top:
**Search** (name or display name), **State**, **Project**, **Only mine**, and **Include deleted**.

![The Environments page.](images/light-page-environments.png)

Click an environment to open it. The **…** menu at the end of each row offers quick actions: **Open**, **Create** (for
drafts), **Start**, **Stop**, **Restart**, **Duplicate**, **Edit definition**, **Share**, **View logs**, and
**Delete**. Actions you are not allowed to do are disabled, and a tooltip says why.

**CLI:** `testcloudlet env list` (add `--mine`, `--project NAME`, or `--all-states`), and
`testcloudlet env status ENVIRONMENT`. Commands accept the environment's ID (`env_...`), its name, or
`project/name` when names repeat across projects.

## The environment page

![The environment page, Overview tab.](images/light-env-01-overview.png)

**The header** shows:

- the display name and the **state** (for example **Ready**);
- the **Project**, the **Owner**, and the runtime **Target**;
- the time left before the environment expires (for example "7 h 59 min left") and the **Revision** that runs;
- a **Reserved** badge when someone reserved it.

**The actions** at the top right:

| Button | What it does |
|---|---|
| **Extend** | Adds time to live: **+2 hours**, **+8 hours**, **+24 hours** (up to the workspace maximum), **Custom…**, or **No expiration** if your role may |
| **Start** or **Stop** | Starts a stopped environment, or stops a running one (data is kept). A draft shows **Create environment** instead. |
| **Restart** | Restarts the whole environment |
| **Apply revision N** | Appears when a newer revision is saved but not applied yet |
| **Create bug report** | Opens the bug report form with the environment's context. See [Create a bug report](#create-a-bug-report). |
| **More** | **Share**, **Create my copy…** (or **Recreate as my copy…**), **Duplicate (definition only)**, **Clone with data**, **Create snapshot…**, **Export YAML**, **Export YAML with pinned versions**, **Export JSON**, **Export package (.tcpkg)…**, **Save as project blueprint**, **Save as environment template…**, and **Delete environment** |

**Banners** under the header tell you about the current situation:

- **Simulated — no containers are running**: the environment runs on the simulator.
- **An operation is running**: shows the progress. The definition is read-only until the operation finishes. Click
  **Show progress** to follow it.
- **... failed at: ...**: the last operation failed. See [When something fails](#when-something-fails).
- **Revision N is saved but not applied**: click **Apply revision N** to update only the changed components.
- **Another user reserved this environment**: changes are blocked for others until the reservation ends (Admins can
  override).
- **One or more components are no longer healthy**: the environment is **Degraded**. Look at the **Components** and
  **Health** tabs.

**The tabs** hold everything else. The next sections describe each tab.

## Overview tab

The Overview tab is your home while you test. It shows:

- **Endpoints**: the published addresses you open in your browser, and the internal addresses that work inside the
  environment network. **Connection details** opens the Endpoints tab.
- **Components**: each component with its image or version, its state, and its health. **Details** opens the
  Components tab.
- **Recent events**: the latest events. **Timeline** opens the Events tab.
- **Architecture**: a small graph of the components. **Open** shows it in full.
- **About**: the mode, the name, the time to live, what happens when it expires, when it was created, its origin (for
  copies), and its labels.
- validation problems of the current revision, if there are any, with **Open the definition to fix them**.

## Components tab

The Components tab lists every component with its **State**, **Health**, **Image and version** (with the exact
digest and the result of its latest [image scan](#image-scans-tab)), **Ports**, **Target**, **CPU**, **Memory**, and
**Restarts**.

![The Components tab.](images/light-env-02-components.png)

Click a component name, or **… → Details and diagnostics**, to see its details: state, health, kind, image, digest,
version, ports, exit code, restarts, CPU, memory, start time, target, and platform, plus its **Health history** and
**Recent logs**. **Open in the log viewer** opens the Logs tab for this component.

To restart one component, click **… → Restart**, then **Restart component**. Requests to the component fail until it
is ready again; the components that depend on it keep running.

**CLI:** `testcloudlet env restart customer-portal-qa --component api`

Components move through these states: **Pending**, **Waiting** (for a dependency), **Pulling** or **Building**,
**Scanning** (when the workspace scans images), **Starting**, **Running**, **Ready**. A ready component that fails its
health check three times in a row becomes **Unhealthy**. Other states are **Stopped**, **Exited**, **Failed**, and
**Removed**.

## Image scans tab

When your workspace scans images (see [Image scanning](#image-scanning)), TestCloudlet checks every image an
environment pulls or builds for known vulnerabilities before its components start. Trivy or Grype runs on the host of
the runtime target. On the Components tab, each image shows the latest result, for example **4 critical, 4 high**,
**No known vulnerabilities**, **Scan failed**, or **Not scanned**; click it to open the **Image scans** tab.

![The Image scans tab, with the critical findings of one image.](images/light-env-24-image-scan-critical.png)

- The table has one row per component: the image, the result, the scanner and its version, and when it was scanned.
  **Result of an earlier scan** means that a recent scan of the same image was reused. **Start blocked** marks the scan
  that stopped a start.
- Click a row to see its findings: the vulnerability ID (a link to the advisory) and its title, the **Severity**, the
  **Package**, the **Installed** version, and the version it is **Fixed in** (**No fix yet** when there is none).
  Filter by severity, or search by ID, package, or title.
- **Exception** marks a finding that the workspace accepts; point at it to see the reason and the last day.
  **Blocks starts** marks a finding that stops starts when the workspace blocks vulnerable images.
- **Scan again**, or **Scan api again** for one component, scans the images now. It needs the right to operate the
  environment and works while the environment is ready, degraded, or stopped. It always scans afresh, and it only
  reports: it never stops anything.

**When a start is blocked**, the start fails with **Vulnerable image blocked** (`TC-IMG-001`). The banner names the
component, the number of findings, and the first vulnerability IDs:

![A start stopped by a vulnerable image.](images/light-page-environment-blocked.png)

Update the base image or the affected packages and click **Edit and retry**, or ask an Owner or Admin to add exceptions
for the findings, then click **Retry**. When the scan itself fails (`TC-IMG-002`, **Image scan failed**), fix the
cause, for example a target that cannot download the vulnerability database, and click **Retry**. Images that cannot
be scanned at all, such as Windows images, are reported as a warning and never stop a start.

**CLI:**

```bash
testcloudlet env scan customer-portal-qa --wait          # scan every image now
testcloudlet env scans customer-portal-qa                # the latest result of each component
testcloudlet env scans customer-portal-qa -c api --severity high    # api: high and critical
```

## Architecture tab

The Architecture tab shows the components and their connections as a graph, laid out from left to right: the browser,
frontends, backends, workers, services, and external dependencies. Each node shows the component's kind, its target
(by color), and its live state. Use the **+**, **−**, and fit buttons to zoom.

![The Architecture tab and the startup plan.](images/light-env-03-architecture.png)

Click a connection (an arrow) to see its **Preset**, **Prefix**, **Startup** (waits until ready, or does not wait),
**Local port**, **Traffic capture**, and the **Injected variables**.

### Inject faults

Fault injection lets you test what happens when a dependency is slow or down, without changing the application. Faults
run through a proxy between the two components.

1. On the **Architecture** tab, click the connection, for example `api → postgres`.
2. Under **Fault injection**, choose a preset: **Slow (500 ms latency)**, **Flaky (200 ms ± 150 ms)**, **Narrow
   (1 Mbit/s)**, **Times out**, or **Down (full outage)**. Or set **Latency**, **Jitter**, **Bandwidth**,
   **Timeout**, and **Full outage** yourself.
3. Click **Save and apply**. TestCloudlet saves a new revision and applies it. Only the fault proxy of this connection
   changes; data is kept.
4. To end the faults, click **Remove faults**.

You need the right to edit the environment. In a definition file, faults are the `faults` field of a connection:

```yaml
connections:
  - from: api
    to: postgres
    faults: {latency: 500ms, jitter: 100ms}
```

### Startup plan

Below the graph, the **Startup plan** shows the waves: components in wave 1 start first, and each wave waits until the
previous one is ready. If two components depend on each other, the graph shows **Dependency cycle** and the components
involved.

## Endpoints tab

The Endpoints tab lists every address of the environment:

| Column | Meaning |
|---|---|
| **Component** | The component and its port name |
| **Address** | The URL. Published HTTP addresses are links; the copy button copies any address. |
| **Protocol** | `http`, `https`, `tcp`, `udp`, or `grpc` |
| **Reach** | **Published**: reachable from outside the environment, for example from your browser. **Internal**: reachable only inside the environment network, by component name (for example `tcp://postgres:5432`). |

**CLI:** `testcloudlet env endpoints customer-portal-qa` (add `--public` for published addresses only, or
`--format dotenv` for `NAME_PORT_URL=...` lines).

### Reveal connection credentials

**Connection details** lists the services of the environment. To connect a database tool to a service:

1. Click **Reveal** on the service.
2. Read the message, select **I understand that revealing credentials is recorded in the audit log**, and click
   **Reveal credentials**.
3. The panel shows the `host`, `port`, `database`, `username`, `password`, `url`, and other outputs of the service.
   Click the eye icon to show a value and the copy icon to copy it. When the service is published, the row **From
   your machine** shows the address to use from your computer.
4. Click **Hide credentials** when you are done.

![Revealed connection details of a PostgreSQL service.](images/light-env-18-credentials.png)

Notes:

- Only passwords that TestCloudlet generated for this environment are revealed. Values that come from stored secrets
  stay hidden.
- If the service is not published, it is reachable only inside the environment network. To connect from your
  computer, turn on **Publish the main port to the runtime host** for the service (`expose: true`), or use
  `testcloudlet env connect` (see [Connect with testcloudlet env connect](#connect-with-testcloudlet-env-connect)).
- Revealing needs the permission `env.credentials.reveal`: you have it for your own environments, and QA Engineers
  for the team's environments.

**CLI:** `testcloudlet env credentials customer-portal-qa postgres`

### HTTPS gateway

When an environment uses the HTTPS gateway (`network.gateway` in the definition), every web component gets its own
host name on one published port, in the form `https://<component>.<environment>.localhost:<port>`, for example
`https://frontend.customer-portal-qa.localhost` followed by the gateway's port. The certificates come from your
workspace's certificate authority. To avoid browser warnings, download it once with **Download the certificate authority** on the
Endpoints tab (or **Settings → Workspace → Download ca.crt**) and install it as trusted on your computer.

## Logs tab

The Logs tab shows the combined logs of all components, merged by time.

![The Logs tab.](images/light-env-05-logs.png)

- **Components**: show all components, or choose some.
- **Search**: show lines that contain a text. Click the `.*` button to search with a regular expression. Patterns that
  could run for a very long time are refused.
- **Time range**: the last 15 minutes, hour, 6 hours, 24 hours, or **All available**.
- **Severity**: click **fatal**, **error**, **warn**, **info**, or **debug** to filter. Each shows how many lines it
  has.
- **Live follow** keeps new lines coming; **Wrap lines** wraps long lines. **Jump to latest** scrolls to the end.
- **Download** saves the lines as **Text (.log)** or **NDJSON** (one JSON object per line).

All logs pass through the redactor: secret values, generated passwords, tokens, and private keys are replaced with
`••••••`. When a component stops or fails, or the environment is deleted, the last 10,000 lines of each component are
archived, so you can still read them later.

When AI assistance is on, **Summarize logs** writes a short summary and points to the first error.

**CLI:** `testcloudlet env logs customer-portal-qa -c api --tail 200 --grep ERROR --follow`

## Events tab

The Events tab is the timeline of the environment, newest first. It updates live. Under **Show**, choose which events
you see: **Operations**, **Steps**, **Health and components**, and **User actions**. Under **Component**, choose one
component or all.

![The Events tab.](images/light-env-06-events.png)

**CLI:** `testcloudlet env events customer-portal-qa --limit 50`

## Health tab

The Health tab shows each component's health over time. Choose **1 hour**, **6 hours**, or **24 hours**. Each band is
colored by health: **Healthy**, **Unhealthy**, **Starting**, or **Unknown**; hover over a band to see its state, time,
and detail. The **Current health** table lists each component's state, health, last change, and detail.

The health monitor checks running components every 15 seconds. A component that fails its check three times in a row
becomes **Unhealthy**, and the environment becomes **Degraded**. When all components are healthy again, the
environment returns to **Ready**.

![The Health tab.](images/light-env-07-health.png)

## Variables tab

The Variables tab lists the environment variables of every application: the **Variable**, its **Value**, the
**Expression** it comes from (for example `${service.postgres.host}`), and its **Source** (a connection, your own
value, the workspace defaults, or a secret). Use **Filter variables** to find one.

Secret values are never shown here. To connect a tool to a database, reveal its credentials on the Endpoints tab.

![The Variables tab.](images/light-env-08-variables.png)

## Data tab

The Data tab has the **Database console** and the **Snapshots** of the environment. See [Data](#data).

## Jobs tab

The Jobs tab lists the jobs, functions, and schedules of the environment. Jobs and functions run while the environment
is ready, by people who may operate it.

**Run a job:**

1. Fill in the job's parameters, if it has any.
2. Click **Run job**.
3. Each run appears in the list with its **Status**, **Parameters**, **Exit code**, **Started**, **Duration**, and
   **Output**. Files the job writes to `/outputs` are kept with the run.

**Invoke a function:**

1. Choose **Sample event** (for example an API Gateway, S3, SQS, or SNS event) or **Custom event**, and enter the event
   as JSON.
2. Click **Invoke**.

**Schedules** shows each schedule with its **Cron** expression, what it **Runs**, and whether it is **Enabled**.
Schedules are defined on the wizard's Initialization step or in the definition.

**CLI:**

```bash
testcloudlet job run customer-portal-qa nightly-report --param date=2026-11-26
testcloudlet job list customer-portal-qa nightly-report
testcloudlet function invoke customer-portal-qa resize-image --sample s3
```

## Tests tab

The Tests tab runs the test suites declared in the definition (the `tests` section) and shows their results. A suite
uses one of three runners:

| Runner | What it does |
|---|---|
| `container` | Runs a test image inside the environment network. It gets `TESTCLOUDLET_URL_<COMPONENT>` (internal URLs) and `TESTCLOUDLET_PUBLIC_URL_<COMPONENT>` variables. |
| `command` | Runs a command on the computer where the CLI runs, for example in CI. |
| `ci-trigger` | Sends an HTTP request that starts an external pipeline. |

Click **Run** on a suite. A suite marked **Resets data before each run** restores the data baselines first. The **Test
runs** list shows each run with its passed, failed, error, and skipped counts, read from JUnit XML results. For a
failed test, click **Create bug report**: the form is filled in with the test name and the failure.

```yaml
tests:
  smoke:
    runner: container
    image: registry.example.com/qa/smoke-tests:1.4
    command: ["pytest", "-q", "--junitxml=/results/junit.xml"]
    results: {format: junit, path: /results/*.xml}
    reset_data: true
```

**CLI:** `testcloudlet test run customer-portal-qa --suite smoke --junit results.xml`. See also
[CI pipelines](#ci-pipelines).

## Definition tab

The Definition tab shows the definition of the environment as YAML, the validation result, and the revision history.

![The Definition tab with the revision history.](images/light-env-12-definition.png)

**Change the definition:**

1. Edit the YAML. Structure is checked while you type; every other rule is checked by the server under
   **Validation**. Or click **Edit with forms** to change the environment with the wizard's forms: there, **Save
   revision** on the last step saves a new revision and applies it right away when the environment is running.
2. Under **Change message**, write what changed and why.
3. Click **Save revision** to save a new revision without changing the running environment, or **Save and apply** to
   save it and apply it right away. Applying recreates only the changed components; data volumes are kept.

The definition is read-only while an operation runs, and when you may read but not change the environment.
If someone else saved a newer revision while you edited, TestCloudlet warns you; click **Load the latest revision
(discard my changes)** and make your change again.

**Revision history** lists every revision with its **Message**, **Author**, and time. **Latest** marks the newest,
**Applied** the one that runs, and **Lock** the revisions that recorded exact versions (image digests, Git commits,
and template versions) at creation. To compare two revisions, choose one under **Old** and one under **New**, and click
**Compare**.

**CLI:** `testcloudlet env apply customer-portal-qa -f customer-portal.yaml` saves a new revision from a file and
applies it.

## Bugs tab

The Bugs tab lists the bug reports created from this environment. Each report keeps the exact definition revision,
versions, logs, and events of the moment it was created. Click **Create bug report** to add one. See
[Bug reports and collaboration](#bug-reports-and-collaboration).

## Sharing tab

The Sharing tab shows **Who has access** and lets you share the environment. See
[Share an environment or a bug report](#share-an-environment-or-a-bug-report).

## Settings tab

![The Settings tab of an environment.](images/light-env-15-settings.png)

**General:** change the **Display name** and click **Save**. The environment name is fixed.

**Time to live:** shows the time **Remaining**, when it **Expires**, the **Configured time to live**, and what happens
**When it expires**. Click **Extend** to add time. Warnings arrive 60 and 10 minutes before expiry. To change what
happens on expiry, edit `on_expire` in the definition.

**Reservation:** a reservation stops others from changing the environment while you test (Admins can override). Enter
the **Hours** and an optional **Note** (for example "Regression run for release 2.5"), and click **Reserve**. The
header then shows **Reserved until ...**. Click **Release** when you are done.

**Danger zone:** **Delete environment** removes every runtime resource of the environment on all its targets,
including data volumes. To confirm, you type the environment's name. Bug reports, history, and snapshots are kept.

![Deleting an environment asks you to type its name.](images/light-env-19-delete-confirm.png)

**CLI:**

```bash
testcloudlet env extend customer-portal-qa --by 4h
testcloudlet env reserve customer-portal-qa --hours 4 --note "Regression run for release 2.5"
testcloudlet env release customer-portal-qa
testcloudlet env destroy customer-portal-qa --yes
```

## Lifecycle operations

Every change to an environment is an operation. Only one changing operation runs per environment at a time; a second
request is refused with `TC-OPS-001` until the first one finishes. Deleting cancels the running operation first.

| Operation | What it does | Where in the web interface | CLI |
|---|---|---|---|
| Create | Builds the environment from its latest revision | Wizard, or **Create environment** on a draft | `env create -f FILE` |
| Start | Starts a stopped environment; runs initialization steps marked "every start" | **Start** | `env start ENV` |
| Stop | Stops all components; volumes and data are kept | **Stop** | `env stop ENV` |
| Restart | Restarts the environment, or one component | **Restart**; **Components → … → Restart** | `env restart ENV [--component NAME]` |
| Apply | Applies a new revision; only changed components are recreated, data volumes are kept | **Apply revision N**; **Definition → Save and apply** | `env apply ENV -f FILE` |
| Duplicate | Copies the definition into a new draft. No data is copied; new passwords are generated. | **More → Duplicate (definition only)** | `env duplicate ENV NAME` |
| Clone | Creates a new environment from the same revision and exact versions, with data: every service that supports snapshots is copied | **More → Clone with data** | `env clone ENV NAME` |
| Snapshot | Saves the data of selected services | **More → Create snapshot…**; **Data → Snapshot all services** | `env snapshot ENV` |
| Restore | Restores a snapshot into a service | **Data → … → Restore into ...** | `env restore ENV --service S --snapshot ID` |
| Reset data | Restores every data baseline | **Data → Reset data** | `env reset-data ENV` |
| Scan images | Scans every image again and shows the findings. It never stops anything, and it may run next to other operations. | **Image scans → Scan again** | `env scan ENV` |
| Extend | Moves the expiry time, up to the workspace maximum | **Extend** | `env extend ENV --by 2h` |
| Reserve and release | Blocks changes by others for a time | **Settings → Reservation** | `env reserve ENV`, `env release ENV` |
| Recreate as my copy | Creates a new environment owned by you, linked to this one | **More → Create my copy…** | REST API: `POST /api/v1/environments/{id}/recreate`; for bugs: `bug reproduce BUG` |
| Export | Writes the definition or a signed package | **More → Export ...** | `env export ENV`, `bug export BUG` |
| Delete | Removes all runtime resources; the record stays | **More → Delete environment**; **Settings → Delete environment** | `env destroy ENV --yes` |
| Retry | Resumes a failed operation from the failed step | **Retry** on the failure banner or the operation page | REST API: `POST /api/v1/operations/{id}/retry` |
| Cancel | Stops a running operation at the next safe point. Cancelling a creation removes what was created and returns the environment to Draft. | **Cancel** on the progress | `operation cancel OP_ID` |

Starting a ready environment, stopping a stopped one, and deleting a deleted one do nothing and succeed.

### Environment states

| State | Meaning |
|---|---|
| **Draft** | A definition exists; nothing runs yet. |
| **Validating** | The definition is being checked. |
| **Creating** | Runtime resources are being created: network, volumes, images, builds. |
| **Starting** | Components start, initialization steps run, and readiness is checked. |
| **Ready** | All components are ready. |
| **Degraded** | The environment was ready, but one or more components are no longer healthy. |
| **Updating** | A new revision is being applied. |
| **Stopping**, **Stopped** | Components are being stopped, or are stopped; data is kept. |
| **Failed** | An operation failed; resources are kept for inspection. |
| **Expired** | The time to live passed; extend it or delete the environment. |
| **Deleting**, **Deleted** | Runtime resources are being removed, or are removed; the record is kept so bug reports and history keep working. |

![How an environment moves between states.](images/lifecycle.svg)

### Time to live and expiry

Every environment has a time to live, so nothing runs forever. The workspace policy sets the default and the maximum
(for example 8 hours and 7 days).

- 60 and 10 minutes before expiry you get a notification, and a banner appears with **Extend**.
- With **Stop the components and keep the data** (the default, `on_expire: stop`), the environment becomes **Expired**.
  Extending it returns it to **Stopped**, and you can start it again. Expired environments are deleted automatically
  after the number of days the workspace policy keeps them (7 by default).
- With **Delete the environment** (`on_expire: destroy`), the environment is deleted when it expires.

Snapshots and uploaded files have their own retention. See [Snapshots](#snapshots).

## Operations

Every lifecycle action is a persisted operation with steps, durations, and output. Operations continue when you close
the browser, and they resume when the server restarts.

Open **Operations** in the sidebar to see them all. Filter by **Status** and **Environment**. The list shows each
operation with its **Status** (**Queued**, **Running**, **Cancelling**, **Succeeded**, **Failed**, or **Cancelled**),
**Progress**, **Requested**, **Duration**, and **Via** (web, CLI, API, or MCP).

Click an operation to open its page:

- the phases and steps, each with its status, duration, and **Output**;
- **Details**: the operation ID, the environment, when it was requested and started, the duration, the number of
  attempts, and how it was requested;
- **Events of this operation**;
- **Cancel** while it runs, and **Retry from the failed step** when it failed.

![An operation page.](images/light-page-operation.png)

A step that failed because of a temporary problem is retried automatically; it then shows **Retried after a temporary
problem**.

**CLI:** lifecycle commands wait for their operation and show its steps. Add `--no-wait` to return at once, and follow
the operation later:

```bash
testcloudlet operation show op_01JD8Z6Q4TB3W5ZK0M7Y2C9F1A
testcloudlet operation wait op_01JD8Z6Q4TB3W5ZK0M7Y2C9F1A --timeout 1800
testcloudlet operation cancel op_01JD8Z6Q4TB3W5ZK0M7Y2C9F1A
```

## When something fails

When an operation fails, a red banner on the environment page shows:

- the operation and the step that failed, for example "Create environment failed at: Start web";
- the **Component** that failed;
- a plain-language explanation and a suggested fix, for example "**Out of memory.** "web" was killed because it used
  more memory than its limit (exit code 137). *Raise the memory limit of the component.*"

![A failed environment with its explanation and actions.](images/light-page-environment-failed.png)

Choose what to do next:

| Button | What happens |
|---|---|
| **Retry** | Resumes the operation from the failed step. Use it after a temporary problem. |
| **Edit and retry** | Opens the Definition tab, so you can fix the definition, then save and apply it. |
| **Keep for inspection** | Keeps everything as it is and opens the Logs tab. The resources stay until you delete the environment or its time to live ends. |
| **Delete** | Deletes the environment. |
| **Show the steps and logs** | Opens the operation page with every step and its output. |
| **Explain the failure** | With AI assistance on: an AI explanation of the likely causes, with suggested fixes. |

TestCloudlet recognizes these common causes:

| Explanation | Typical cause | Suggested fix |
|---|---|---|
| **Out of memory** (exit code 137) | The component used more memory than its limit | Raise the memory limit of the component |
| **The component stopped with an error** | The application crashed shortly after it started | Read the last log lines; check the command and the variables |
| **The component is not listening on the expected port** | The application listens on another port, or only on `127.0.0.1` | Check the port setting; the application must listen on `0.0.0.0` |
| **The readiness path does not exist** | The readiness check gets HTTP 404 | Change the readiness path, for example to `/health` or `/` |
| **The readiness check returns a server error** | The application answers with a 5xx status | Read the logs; a setting or a dependency may be missing |
| **The application uses different database credentials** | The database rejects the user or password | Connect the application to the database with a connection, or check your own variables |
| **A host name could not be found** | The application calls a host that does not exist in the environment | Components are reachable by their component names |
| **A dependency refused the connection** | A dependency was not ready yet | Add a connection, so the application waits for it, or check the port |
| **A port is already in use** | Another process uses the port | Use an automatic public port |
| **The application could not find a file or module** | The start command points to something that is not in the image | Check the start command, the build output folder, or the installed dependencies |
| **The database schema is missing** | The application queries a table that does not exist yet | Run migrations as an initialization step before the application starts, or load a backup |
| **Image not found** / **Registry sign-in failed** | Wrong image name or tag, or missing registry credentials | Check the image, or add registry credentials |
| **Vulnerable image blocked** (`TC-IMG-001`) | The image has known vulnerabilities at or above the severity the workspace blocks, without an exception | Update the base image or the packages, or ask an Owner or Admin for exceptions. See [Image scans tab](#image-scans-tab). |
| **The build failed** | A build command failed | Open the build log; check the commands, dependencies, and build secrets |
| **Not enough resources** | The target has no room for the environment | Stop other environments, lower the limits, or use another target |
| **Runtime not available** | Docker is not running, or the agent or cluster cannot be reached | Start Docker or check the agent and cluster, then retry |
| **Not allowed by the runtime** | TestCloudlet may not use the Docker engine | Give TestCloudlet access, for example add its user to the `docker` group |

More problems and their solutions are in [Troubleshooting and FAQ](#troubleshooting-and-faq).

# Data

Most tests need data: a schema, test customers, orders, messages in a queue. This chapter shows how data gets into an
environment, how to start again from a known state, how to keep and share copies of data safely, and how to look at
data while you test.

## Where data comes from

Every database or other data service has an **Initial data** choice on the wizard's **Infrastructure** step:

| Choice | What happens | In a definition |
|---|---|---|
| **Start empty** | The template creates the server, the database, and the user. This is the default. | no `data` section |
| **Run scripts or load files** | Adds an initialization step that runs SQL or loads seed files (SQL, CSV, JSON, NDJSON). | an `initialization` step with `action: sql` or `action: seed` |
| **Upload a backup** | Loads a backup file, for example from `pg_dump`, `mysqldump`, SQL Server `.bak`, `mongodump`, or Redis `dump.rdb`. | `data.source: dump` |
| **Copy from an existing database** | Copies a live database: everything, the schema only, or a subset, optionally sanitized. | `data.source: import` |
| **Restore a snapshot** | Restores a snapshot taken from another environment. | `data.source: snapshot` |
| **Use an existing database instead** | Does not create a database. The applications connect to a database that already exists. | an external dependency with a `type` |

Data loads in this order: the service starts and becomes ready; the template creates extra databases, extensions, and
users; the initial data is loaded; the service's SQL and seed steps run; then the applications that depend on the
service start. Migrations marked to finish before an application run after the initial data, which is what upgrade
tests need.

### Run scripts or load seed files

On the **Initialization** step, add **Execute an SQL script** (write the SQL or upload a file) or **Load seed data**.
The seed formats depend on the service:

| Service | Seed formats |
|---|---|
| PostgreSQL, MariaDB | SQL and CSV (one table per file; **Table** names the target table) |
| MySQL, Microsoft SQL Server, Oracle Database Free | SQL |
| ClickHouse | SQL, CSV, and NDJSON |
| MongoDB | JSON and NDJSON (**Collection** names the target collection) |
| OpenSearch | Bulk NDJSON |
| Apache Cassandra | CQL |
| Neo4j | Cypher |
| Azurite | An archive whose top-level folders become containers |

Excel files are converted for services that accept CSV: each sheet becomes a CSV for the table with the same name. If
a service does not support an action or a format, validation reports `TC-INI-002`.

```yaml
initialization:
  - name: seed-customers
    action: seed
    target: postgres
    seed: {file: ./seed/customers.csv, format: csv, table: customers}
```

### Upload a backup

1. On the **Infrastructure** step, choose **Upload a backup** for the service.
2. Drop the file on **Backup file**, or click to choose it. Large files upload in resumable chunks and are checked with
   SHA-256. Or enter a URL under **Or download from a URL**, with its **SHA-256**.
3. Keep **Format** on **Detect automatically**, or choose the format.
4. Set the restore options: **Clean existing objects**, **Ignore ownership**, and **On errors** (**Stop at the first
   error**, or **Continue and report every error**).

Compressed files (`.gz`, `.zip`, `.xz`, `.zst`, `.bz2`) are unpacked automatically. TestCloudlet accepts these
backups:

| Service | Backups |
|---|---|
| PostgreSQL | Plain SQL (`.sql`), custom format (`pg_dump -Fc`), tar format, and directory format (as `.tar` or `.zip`) |
| MySQL, MariaDB | SQL dumps from `mysqldump` or `mariadb-dump` |
| Microsoft SQL Server | Native backups (`.bak`), SQL scripts, and `.bacpac` files |
| Oracle Database Free | Data Pump exports (`.dmp`) and SQL scripts |
| MongoDB | `mongodump` archives made with `--archive --gzip`, dump folders (as `.tar` or `.zip`), and JSON or NDJSON |
| Redis, Valkey | `dump.rdb` |
| Elasticsearch, OpenSearch | Snapshot archives and bulk NDJSON files |
| MinIO, Azurite | `.zip` or `.tar` archives whose top-level folders become buckets |

When a backup records the server version, and it is newer than the service version you chose, validation reports
`TC-DAT-002` and offers to select the matching version. The restore output appears in the operation log, and known
errors (missing roles, missing extensions, wrong format, encoding problems) are explained.

**CLI:** give the backup when you create the environment. The CLI uploads it for you.

```bash
testcloudlet env create -f testcloudlet.yaml --data postgres=./backups/qa-2026-11.dump
```

> **Note:** Data from an uploaded backup counts as **unsanitized**: it may contain real personal data. Sharing it
> follows the rules in [Approve unsanitized data](#approve-unsanitized-data).

### Copy from an existing database

TestCloudlet can copy data from a live database, for example a shared staging database, into the new service. It
never writes to the source.

1. Store the connection URL of the source as a secret first, for example `STAGING_DB_URL` with the value
   `postgresql://reader:...@staging-db:5432/app`.
2. On the **Infrastructure** step, choose **Copy from an existing database**.
3. Under **Source connection URL**, choose the secret.
4. Under **What to copy**, choose **Everything**, **Schema only**, or **A subset of rows**. For a subset, list the
   **Tables**, add **Row filters** (a condition per table), set **Rows per table**, and keep **Include rows referenced
   by foreign keys** on.
5. Under **Sanitize with**, choose a sanitization profile. It is applied in a temporary database before the data
   reaches the environment, and the data is then marked **Sanitized**.

```yaml
services:
  postgres:
    type: postgresql
    data:
      source: import
      import:
        from: ${secret.STAGING_DB_URL}
        mode: subset                 # full, schema-only, or subset
        tables: [customers, orders, order_items]
        where:
          orders: "created_at > now() - interval '30 days'"
        limit: 10000                 # rows per table
        follow_references: true
        sanitize: customer-data      # a sanitization profile
```

Things to know:

- Copies are supported for PostgreSQL, MySQL, MariaDB, MongoDB, Redis, and Valkey. Subsets with foreign keys work for
  PostgreSQL, MySQL, and MariaDB.
- The copy runs on the runtime target, so the source must be reachable from there (VPN, firewall).
- You need the permission `data.import` (Owners, Admins, and QA Engineers have it).
- Admins can limit where copies may come from, in **Settings → Policies and quotas → Data**: **Allowed import hosts**
  and **Blocked import hosts** (for example production host names). A blocked source fails with `TC-DAT-004`.
- The audit log records the source host and database name, never the credentials.

### Use an existing database

Sometimes the right database already exists, for example a shared QA database or a cloud database. Choose **Use an
existing database instead** on the service. TestCloudlet turns the service into an external dependency of the same
type, so your applications get the same variables as from a database it creates. Enter its **Host**, **Port**,
**Database**, **User name**, and **Password** (a secret).

```yaml
externals:
  shared-db:
    mode: real
    type: postgresql
    connection:
      host: qa-db.example.com
      port: 5432
      database: payments
      username: qa_reader
      password: ${secret.SHARED_DB_PASSWORD}
```

TestCloudlet never changes an existing database. Initialization steps and data loading that target it are refused
(`TC-DAT-005`) unless you turn on **Allow initialization steps and data loading to write to it** (`allow_writes:
true`).

### Restore a snapshot

Choose **Restore a snapshot** and pick a snapshot of the same kind of service, for example a PostgreSQL snapshot from
another environment. You need the right to that snapshot's data: the right to take snapshots of its environment, or a
level-3 share of sanitized, synthetic, or approved data. Otherwise the restore fails with `TC-DATA-ACCESS`.

## Baselines and reset

A baseline is a snapshot that TestCloudlet takes right after initialization. **Reset data** restores every baseline
of the environment and restarts the components connected to those services. It is the fastest way to start a test
again from a known state, for example after a test that deletes data.

Services keep a baseline when they have initial data or seed steps. You can turn it on or off with **Keep a baseline
for "Reset data"** on the service (`baseline: true` or `false`).

To reset:

1. Open the environment's **Data** tab.
2. Click **Reset data**, then **Reset data** again to confirm.

The environment must be running, and you need the permission `env.restore`. Changes made during testing are lost.

**CLI:** `testcloudlet env reset-data customer-portal-qa`

> **Tip:** A test suite with `reset_data: true` resets the data before each run.

## Snapshots

A snapshot is a copy of a service's data, made with the service's own backup tool, for example `pg_dump` for
PostgreSQL. Snapshots are stored in TestCloudlet's artifact storage, outside the environment, so they survive when the
environment is deleted.

![The Data tab: the database console and the snapshots.](images/light-env-16-database-console.png)

**Take a snapshot:**

1. Open the environment's **Data** tab and click **Snapshot all services**. Or click **More → Create snapshot…** in the
   header, select the services, and enter an optional **Name**, for example `before-checkout-test`.
2. Click **Create snapshot**.

**CLI:** `testcloudlet env snapshot customer-portal-qa --service postgres --name before-checkout-test`

The **Snapshots** list shows each snapshot with its **Service**, **Kind**, **Size**, **Data** label, **Created**, and
**Expires**. Badges mark special snapshots:

| Badge | Meaning |
|---|---|
| **Baseline** | Taken after initialization; used by **Reset data** |
| **Safety copy** | The environment's own data, saved before a sanitization loaded another snapshot. It is deleted automatically after one day. |
| **Pinned** | Used by a bug report or a package; kept until it is no longer used |

The **Data** label says how safe the data is to share:

| Label | Meaning |
|---|---|
| **Synthetic** | The service started empty, so its data was made in the environment (for example by seed steps) |
| **Sanitized** | The data was masked with a sanitization profile. The snapshot shows the profile name and a hash of its rules. |
| **Unsanitized** | The data came from an uploaded backup, a copy without sanitization, or another snapshot. It may contain real data. |
| **Unsanitized, approved** | An Admin approved sharing it, with a reason |

How each service is backed up:

| Service | Snapshot | Consistency |
|---|---|---|
| PostgreSQL, MySQL, MariaDB, Oracle Database Free | Logical backup, or schema only | Application-consistent |
| MongoDB | Logical backup (`mongodump`) | Application-consistent |
| Microsoft SQL Server, Elasticsearch, OpenSearch, ClickHouse | Physical backup | Application-consistent |
| Redis, Valkey, Azurite, Mosquitto | Copy of the data files | Crash-consistent (like after a power loss) |
| MinIO | Archive of the buckets | Crash-consistent |
| RabbitMQ, Kafka | Configuration only: queues, exchanges, topics (no messages) | Not applicable |

The catalog page of each service lists its snapshot strategies.

**Restore a snapshot into a service:**

1. On the **Data** tab, click **…** on the snapshot, then **Restore into ...**.
2. Confirm with **Restore over existing data**. The current data of the service is replaced, and the service restarts.
   Components that depend on it can be restarted afterwards.

**CLI:** `testcloudlet env restore customer-portal-qa --service postgres --snapshot snp_01M8CDF5...`

**Delete a snapshot:** click **… → Delete**, then **Delete snapshot**. This cannot be undone.

**Retention:** snapshots expire after the workspace's snapshot retention (30 days by default, in **Settings →
Policies and quotas**), unless they are pinned. Expired snapshots are removed automatically.

**All snapshots of the workspace** are listed in **Settings → Data and sanitization → Snapshots in this workspace**,
with their environment, size, and data label.

## Sanitization profiles

A sanitization profile is a list of rules that replace sensitive values, per table and column. TestCloudlet applies a
profile when it copies a live database, and when you sanitize a stored snapshot. Profiles work for PostgreSQL, MySQL,
MariaDB, Microsoft SQL Server, and MongoDB (for MongoDB, the table is a collection and the column a field).

![A new sanitization profile with three rules.](images/light-settings-data-profile.png)

**Create a profile** (Owners and Admins):

1. Open **Settings → Data and sanitization** and click **New profile**.
2. Enter a **Name**, for example `customer-data`.
3. For each sensitive column, enter the **Table** (`schema.table` is allowed), the **Column**, and the **Action**. Click
   **Add rule** for more rules.
4. Click **Create profile**.

The actions:

| Action | Result |
|---|---|
| **Fake name** | A test name such as `Test User 3f2a9c1b` |
| **Fake email** | A test address such as `user-3f2a9c1b@example.test` |
| **Fake phone** | A test number such as `+15550123456` |
| **Fake address** | `1 Test Street, Testville` |
| **Hash** | The MD5 hash of the value |
| **Mask** | `REDACTED` |
| **Set to NULL** | An empty (NULL) value |
| **Fixed value** | The value you enter |
| **Shift dates** | Moves dates by the number of whole **Days** you enter, for example `-30` |
| **Delete rows** | Deletes all rows of the table. Leave **Column** empty (**Whole table**). |

The fake values are derived from the original value, so the same input always gives the same output. Relations
between tables that use these values stay consistent.

**Let AI suggest rules:** when AI assistance is on, paste one `table.column: type` per line under **Columns for an AI
suggestion (optional)** and click **Suggest masking rules**. Only the names and types are sent, never data. Review the
suggested rules, then click **Use these rules**.

Profiles cannot be changed after they are created. To change the rules, create a new profile with another name.

**REST API:** `GET` and `POST /api/v1/sanitization-profiles`. A rule is written as
`{"table": "customers", "column": "email", "action": "fake-email"}`; the actions are `fake-name`, `fake-email`,
`fake-phone`, `fake-address`, `hash`, `mask`, `null`, `fixed` (with `value`), `shift-date` (with `value`, the days),
and `delete-rows`.

## Sanitize a stored snapshot

You can make a sanitized copy of a snapshot you already have, for example before you share it with a developer.

1. Open an environment that runs the same kind of database, usually the snapshot's own environment, and go to its
   **Data** tab. The environment must be running.
2. Click **…** on the snapshot, then **Sanitize…**.
3. Choose the **Profile**. The dialog shows its rules.
4. Optionally change the **Name of the copy** (default: the snapshot name with "(sanitized)").
5. Click **Sanitize**.

![Sanitizing a stored snapshot.](images/light-env-22-sanitize.png)

What happens:

1. TestCloudlet saves the service's own data as a **Safety copy**.
2. It loads the snapshot into the service of this environment.
3. It applies the profile's rules.
4. It saves the result as a new snapshot, marked **Sanitized**, with the profile name and the hash of its rules
   ("Sanitized copy of ...").
5. It puts the environment's own data back. This also happens when a rule fails.

The original snapshot is never changed. The safety copy is kept for one day, then deleted automatically.

You need the right to the snapshot's data, plus `env.restore` and `env.snapshot` in the environment where the
sanitization runs.

**REST API:**

```http
POST /api/v1/snapshots/{snapshot_id}/sanitize
Content-Type: application/json

{"profile": "customer-data", "name": "before-checkout-test (sanitized)"}
```

Add `environment_id` and `service` to run it in another running environment than the snapshot's own.

## Approve unsanitized data

Unsanitized snapshots may contain real personal or confidential data. They are shared with others only when they are
sanitized, synthetic, or approved by an Admin.

To approve one (Owners and Admins, permission `snapshot.approve_unsanitized`):

1. On the environment's **Data** tab, click **…** on the snapshot, then **Approve sharing (Admin)**.
2. Enter a **Reason** of at least 10 characters, for example "Synthetic data generated by the test suite".
3. Click **Approve**.

The snapshot is then labeled **Unsanitized, approved**, and people with a level-3 share can use it. The approval and
the reason are recorded in the audit log. Packages that contain approved unsanitized data say so on their first page.

**REST API:** `POST /api/v1/snapshots/{snapshot_id}/approve`

## The database console

The database console runs queries inside the environment's own database, from the **Data** tab. You do not need a
database tool or a published port.

1. Open the environment's **Data** tab.
2. Choose the **Service**.
3. Keep **Mode** on **Read-only**, and set the **Row limit**.
4. Type the query and click **Run query** (or press **Ctrl+Enter**).
5. The result appears as a table. Click **Download CSV** to save it, or **Attach to a new bug report** to add it to a
   bug report as evidence.

The console works with PostgreSQL, MySQL, MariaDB, Microsoft SQL Server, ClickHouse, MongoDB, Redis, Valkey,
Elasticsearch, and OpenSearch. Queries return at most 10,000 rows and stop after 30 seconds.

**Read-only mode** is the default and is enforced on the server:

- SQL databases run one statement at a time, inside a read-only transaction. The statement must start with a read
  keyword such as `SELECT`, `WITH`, `SHOW`, or `EXPLAIN` (SQL Server: `SELECT` or `WITH`; its transaction is always
  rolled back).
- MongoDB runs `db.<collection>.find(...)`, `findOne`, `countDocuments`, `estimatedDocumentCount`, `distinct`, and
  `aggregate` queries.
- Redis and Elasticsearch or OpenSearch accept only read commands.

**Write mode** changes data. It needs the permission `env.data.write`, asks for confirmation before each run (**Run and
change data**), and every query is recorded in the audit log.

The environment must be running to query its data. Reading needs `env.data.read`: Owners, Admins, and QA Engineers
have it for every environment, and Developers for their own environments.

# Bug reports and collaboration

A common QA problem: you report a bug, and the developer cannot reproduce it. They do not know which versions you
tested, which data you used, or which logs belong to the failure. TestCloudlet solves this: every bug report keeps the
technical context of its environment, and the developer can recreate the environment with one click.

## Create a bug report

Start a bug report from the place where you found the problem:

- on the environment page, click **Create bug report** in the header (or on the **Bugs** tab);
- on the **Tests** tab, click **Create bug report** next to a failed test: the form is filled in with the test name and
  the failure;
- on the **Data** tab, click **Attach to a new bug report** below a query result;
- on the **Bug reports** page, click **New bug report** and choose the **Environment** (optional).

![The bug report form.](images/light-bug-create-modal.png)

Fill in the form:

1. **Title**: a short, specific title, for example "Checkout returns 500 when the cart has a discount code".
2. **Severity**: **Critical** (data loss, security, or the main flow is blocked), **High** (a main flow is broken),
   **Medium** (broken, with a workaround), or **Low** (cosmetic).
3. **Priority** (optional): **Urgent**, **High**, **Normal**, or **Low**.
4. **Affected component**, **Assignee**, and **Labels** (type a label and press **Enter**).
5. **Description** (Markdown is supported).
6. **Reproduction steps**: one step per line. Press **Enter** in a step to add the next one. Use **Move up**, **Move
   down**, and **Remove step** to change the list.
7. **Expected result** and **Actual result**.

![The rest of the form: evidence, snapshots, attachments, and visibility.](images/light-bug-create-modal-end.png)

Below, choose the evidence:

- **Capture the technical context automatically** is on by default. TestCloudlet shows a preview of every item it
  captures. Clear the items you want to leave out. Under **Logs from**, choose how much log history to capture: the
  last 15 minutes, 30 minutes, hour, 4 hours, or 24 hours.
- **Database snapshots**: add snapshots of the environment. They are shared with developers only when they are
  sanitized or approved by an Admin.
- **Test run**: link a test run, so its failing tests and results are attached.
- **Screenshots, HAR files, and other attachments**: up to 20 files. Text files are redacted, and cookies and
  authorization headers are removed from HAR files.

Finally choose the **Visibility**:

- **Draft: only you and Admins**. Click **Save draft**. You can share it later from the bug page.
- **Shared: everyone in the project**. Click **Create bug report**.

When AI assistance is on, you can write a few words about what you saw in **Your notes (optional)** and click **Draft
the report from my notes**. Review the AI draft, then click **Use this draft** to fill in the fields.

### What TestCloudlet captures

| Evidence | What it contains |
|---|---|
| Environment | The project and environment, the definition revision, and the state at that moment |
| Runtime | The runtime target, the runtime and its version, and the platform |
| Definition | The definition of that revision, with secret references only, never values |
| Versions and digests | The exact image digests and Git commits of every component |
| Component states | State, health, image or version, restarts, and the last message of each component |
| Endpoints | The addresses of the environment |
| Recent events | The latest events of the timeline |
| Health history | The health changes of the last 24 hours |
| Logs | The logs of each component, for the time you chose |
| External dependencies | The mode (real, sandbox, or mock) and URL of each external dependency |

Everything passes through the redactor before it is stored. Passwords, tokens, and private keys are never captured.
The workspace policy limits the evidence; by default, logs of the last 30 minutes, at most 2,000 lines per component,
and the last 200 events.

**CLI:**

```bash
testcloudlet bug create --env customer-portal-qa \
  --title "Checkout returns 500 with a discount code" \
  --step "Add two items to the cart" --step "Apply the code SPRING25 and press Pay" \
  --expected "The order is placed with a 25% discount" --actual "The API answers HTTP 500" \
  --severity high --share
```

Add `--test-run RUN_ID` to attach the failures of a test run, and `--no-capture` to leave out logs, events, and the
definition. Without `--share`, the report is saved as a draft.

## The bug page

Open **Bug reports** in the sidebar to see all reports. Use the tabs **All bug reports**, **Reported by me**, and
**Assigned to me**, and filter by **Search** (title, description, or key), **Status**, **Severity**, and **Project**.
Each report has a key, for example `BUG-1`.

![A bug report.](images/light-page-bug.png)

The bug page has:

- **The header**: the title, the key, the severity, the status, and the priority, with the buttons **Change status**,
  **Share**, **Reproduce**, and **More** (**Edit report**, **Export reproduction package…**, the issue tracker actions,
  and **Delete**).
- **Report**: the description, the reproduction steps, and the expected and actual results.
- **Evidence**: the captured context in tabs: **Summary**, **Logs**, **Components**, **Versions**, **Events and
  health**, and **Definition**. On the **Logs** tab, click **Full log** to download a component's captured log.
- **Comments and activity**: comments, status changes, and edits, in order.
- **Details**: the key, environment, project, revision, component, reporter, assignee, labels, and dates. A linked
  issue shows its tracker status.
- **Attachments**: the attached files. Drop a file under **Add an attachment** to add one.
- **Who has access**: the shares of this report, with **Revoke**.
- **AI assistance** (when it is on): **Find duplicates** lists likely duplicate reports in the project, and
  **Summarize the reproduction** summarizes the bug and the differences between the original and a recreated
  environment.

### Comments and mentions

Under **Add a comment**, write a comment (Markdown is supported) and click **Comment**. Mention a teammate with
`@name`: they get a notification (and an email, when the server can send email). You can attach a file to a comment.
To edit or delete your comment, click **…** on it.

**CLI:** `testcloudlet bug comment BUG-1 "Reproduced with SPRING25. @david please have a look."`

### Bug status

A bug report moves through these statuses:

| Status | Meaning |
|---|---|
| **Draft** | Only the reporter and Admins see it. |
| **Shared** | The project's members can see it. |
| **Accepted** | A developer accepted it. |
| **Reproducing** | A developer is reproducing it. |
| **Reproduced** | The developer saw the bug. |
| **Not reproducible** | The developer could not reproduce it. |
| **Fix in progress** | A fix is being made. |
| **Fixed** | A fix is ready to verify. |
| **Verified** | QA confirmed the fix. |
| **Closed** | Done, with a resolution: **Fixed**, **Duplicate**, **Will not fix**, **Invalid**, or **Not reproducible**. |
| **Reopened** | The problem came back. |

To change the status, click **Change status** and choose one of the statuses you may set. Add a **Comment
(optional)** for the activity history. When you close a bug, choose the **Resolution**; for a duplicate, also choose
the report it duplicates under **Duplicate of**.

Who may change what:

| From | To | Who |
|---|---|---|
| Draft | Shared | The reporter |
| Shared | Accepted | A developer or an Admin |
| Shared, Accepted, Reopened | Reproducing | A developer or an Admin |
| Reproducing | Reproduced, or Not reproducible | A developer or an Admin |
| Not reproducible | Shared (more information added) | The reporter |
| Not reproducible | Reproducing | A developer or an Admin |
| Reproduced, Accepted, Reopened | Fix in progress | A developer or an Admin |
| Fix in progress | Fixed | A developer or an Admin |
| Fixed | Verified, or Reopened (verification failed) | The reporter, a QA Engineer, or an Admin |
| Verified | Closed (resolution Fixed) | The reporter, a QA Engineer, or an Admin |
| Any status except Closed | Closed (with a resolution) | The reporter or an Admin |
| Closed | Reopened | The reporter, a QA Engineer, or an Admin |

"A developer" is a member with the Developer role, the assignee, or a person the bug was shared with.

**CLI:**

```bash
testcloudlet bug status BUG-1 reproducing --comment "Reproducing in my copy."
testcloudlet bug status BUG-1 closed --resolution duplicate --duplicate-of BUG-7
```

## Sharing levels

When you share an environment, or a bug report with its environment, you choose how much the recipient gets:

| Level | Name | The recipient can |
|---|---|---|
| 1 | **Blueprint** | See the configuration and the architecture, and recreate the environment. They bring their own artifacts and secrets. |
| 2 | **Blueprint and artifacts** | Level 1, plus the application images and artifacts, so they can recreate it exactly. |
| 3 | **Blueprint and test data** | Level 2, plus the database snapshots that are sanitized, synthetic, or approved by an Admin. |
| 4 | **Live access** | See the running environment, read-only: status, endpoints, logs, events, and architecture. |

Things to know:

- Sharing never includes secret values, and never unsanitized data that an Admin did not approve. Recipients provide
  their own secrets when they recreate an environment.
- A share never grants more than you have. Levels 1 to 3 need the permission to share the environment; level 4 needs
  the permission to share it live.
- Live access (level 4) never includes running commands, revealing credentials, the database console, or deleting.
  When you share level 4, you can turn on **Let them operate it**: the recipient can then start, stop, and restart the
  environment and its components, but still not change or delete it.
- Sharing a bug report always shares the report itself (read, comment, and change its status), and its environment at
  the level you choose. In the web interface, bug reports are shared at levels 1 to 3; share live access from the
  environment's **Sharing** tab.

## Share an environment or a bug report

1. Open the environment's **Sharing** tab, or click **Share** on the bug page.
2. Choose who gets access:
   - **Member**: a member of the workspace. They get access right away.
   - **Email**: an email address. A member gets access right away. For anyone else, TestCloudlet emails a single-use
     private link; an Admin must invite them to the workspace first.
   - **Team**: **Members of the project** (people with a role in the item's project) or **Everyone in the workspace**
     (every member except you gets their own share).
   - **Private link**: a link you send yourself (see below).
3. Choose the **Sharing level** (for a bug report: **Access to the environment of the bug**).
4. Under **Access ends**, choose **Never (until revoked)** or an expiry from 1 day to 1 year. Email shares and links
   always expire; their default is 7 days.
5. Keep **Notify them** on to send a notification (and an email, when the server can send email).
6. Optionally write a **Note for the recipient**, for example "Reproduces with the sandbox payment provider".
7. Click **Share** (or **Create link**).

![Sharing an environment.](images/light-env-14-sharing.png)

**Who has access** lists every active share and link, with **Revoke**. Revoking ends access immediately.

**CLI:**

```bash
testcloudlet bug share BUG-1 --email david.chen@example.com --level 2 --yes
testcloudlet bug share BUG-1 --link --level 1 --expires-in-hours 72 --yes
```

### Private links

A private link lets people open a shared item from a chat or an email. To create one, choose **Private link** in the
share form and set the **Link restrictions**:

- **Maximum claims**: how many people may use the link (empty: no limit);
- **Password (optional)**: at least 8 characters;
- **Only these email domains**, for example `example.com`;
- **Only these people**: email addresses.

Click **Create link** and copy the link right away: it is shown only once.

Rules for links:

- Recipients must sign in, and they must be members of the workspace that shared the item. A recipient who is not a
  member yet asks an Admin for an invitation first.
- Links expire after at most the workspace maximum (90 days by default; **Settings → Policies and quotas**), and you
  can revoke them at any time.
- Only a hash of the link is stored, so nobody can read the link back later.

When the recipient opens the link and signs in, they see the shared item, the access level, the expiry, the number of
uses, and your note. They click **Accept and open**. If the link was revoked, has expired, was used as often as
allowed, or is meant for other people, the page says so.

![A private link after sign-in.](images/light-auth-share-link.png)

### Shared with me and Shared by me

Open **Sharing** in the sidebar:

- **Shared with me** lists the bug reports and environments that teammates shared with you, with the sender, the
  access, the status, and the expiry. Open an item to read it or to create your own copy. **Remove** takes a share off
  your list.
- **Shared by me** lists what you shared and with whom. **Revoke** ends access immediately; private links then say
  that they were revoked.
- **Packages** lists reproduction packages. See [Reproduction packages](#reproduction-packages).

![Items shared with you.](images/light-page-shared-with-me.png)

## Reproduce a bug or create your own copy

A developer reproduces a bug in their own copy of its environment. The copy is a new, isolated environment owned by
the developer and linked to the original. The original environment is never changed.

1. Open the bug report and click **Reproduce**. For a shared environment, open it and click **More → Create my
   copy…**.
2. Choose the **Runtime target** where the copy runs, and optionally a **Name of the copy** (by default the original
   name with `-copy`).
3. Choose the options:
   - **Restore the shared data snapshots**: start the copy with the data shared with you;
   - **Start creating it now**: create it right away (otherwise it is saved as a draft);
   - **Move the bug to Reproducing** (bugs only).
4. Read the **Pre-flight check**. It runs before anything is created.
5. Click **Reproduce** (or **Create my copy**).

![The pre-flight check before a reproduction.](images/light-page-bug-reproduce.png)

The pre-flight check shows one line per area, each marked **Ready**, **Check**, or **Blocked**:

| Check | What it tells you |
|---|---|
| **Artifacts** | Whether every image and file is available, for example "2 applications (2 from registries). All referenced files are available." |
| **Data** | Which data snapshots are included or left out, with their size and consistency |
| **Secrets** | Which secrets you must provide. Sharing never includes secret values: create these secrets with your own values (**Open Settings, Secrets**), then click **Check again**. |
| **Runtime** | The original runtime and yours, for example "Original: Docker 27 on Linux (amd64). Yours: Kubernetes 1.33." |
| **Definition** | Whether the definition is valid for the chosen target |

When your runtime differs from the original, **Differences from the original runtime** lists each difference with
its **Impact**: **Info**, **May affect behavior**, or **Blocks recreation**. TestCloudlet never claims that an
environment runs identically everywhere; it tells you what is different.

After you click **Reproduce**, the copy is created, and its progress appears. Click **Open my copy** to open it.

**CLI:** `testcloudlet bug reproduce BUG-1 --target "Local Docker" --name bug-1-repro` (add `--no-data` to start
without the data snapshots).

> **Tip:** To connect your own code to the copy, see
> [For developers: reproduce a bug and connect from your computer](#for-developers-reproduce-a-bug-and-connect-from-your-computer).

## Reproduction packages

A reproduction package is a signed file (`.tcpkg`) that carries a bug report or an environment to another workspace
or another TestCloudlet installation, for example to a developer's own computer.

A package contains:

- the definition, with secret references only;
- the lock: the exact image digests, Git commits, and template versions;
- for bug reports: the report, the captured evidence (redacted), and the attachments;
- small files the definition uses, such as initialization scripts and seed files;
- at level 3: small sanitized or approved data snapshots;
- `REPRODUCE.md` with instructions;
- a `manifest.json` that lists every file with its SHA-256, signed by the workspace (Ed25519).

Images are referenced by digest and pulled from their registries when the package is recreated. Files larger than the
installation's inline limit (50 MB by default) are referenced instead of included; the recipient must already have
them. Secret values are never included.

### Export a package

1. On the bug page, click **More → Export reproduction package…**. For an environment, click **More → Export package
   (.tcpkg)…**.
2. Choose the **Contents**: **Level 1: Blueprint**, **Level 2: Blueprint and artifacts**, or **Level 3: Blueprint and
   test data**. For a bug report, also choose whether to include **Captured logs**, **Attachments**, and **Data
   snapshots of the bug** (level 3 only; empty means the latest shareable snapshot of each service).
3. Click **Export package**. The file is downloaded, and it is listed on **Sharing → Packages**.

![Exporting a package.](images/light-env-21-export-package.png)

**CLI:** `testcloudlet bug export BUG-1 --out bug-1.tcpkg --level 2` (add `--no-logs` or `--no-attachments` to leave
them out).

### Verify, import, and recreate a package

1. Open **Sharing → Packages**.
2. Drop the `.tcpkg` file on **Package file (.tcpkg)**. TestCloudlet checks every file against its SHA-256 and the
   signature before anything is imported. It shows who signed it, the level, and the secrets you will provide. If the
   signer is not known to your workspace, import only packages from people you trust.
3. Click **Import the package**.
4. In the **Packages** list, click **Recreate** next to the package.
5. Choose the **Runtime target**, the name, and the options, and read the pre-flight check.
6. Under **Secrets for the copy**, choose for each secret: **Same name** (one of your secrets with the same name),
   **One of my secrets**, or **New value** (stored as a secret of the new environment only). A package from another
   workspace never uses your secrets unless you choose them.
7. Click **Create my copy**.

![Recreating an imported package.](images/light-page-package-recreate.png)

The **Packages** list shows each package with its **Origin** (**Exported** or **Imported**), its **Signature** (for
example **Signed by Payments QA**), its size, and when it was created. Click the download icon to download a package
again.

**CLI:**

```bash
testcloudlet package verify bug-1.tcpkg               # check integrity and signature only
testcloudlet package import bug-1.tcpkg               # prints the package ID
testcloudlet package preflight pkg_01M8CDF45X... --target "Local Docker"
testcloudlet package recreate pkg_01M8CDF45X... --target "Local Docker" \
  --use-secret PAYMENT_API_KEY=MY_SANDBOX_KEY --secret-from-env GIT_TOKEN=GIT_TOKEN
```

`--use-secret NAME=EXISTING` uses one of your secrets for a secret the package needs. `--secret-from-env
NAME=VARIABLE` stores the value of an environment variable as a secret of the new environment, so values never appear
on the command line.

## Issue trackers and webhooks

TestCloudlet works with your issue tracker instead of replacing it. Admins connect Jira, GitHub, GitLab, or Azure
DevOps (Azure Boards) in **Settings → Integrations**. See [Integrations](#integrations).

**Push or link a bug:**

1. On the bug page, click **More → Push or link an issue…**.
2. Choose the **Tracker** and the **Action**:
   - **Create an issue from this bug report**: the issue gets the description, the steps, the expected and actual
     results, and a link back to TestCloudlet;
   - **Link an existing issue**: enter the **Issue key or URL**.
3. Click **Create issue** or **Link issue**.

The **Details** panel then shows the issue and its status in the tracker. **More → Sync status from ...** refreshes it,
and **More → Remove the link** removes the link (the issue stays in the tracker). When the Admin set up an incoming
webhook, the tracker updates the bug's status by itself; by default, a closed issue marks the bug as **Fixed**.

**Webhooks** send signed HTTP calls to your own systems when bug reports, shares, and packages change. See
[Webhooks](#webhooks).

# For developers: reproduce a bug and connect from your computer

A QA engineer finds a bug in an environment and shares it with you. You, the developer, run the code on your own
computer, in your IDE. How do you connect your code to the environment? There are three ways.

![Three ways to connect your computer to a QA environment.](images/three-ways.svg)

| Way | What you get | Passwords | Best for |
|---|---|---|---|
| **A. Your own copy** | A new environment that belongs to you, recreated from the bug or the shared environment | Yes: you own the copy | Debugging with your code, your breakpoints, and the same versions and data |
| **B. Replace one component with your local code** | Your copy, where one application is the code in your IDE | Yes | Changing one service while the rest of the system runs around it |
| **C. Live read-only access (level 4)** | A view of QA's running environment | No, by design | Watching the original: its endpoints, logs, events, and architecture |

## Way A: your own copy

Your own copy is a new environment with the same definition, the same exact versions, and the data shared with you.
It belongs to you, so you may read its credentials and connect your code to it. The original QA environment is never
changed.

### Choose where your copy runs

You choose the **Runtime target** when you create the copy:

- **On the team server.** Click **Reproduce** on the bug report, or **More → Create my copy…** on a shared environment,
  and choose one of the team's targets. See
  [Reproduce a bug or create your own copy](#reproduce-a-bug-or-create-your-own-copy).
- **On your own computer, through a remote agent.** An Admin creates a join token for a new target named after your
  computer (**Settings → Runtime targets and agents → Add an agent**). You install TestCloudlet on your computer and
  start the agent with that token (see [Remote agents](#remote-agents)). Your computer becomes a runtime target of
  the team server, and you choose it for your copy. The agent connects out to the server over HTTPS, so your computer
  needs no open ports.
- **Offline, in a local installation.** Somebody exports the bug as a package (**More → Export reproduction
  package…**, level 2 or 3). You install TestCloudlet on your computer (`pip install testcloudlet`, then
  `testcloudlet server --open`), open **Sharing → Packages**, import the package, and click **Recreate** with the
  target **Local Docker**. Your Docker engine must be able to pull the images the package names.

When the copy runs on your own computer (through an agent or in a local installation), its published ports listen on
`127.0.0.1` of your computer. Your code reaches them as `localhost`.

> **Note:** An agent whose local policy sets no `public_host` publishes ports on `127.0.0.1` only, while the
> endpoint URLs show the computer's host name. On that computer, use `localhost` with the port shown.

### Point your code at the copy

You have three options. All of them work on your own copy.

**1. Write the service URLs to a `.env` file.**

```bash
testcloudlet env endpoints customer-portal-qa-copy --format dotenv --public > .env
```

The file gets one line per published port, named `<COMPONENT>_<PORT NAME>_URL`, for example:

```text
FRONTEND_HTTP_URL=http://localhost:20000
API_HTTP_URL=http://localhost:20001
POSTGRES_POSTGRES_URL=tcp://localhost:20002
```

Only published ports appear with `--public`. Databases and queues are published only when **Publish the main port to
the runtime host** is on (`expose: true`). Because the copy is yours, you can turn it on: open the copy's
**Definition** tab, add `expose: true` to the service, and click **Save and apply**.

**2. Read the passwords.**

```bash
testcloudlet env credentials customer-portal-qa-copy postgres
```

The command shows the service's `host`, `port`, `database`, `username`, `password`, and `url`. The host and port are
the address inside the environment (for example `postgres:5432`); from your computer, use the published address from
step 1, or the address `env connect` prints. Revealing credentials is allowed because you own the copy, and it is
recorded in the audit log. Passwords that come from stored secrets are never shown; the copy uses your own secrets
for them.

**3. Forward the ports with `testcloudlet env connect`.** This works even when nothing is published. See the next
section.

### Connect with testcloudlet env connect

`testcloudlet env connect` forwards the ports of an environment's components to `localhost` on your computer, through
the TestCloudlet server.

```text
testcloudlet env connect ENVIRONMENT [COMPONENT[:PORT][=LOCAL_PORT]]...
                         [--address 127.0.0.1] [--dotenv FILE]
```

| You type | What is forwarded |
|---|---|
| `testcloudlet env connect customer-portal-qa-copy` | Every port of every component |
| `... customer-portal-qa-copy postgres` | Every port of `postgres` |
| `... customer-portal-qa-copy postgres:5432` | One port of `postgres` (the number or the port's name) |
| `... customer-portal-qa-copy postgres:5432=15432` | Port 5432 of `postgres` on local port 15432 |
| `... customer-portal-qa-copy postgres api` | Every port of `postgres` and of `api` |

How it works:

1. Each port listens on the same number on your computer when that number is free, otherwise on the next free port.
   (On Linux and macOS, ports below 1024 need administrator rights, so they start at 8000 plus the port: port 80
   listens on 8080.)
2. The command prints a table with the **Component**, the **Port**, and its address **On this computer**, for example
   `tcp://127.0.0.1:5432`.
3. Your code connects to `127.0.0.1` and that port. Each connection is carried to the component over the server's
   HTTPS connection (a WebSocket).
4. Press **Ctrl+C** to stop forwarding.

Options:

- `--address` picks the local interface the ports listen on. The default, `127.0.0.1`, means only your computer can
  use them.
- `--dotenv FILE` writes the local addresses to a file, with the same names as `env endpoints --format dotenv`:

  ```bash
  testcloudlet env connect customer-portal-qa-copy postgres api --dotenv .env
  ```

  ```text
  POSTGRES_POSTGRES_URL=tcp://127.0.0.1:5432
  API_HTTP_URL=http://127.0.0.1:8080
  ```

Things to know:

- **Only the server must be reachable.** The traffic goes through the TestCloudlet server's HTTPS address, not through
  the environment's ports. This makes `env connect` handy for Kubernetes environments and for environments behind a
  firewall.
- **Where it works:** environments on the server's Docker and Kubernetes targets. Components that run on a remote
  agent are reached through the agent host's published ports instead; `env connect` tells you so.
- **Who may use it:** it needs the right to run commands in the environment (`env.exec`). You have it on your own copy.
  Level-4 live shares do not include it.
- **The environment must be running** (Ready or Degraded).
- **Limits:** idle connections close after 30 minutes, and each person may have 32 open connections at a time.
- **Audit:** every connection is recorded in the audit log as `environment.connected`.
- **Sign-in:** `env connect` uses your CLI login (`testcloudlet login`), which creates an access token with the
  `write` scope.

### A complete example

You received `BUG-1` and want to debug the API in your IDE against the same database:

1. Open `BUG-1` and click **Reproduce**. Choose a target, keep **Restore the shared data snapshots** on, and click
   **Reproduce**. Your copy is called `customer-portal-qa-copy`.
2. Sign in with the CLI and forward the database:

   ```bash
   testcloudlet login --server https://testcloudlet.example.com
   testcloudlet env connect customer-portal-qa-copy postgres --dotenv .env
   ```

3. In another terminal, read the database name, user, and password:

   ```bash
   testcloudlet env credentials customer-portal-qa-copy postgres
   ```

4. Start the API in your IDE with the database at `127.0.0.1:5432` (from `.env`) and the credentials from step 3.
5. Reproduce the bug with the steps of the bug report, and debug.
6. When you are done, press **Ctrl+C**, move the bug to its next status, and delete your copy (or let its time to live
   end).

## Way B: replace one component with your local code

Sometimes you want the whole system around your code: the frontend, the workers, and the queues of the environment
call the API that runs in your IDE. In your copy (never in QA's original), change that application to an
external application with the address of your code.

1. Open your copy and click the **Definition** tab, then **Edit with forms**.
2. On **Applications**, open the application you work on, for example `api`.
3. Under **Source**, choose **External app**. Enter the **URL of the running application**: the address where the
   environment's containers reach your code (see below). Optionally enter a **Health check path**.
4. Go to the last step and click **Save revision**. When the copy is running, TestCloudlet applies the new revision
   right away; otherwise, apply it later with **Apply revision N** in the header. Or edit the YAML on the Definition
   tab and click **Save and apply**:

   ```yaml
   applications:
     api:
       kind: backend
       source:
         type: external
         url: http://host.docker.internal:8080
         health: {path: /health}
   ```

5. Start your code. The other components now call it at that URL. Your code reaches the environment's services
   through their published ports or `env connect` (Way A).

### host.docker.internal

On Docker runtime targets, every container can reach the computer that runs Docker by the name
`host.docker.internal`. Docker Desktop already provides this name. TestCloudlet now adds it on Linux Docker Engine as
well (version 20.10 and later). It is not added for Windows containers or Kubernetes.

The typical use: the environment runs on your own computer (in a local installation, or through a remote agent on
your laptop), and one application runs in your IDE. Set that application to **External app** with the URL
`http://host.docker.internal:8080`, where 8080 is the port your code listens on.

> **Note:** On Linux, containers reach your computer through the Docker bridge network. Make your code listen on all
> interfaces (`0.0.0.0`), not only on `127.0.0.1`, and allow the connection in your computer's firewall.

Administrators can turn the name off for a target with the target setting `host_alias: false`.

When the environment runs on another computer, such as the team server, `host.docker.internal` means that computer,
not yours. Then the URL must be an address of your computer that the target can reach, for example through the
office network or the VPN.

## Way C: live read-only access (level 4)

With live access, you see QA's running environment as it is: its status, endpoints, logs, events, and architecture.
You get no passwords, no database console, no commands in containers, and no `env connect`. This is by design: the
environment and its data stay QA's, and nothing you do can change them.

1. The QA engineer opens the environment's **Sharing** tab, chooses you under **Member**, chooses **Level 4: Live
   access**, and clicks **Share**. They can also turn on **Let them operate it**, so you can start, stop, and restart
   its components.
2. You open **Sharing → Shared with me** and click the environment.
3. Read the **Logs**, **Events**, **Health**, and **Architecture** tabs while QA reproduces the bug. Published
   endpoints work from your computer when your network reaches the target.

To debug with your own code and data, ask for the bug report or a share at level 1 to 3, and create your own copy
(Way A).

## Network requirements

What you can reach from your computer depends on how the runtime target publishes ports:

- **Applications:** the web ports of frontends and backends are published automatically, on a free port of the
  target's port range (default `20000-29999`).
- **Databases and queues:** they are published only with `expose: true` (**Publish the main port to the runtime
  host**). In infrastructure-only mode, this is the default.
- **Your own computer:** a local installation (and an agent without `public_host`) publishes on `127.0.0.1`, so only
  your computer can connect.
- **Team server targets:** an administrator sets the target's **Public host** (the name people use), the bind address
  (`0.0.0.0`, **Publish on the machine's network address**), and the **Port range**, and opens that range in the
  firewall to the office network or the VPN only. See [Runtime targets](#runtime-targets).
- **Remote agents:** the agent's local policy sets `public_host` and `port_range`. With `public_host`, published ports
  listen on every interface of the agent host.
- **Kubernetes:** published ports become node ports (the default), ingress host names under a base domain, or load
  balancers. With **Nothing published (port-forward)**, use `testcloudlet env connect`.
- **`env connect`** needs only the TestCloudlet server's HTTPS address.
- **HTTPS through the environment gateway:** install your workspace's certificate authority as trusted on your
  computer. Download it in **Settings → Workspace → Download ca.crt**, on the environment's **Endpoints** tab, or
  from `GET /api/v1/workspace/ca.crt`.

# Automation

Everything you do in the web interface, you can also do from a terminal, a CI pipeline, a script, or an AI assistant.
They all use the same REST API, the same permissions, and the same validation.

## The command-line tool (CLI)

### Install the CLI

The CLI comes with the `testcloudlet` Python package. It works on Windows, macOS, and Linux.

```bash
pip install testcloudlet     # or: uv tool install testcloudlet, or pipx install testcloudlet
testcloudlet --help          # every command has --help
testcloudlet version
```

### Sign in with the CLI

```bash
testcloudlet login --server https://testcloudlet.example.com    # asks for email and password
testcloudlet login --server https://testcloudlet.example.com --token tcp_...
testcloudlet whoami
testcloudlet logout
```

With your email and password, `login` creates a personal access token (valid for 90 days, scope `write`) and stores it
in your operating system's keyring, or in the CLI configuration file (readable only by you) when there is no keyring.
For a server on your own computer, use `--server http://127.0.0.1:7600`.

**Personal access tokens** are for the CLI, CI pipelines, and the MCP server. To create one in the web interface:

1. Open your account menu and click **Profile and access tokens**.
2. Under **Personal access tokens**, click **New token**.
3. Enter a **Name** (for example "CI pipeline"), choose the **Scopes**, and set **Expires after (days)** (at most one
   year).
4. Click **Create token**, and copy the token right away. It is shown only once; TestCloudlet stores only a hash.

![Personal access tokens in your profile.](images/light-page-profile.png)

| Scope | Allows |
|---|---|
| `read` | Listing and inspecting. A read token never changes anything (apart from validation, previews, and read-only console queries). |
| `write` | Everything a member with your role may do: create and operate environments, bugs, and shares |
| `admin` | Workspace administration (Owners and Admins only), and installation administration for installation administrators |

To revoke a token, click **Revoke** next to it. Tools that use it lose access immediately.

**Which server and token the CLI uses**, in this order: the `--server` and `--token` options, the
`TESTCLOUDLET_SERVER` and `TESTCLOUDLET_TOKEN` environment variables, then the stored login of the current profile.
Without any of them, the server is `http://127.0.0.1:7600`.

**Profiles** keep several servers or accounts apart: `testcloudlet login --profile staging ...`, then
`--profile staging` or `TESTCLOUDLET_PROFILE=staging`.

### Output formats and global options

Global options come before the command, for example `testcloudlet --output json env list`.

| Option | Meaning |
|---|---|
| `--output`, `-o` `table`, `json`, or `yaml` | Output format. With `json` and `yaml`, data goes to standard output and progress and messages go to standard error. |
| `--server URL`, `--token TOKEN`, `--profile NAME` | Which server and login to use |
| `--non-interactive` | Never ask questions. Automatic when `CI` is `true` or `1`, or when input is not a terminal. |
| `--no-color` | No colors (also with `NO_COLOR`) |

Lifecycle commands wait for their operation and show its steps. `--no-wait` returns at once; follow the operation with
`testcloudlet operation wait`. Definition files can refer to local files and folders; the CLI uploads them
(respecting `.dockerignore` and `.gitignore`). Files outside the definition's folder need `--allow-outside-files`.

### Exit codes

| Code | Meaning |
|---|---|
| 0 | Success |
| 1 | General error |
| 2 | Invalid command usage |
| 3 | Validation failed |
| 4 | Operation failed (also: tests failed) |
| 5 | Timed out |
| 6 | Not found |
| 7 | Permission denied, or not signed in |
| 8 | Conflict, for example another operation is running |
| 9 | Runtime or server unavailable |

### The most useful commands

```bash
testcloudlet env create -f testcloudlet.yaml --name qa-42 --ttl 4h     # waits until ready
testcloudlet env list --mine
testcloudlet env status qa-42
testcloudlet env endpoints qa-42 --format dotenv --public > .env
testcloudlet env credentials qa-42 postgres
testcloudlet env connect qa-42 postgres --dotenv .env
testcloudlet env logs qa-42 -c api --follow
testcloudlet env snapshot qa-42 --name before-test
testcloudlet env reset-data qa-42
testcloudlet env extend qa-42 --by 2h
testcloudlet env destroy qa-42 --yes
testcloudlet bug create --env qa-42 --title "..." --share
testcloudlet bug reproduce BUG-12
```

The [CLI command summary](#cli-command-summary) lists every command. The CLI reference (`docs/cli.md`) describes every
option.

## CI pipelines

A pipeline creates an environment for each build, runs the tests against it, collects the results, and deletes it:

1. Build the application image and push it to a registry.
2. Create the environment with that image.
3. Run the tests and collect the results.
4. Delete the environment (always, also when the tests fail).

```bash
export TESTCLOUDLET_SERVER=https://testcloudlet.example.com TESTCLOUDLET_TOKEN=tcp_...
testcloudlet --output json env create -f testcloudlet.yaml --name "ci-$BUILD_ID" --ttl 2h \
  --set applications.api.source.image=registry.example.com/api:$GIT_SHA > environment.json
testcloudlet --output json env endpoints "ci-$BUILD_ID" > endpoints.json
testcloudlet test run "ci-$BUILD_ID" --suite smoke --junit results/smoke.xml
testcloudlet env destroy "ci-$BUILD_ID" --yes
```

Tips:

- Give each pipeline its own personal access token with the `write` scope and an expiry date.
- Use a short time to live (`--ttl 2h`). It deletes the environment even when the pipeline is cancelled before the
  last step.
- Environment names can contain the build number; ports are allocated automatically, so pipelines can run in
  parallel.
- The TestCloudlet target must be able to pull the image the pipeline pushed. For a private registry, store its
  credentials as a TestCloudlet secret and reference it in the definition (`registry_auth`).

### Test runs and JUnit

`testcloudlet test run ENVIRONMENT --suite NAME` runs a test suite of the definition (the `tests` section) and waits
for the result. It exits with code 4 when tests fail. `--junit FILE` writes the JUnit XML report for your CI system,
and `--artifacts FOLDER` downloads every result file. `testcloudlet test list --env ENVIRONMENT` shows recent runs, and
`testcloudlet test show RUN_ID` shows one run with its failures.

Your own tests can also run on the CI runner and reach the environment through its public URLs.

### Ready-made CI templates

The folder `integrations/ci/` of the TestCloudlet repository contains templates:

| System | Template |
|---|---|
| GitHub Actions | A composite action (`integrations/ci/github`) with the commands `install`, `create`, `test`, and `destroy`, plus an example workflow |
| GitLab CI | An include template with the jobs `.testcloudlet-create`, `.testcloudlet-test`, and `.testcloudlet-destroy` |
| Jenkins | A declarative pipeline (`Jenkinsfile`) |
| Azure DevOps | A steps template and an example pipeline |
| Buildkite | An example pipeline |

After `create`, the GitHub Action and the Azure DevOps template give later steps the variables
`TESTCLOUDLET_ENVIRONMENT`, `TESTCLOUDLET_ENVIRONMENT_ID`, `TESTCLOUDLET_PUBLIC_URL_<COMPONENT>` (the first public URL
of each component; `payment-api` becomes `PAYMENT_API`), and `TESTCLOUDLET_PUBLIC_URL_<COMPONENT>_<PORT>`. On failure,
the templates save the environment's logs and events before they delete it.

## REST API basics

The REST API is the interface of everything in TestCloudlet: the web interface, the CLI, the MCP server, and the
agents use it. Every server describes itself:

- the OpenAPI 3.1 document at `/api/v1/openapi.json`;
- interactive documentation at `/api/docs` (on local installations, or when the administrator turns it on).

All endpoints are under `/api/v1`. The API reference (`docs/api.md`) lists every endpoint.

**Authentication:** send a personal access token in the `Authorization` header:

```bash
curl -fsS -H "Authorization: Bearer $TESTCLOUDLET_TOKEN" \
  https://testcloudlet.example.com/api/v1/auth/me
```

A token belongs to the workspace in which it was created, and it can do only what its scopes and your role allow.

**Errors** are problem details in JSON. The `code` field (for example `TC-VALIDATION`) is stable and safe to use in
scripts; `detail` explains the problem in plain language. Validation errors list every problem with the field and a
suggestion. Errors never contain secret values or stack traces; an unexpected error includes a `request_id` to give to
your administrator.

**Idempotency keys:** requests that create something or start an operation accept an `Idempotency-Key` header (up to
200 characters, for example a UUID). Sending the same request again with the same key returns the original result
instead of doing the work twice, so retries after a timeout are safe. Keys are kept for 24 hours and count only for
the person who sent them. Reusing a key for a different request fails with `409` (`TC-IDEMPOTENCY`).

```http
POST /api/v1/environments/env_01JD8Z6Q4TB3W5ZK0M7Y2C9F1A/create
Idempotency-Key: 7f6c2c0e-8f0c-4c55-9a3e-0f8f3c1d2b11
```

**Long-running operations:** lifecycle actions answer `202 Accepted` with an operation. Follow it with
`GET /api/v1/operations/{op_id}` until its status is `succeeded`, `failed`, or `cancelled`, or with live events.

**Live events** use Server-Sent Events:

| Stream | Events |
|---|---|
| `GET /api/v1/operations/{op_id}/events` | Events of one operation |
| `GET /api/v1/events` | Events of the workspace; add `?environment_id=` for one environment |
| `GET /api/v1/environments/{env_id}/logs/stream` | Live logs of one or all components (redacted) |

To resume after a disconnection, send the last received event ID in the `Last-Event-ID` header (or as `?after=`).

**Other conventions:** IDs have prefixes (`env_` environments, `op_` operations, `prj_` projects, `bug_` bug
reports). Lists that can grow are paginated with `limit` and `cursor`. Changing a definition with
`PUT /api/v1/environments/{env_id}/definition` needs the `If-Match` header with the revision you read (`"rev-3"`), so
you never overwrite somebody else's change. Each token or session may send 600 requests per minute by default;
over the limit, requests get `429` with a `Retry-After` header.

**Example:** create an environment from a definition and start its creation.

```bash
API=https://testcloudlet.example.com/api/v1
AUTH="Authorization: Bearer $TESTCLOUDLET_TOKEN"
curl -fsS -H "$AUTH" -H "Content-Type: application/json" -X POST "$API/environments" \
  -d '{"definition": {"version": "1", "project": {"name": "shop"},
       "environment": {"name": "qa-42"}, "services": {"db": {"type": "postgresql"}}}}'
# take "id" from the answer, then:
curl -fsS -H "$AUTH" -H "Idempotency-Key: $(uuidgen)" -X POST "$API/environments/env_.../create"
```

## The MCP server for AI assistants

The MCP server lets AI assistants such as Claude Code, Claude Desktop, Visual Studio Code with GitHub Copilot, Cursor,
Windsurf, and JetBrains AI list, inspect, create, and explain your environments. MCP (Model Context Protocol) is the
standard way for assistants to use tools. The MCP server acts with your own login, so the assistant can do exactly what
you may do, and nothing more.

### Set it up

1. Sign in with the CLI: `testcloudlet login --server https://testcloudlet.example.com`. (Or set `TESTCLOUDLET_SERVER`
   and `TESTCLOUDLET_TOKEN`.) A token with the `read` scope gives the assistant read-only access.
2. Add the server to your assistant. For Claude Code:

   ```bash
   claude mcp add testcloudlet -- testcloudlet mcp serve
   ```

   For Claude Desktop, Cursor, and other clients that start servers themselves, configure the command `testcloudlet`
   with the arguments `mcp serve`, for example:

   ```json
   {
     "mcpServers": {
       "testcloudlet": {"command": "testcloudlet", "args": ["mcp", "serve"]}
     }
   }
   ```

   For Visual Studio Code, create `.vscode/mcp.json` with
   `{"servers": {"testcloudlet": {"type": "stdio", "command": "testcloudlet", "args": ["mcp", "serve"]}}}`.

3. If the assistant cannot find `testcloudlet`, use the full path of the command, for example
   `C:\Users\you\.local\bin\testcloudlet.exe`.

Clients that connect to a URL instead: start `testcloudlet mcp serve --http` (it listens on
`http://127.0.0.1:7601/mcp`, on your own computer only) and give the client that URL.

### Modes and confirmations

| Command | Behavior |
|---|---|
| `testcloudlet mcp serve` | Default. Every tool that creates, starts, stops, deletes, restores, shares, or runs something asks **you** to confirm in your MCP client first. |
| `testcloudlet mcp serve --read-only` | Offers only the tools that read. The safest choice for assistants that only investigate. |
| `testcloudlet mcp serve --allow-changes` | Lets changing tools run without the confirmation request. Only for clients that cannot show such requests; their own tool approval then decides. |

The confirmation comes from you, never from the assistant. So instructions hidden in a bug report, a comment, or a log
line cannot approve anything. If you decline, nothing changes. Every MCP call is recorded in the audit log with the
channel `mcp`, and every output is redacted.

The tools:

| Tool | What it does | Kind |
|---|---|---|
| `list_projects`, `list_environments` | Projects, and environments with their state | Reads |
| `get_environment_status` | State, components, endpoints, and the last error | Reads |
| `get_environment_logs` | Recent log lines (redacted), filtered by component and text | Reads |
| `get_component_details` | One component's state, image, ports, variables (secrets masked), and events | Reads |
| `get_image_scans` | The latest image scans of an environment and their findings | Reads |
| `list_templates` | The component catalog and environment templates | Reads |
| `validate_environment` | Validates a definition and returns its problems with suggestions | Reads |
| `get_operation` | The progress of an operation | Reads |
| `list_bug_reports`, `get_bug_report` | Bug reports with steps, evidence, and comments | Reads |
| `query_database` | A read-only query against a database of an environment | Reads |
| `create_environment`, `start_environment` | Creates or starts an environment | Changes; asks you first |
| `create_bug_report`, `reproduce_bug` | Creates a bug report with evidence, or recreates its environment | Changes; asks you first |
| `stop_environment`, `restart_component`, `delete_environment` | Stops, restarts, or deletes | Changes; asks you first |
| `reset_data`, `run_job`, `invoke_function` | Resets data, runs a job, or invokes a function | Changes; asks you first |
| `share_bug_report` | Shares a bug report with a person at a level | Changes; asks you first |

> **Tip:** Create a separate access token for your assistant (with the `read` scope when it only needs to look), so
> you can revoke it on its own.

# AI assistance

TestCloudlet can use an AI model to draft, explain, and summarize: describe an environment in plain words, explain a
failure, summarize logs, draft a bug report, and more. AI assistance is optional and **off by default**.

AI never changes anything on its own. Every result is a suggestion, labeled **AI suggestion** with the provider and
model that produced it. Review it before you use it: AI can be wrong. Anything that would change an environment still
goes through validation, permissions, and your confirmation.

The product works normally without AI. When AI is off, the AI buttons do not appear.

## Turn on AI assistance

An Owner or Admin sets it up once for the workspace:

1. Open **Settings → AI assistance**. Read what each feature sends under **Features and routing**.
2. Under **Connections**, click **Add connection**. Choose the **Provider**, enter a **Name**, the **Model**, and the
   **Credential** (for example an API key), plus the fields the provider needs. The credential is stored as a
   workspace secret and never shown again.
3. Click **Test connection**. TestCloudlet sends a tiny request and reports whether the provider answered, the model
   exists, and structured output works. Then click **Add connection**.
4. Choose the **Default connection**, and optionally a **Fallback connection**.
5. Under **Features and routing**, turn on the features you want. You can route a feature to another connection, for
   example log summaries to a self-hosted model.
6. Under **Data controls and limits**, set the data rules and the budgets.
7. Turn the switch at the top of the page to **On**.
8. Click **Save AI settings**. Nothing is saved until you click it; **Discard changes** undoes your edits.

![The AI assistance settings: features, the data each sends, and routing.](images/light-settings-ai.png)

Members with the permission `ai.use` (Owners, Admins, QA Engineers, and Developers) then see the AI actions. The
installation setting `TESTCLOUDLET_AI_ALLOWED=false` turns AI off for every workspace, whatever the workspace
settings say.

## Providers

You can connect several providers at once. Claude is the default.

| Provider | Connection | Default model | Needs |
|---|---|---|---|
| Claude API (Anthropic) | `anthropic` | `claude-opus-5-5` | An Anthropic API key |
| Claude Platform on AWS | `claude-platform-aws` | `claude-opus-5-5` | Region and workspace ID; AWS keys or an API key |
| Claude on Amazon Bedrock | `bedrock` | `anthropic.claude-opus-5-5` | Region; AWS access keys or an API key |
| Claude on Google Cloud Vertex AI | `vertex-claude` | `claude-opus-5-5` | Region and project ID; a service account key |
| Claude on Microsoft Foundry | `foundry` | `claude-opus-5-5` | An API key, or Microsoft Entra ID |
| OpenAI | `openai` | Your choice | An OpenAI API key; optional organization and project |
| Azure OpenAI | `azure-openai` | Your deployment | Endpoint, deployment, and API version; an API key or Microsoft Entra ID |
| Gemini API or Gemini on Vertex AI | `gemini` | Your choice | An API key, or a service account with project ID and region |
| Self-hosted, OpenAI-compatible (Ollama, vLLM, LM Studio, LocalAI, LiteLLM, or another gateway) | `openai-compatible` | Your choice (for example Llama, Qwen, Mistral, Gemma) | A base URL; an optional API key |

Mark a self-hosted connection **Self-hosted: data stays in the organization**. Connections without a stored credential
may use the server's own cloud identity (AWS role, Google application default credentials, Microsoft Entra ID) only
when the installation allows it (`TESTCLOUDLET_AI_ALLOW_AMBIENT_CREDENTIALS=true`).

**Routing and fallback:** every feature uses the default connection unless you route it elsewhere. When a connection
is unavailable, rate-limited, or out of budget, the request moves to the fallback connection, and the result says so.
A model that declines a request is not silently asked elsewhere. Features that need tools (**Ask about this
environment**) are offered only on connections with tool use.

## Features and where to find them

| Feature | What it does | Where you use it |
|---|---|---|
| Describe an environment | Turns a plain-language description into a definition draft | Wizard, step 1: **Describe it**, then **Draft the environment** and **Use this draft** |
| Build help | Proposes a build strategy and commands when detection finds nothing or a build fails | Wizard, Applications: **Build help**, then **Apply these settings** |
| Explain a failure | Explains a failed component or operation in plain language, with suggested fixes | Failure banner: **Explain the failure** |
| Summarize logs | Summarizes a time window, groups repeated errors, and finds the first error | Logs tab: **Summarize logs** |
| Draft a bug report | Turns your notes and the captured evidence into the report's fields | Bug report form: **Draft the report from my notes** |
| Find duplicates | Lists likely duplicates among the open bugs of the project | Bug page: **Find duplicates** |
| Suggest data masking | Proposes a sanitization profile from table and column names and types | **Settings → Data and sanitization → New profile**: **Suggest masking rules** |
| Summarize a reproduction | Summarizes the bug, its evidence, and the differences between the original and the recreated environment | Bug page: **Summarize the reproduction** |
| Generate test data | Creates synthetic seed data (SQL, CSV, or JSON) from a schema, never from real rows | REST API: `POST /api/v1/ai/test-data` |
| Ask about this environment | Answers questions with read-only tools (status, events, health, redacted logs, definition) and cites the evidence | REST API: `POST /api/v1/ai/ask` |
| Suggest smoke tests | Proposes a Newman collection or a pytest file from the application's OpenAPI document | REST API: `POST /api/v1/ai/smoke-tests` |

## Data controls

| Setting | Default | Effect |
|---|---|---|
| **Allow log excerpts** | Off | Lets log-based features (build help, explain a failure, summarize logs, ask) send log lines: at most the last 300 redacted lines per component. |
| **Send log excerpts and test data only to self-hosted connections** | Off | Log excerpts and generated test data go only to connections marked self-hosted (`TC-AI-007` otherwise). |
| **Keep AI transcripts for 30 days** | Off | Stores the prompts and answers for 30 days. Otherwise only the audit record is kept. |

These rules always apply, for every provider:

- logs, evidence, and definitions pass through the redactor first; secret values are never sent;
- row data from databases is never sent;
- logs, repository files, bug texts, and API documents are treated as untrusted data, kept apart from instructions;
- AI output is checked like your own input and never executed;
- requests use the provider's "do not train" and "do not retain" options where the provider offers them.

## Budgets, limits, and usage

| Setting | Default |
|---|---|
| **Monthly token budget** (workspace) | 2,000,000 tokens (`TC-AI-003` when used up) |
| Monthly token budget of one connection | Not set (the workspace budget only) |
| **Requests per user per hour** | 60 |
| **Request timeout (seconds)** | 60 |

**Usage this month** shows the tokens used against the budget, by feature and by connection. **Recent AI requests**
lists every request with its feature, user, model, tokens, duration, and outcome. Every request is recorded in the
audit log.

## When AI is unavailable

AI actions show a short explanation instead of a result:

| Code | Meaning |
|---|---|
| `TC-AI-001` | AI assistance, or this feature, is turned off. |
| `TC-AI-002` | The provider returned an error or could not be reached. |
| `TC-AI-003` | The token budget of the workspace or the connection is used up. |
| `TC-AI-004` | The model declined the request. |
| `TC-AI-005` | The feature needs a capability (tool use or structured output) that the connection lacks. |
| `TC-AI-006` | The answer did not match the expected format, even after one retry. |
| `TC-AI-007` | The workspace policy allows this data only on self-hosted connections. |

# Administration

This chapter is for Owners, Admins, and installation administrators. Most settings are in **Settings** in the
sidebar. Sections marked with a lock are managed by Owners and Admins; other members can read some of them.

## Workspaces

A workspace is the boundary between teams: every project, environment, secret, and bug report belongs to exactly one
workspace, and nothing is visible from another workspace.

Open **Settings → Workspace** to:

- change the workspace **Name** (click **Save**). The **Slug** and **ID** are shown for scripts;
- see **Your workspaces** and your role in each. Switch between them with the workspace menu in the header;
- create a **New workspace**: a separate tenant with its own projects, members, targets, and secrets. You become its
  Owner. Only installation administrators create workspaces, unless the installation lets everybody do it
  (`TESTCLOUDLET_WORKSPACE_SELF_SERVICE=true`);
- **Download ca.crt**: the certificate authority of the workspace's environment gateways. Install it as trusted on
  test computers and devices that open environments over HTTPS.

![Workspace settings.](images/light-settings-workspace.png)

## Members and invitations

Open **Settings → Members and invitations**.

**Invite someone:**

1. Enter the person's **Email** and choose a **Role**. Each role shows a short description.
2. Click **Invite**.
3. When the server can send email, the person receives the invitation. Otherwise TestCloudlet shows the invitation
   link once: copy it and send it yourself.

Invitations expire after 7 days and can be used once. **Open invitations** lists the invitations that were not used
yet; click the delete icon to revoke one.

![Members and invitations.](images/light-settings-members.png)

**Change a role:** choose another role in the **Role** column. Admins cannot change Owners.

**Remove a member:** click the remove icon at the end of the row, then **Remove member**. The person loses access
immediately: their sessions and tokens for this workspace are revoked. Their environments stay and are reassigned to an
Admin.

Roles are described in [Roles](#roles), and every permission in [Roles and permissions](#roles-and-permissions).

**On the server**, installation administrators can also create accounts directly:

```bash
testcloudlet admin create-user maria@example.com "Maria Garcia" --role qa_engineer \
  --workspace payments-qa
testcloudlet admin reset-password maria@example.com
```

## Installation administrators

Installation administrators stand above all workspaces. The account created at setup is the first one. Only they:

- create workspaces (unless self-service is on);
- install licenses;
- add and configure runtime targets that use the server's own Docker engine or cluster access.

Manage them on the server:

```bash
testcloudlet admin installation-admin lead@example.com            # grant
testcloudlet admin installation-admin old-lead@example.com --revoke
```

The last installation administrator cannot be removed. Keep the group small: team leads usually need only the
workspace Owner role.

## Runtime targets

A runtime target is a place where environments run. Open **Settings → Runtime targets and agents**.

![Runtime targets and agents.](images/light-settings-targets.png)

Each target card shows:

- its type (**Docker**, **Kubernetes**, or **Simulator**) and how it connects: **Server access** (the server's own
  Docker or cluster access), **Own credentials** (a pasted kubeconfig), **Agent**, or **Simulator**;
- its status: **Online**, **Offline**, **Unavailable**, or **Not checked**;
- **Default** when new environments run there unless they choose another target;
- the connection, public host, port range, runtime version, and when it was last checked;
- after a check, the capabilities it supports, such as builds, network policies, egress control, GPUs, Helm, and
  volume snapshots.

Click the refresh icon to **check** a target now. The **…** menu has **Edit**, **Make default**, and **Remove**
(targets that environments still use cannot be removed).

### Add a target

1. Click **Add target**.
2. Enter a **Name** and choose the **Type**:
   - **Docker**: the server's Docker engine, or `ssh://user@host`, or `tcp://` with TLS, under **Docker host**.
     Unauthenticated Docker over TCP (port 2375) is refused. Only installation administrators add Docker targets;
     to use your own Docker hosts, connect them with an agent instead.
   - **Kubernetes**: choose how TestCloudlet reaches the cluster. Owners and Admins paste **A kubeconfig with embedded
     credentials**; it is stored encrypted, never shown again, and may not run programs or read files on the server.
     Installation administrators can also use **The server's kubeconfig file or a context in it** or **The in-cluster
     service account of the server**.
   - **Simulator (tests and demos)**: nothing runs. **Speed** makes simulated time faster.
3. Under **Publishing**, set the **Public host** (the name people use in URLs) and the **Port range** for published
   ports. For Kubernetes, choose the **Exposure**: **NodePort (default)**, **Ingress with a base domain** (with **Base
   domain** and **Ingress class**), **LoadBalancer services**, or **Nothing published (port-forward)**, and optionally
   a **Storage class**. **Registry** is where source builds for remote targets are pushed.
4. For a Docker target that other people use, turn on **Publish on the machine's network address**: published ports
   then listen on all interfaces (`0.0.0.0`) instead of `127.0.0.1`. Set the public host to the machine's address, and
   open the port range in the firewall to the office network or the VPN only.
5. Under **What containers may use**, list **Allowed Linux capabilities** (beyond the safe default set, for example
   `SYS_PTRACE`) and **Allowed devices** (for example `/dev/kvm` for Android emulators), only when needed.
6. Optionally turn on **Default target for new environments**, and click **Add target**. Then check it to detect its
   capabilities.

**CLI:**

```bash
testcloudlet target list
testcloudlet target add "Team Kubernetes" --type kubernetes \
  --kubeconfig ./team-kubeconfig.yaml --default
testcloudlet target update "Local Docker" --setting public_host=qa-docker-01.example.com \
  --setting bind_address=0.0.0.0 --setting port_range=20000-29999
testcloudlet target check "Local Docker"
```

### Target settings

These settings are the most useful. The installation guide (`docs/installation.md`) lists every setting.

| Docker setting | Default | Meaning |
|---|---|---|
| `public_host` | `localhost` | Host name in the URLs of published ports |
| `bind_address` | `127.0.0.1` | Address that published ports listen on; `0.0.0.0` for hosts other people use |
| `port_range` | `20000-29999` | Range of automatically allocated ports |
| `allow_privileged_ports` | `false` | Allow fixed published ports below 1024 |
| `registry` | Not set | Registry that images built here are pushed to when another target runs them |
| `emulated_platforms` | `[]` | Extra platforms this host runs through emulation, for example `["linux/arm64"]` |
| `gpus` | `false` | The host has GPUs for components that ask for them |
| `allowed_devices`, `allowed_capabilities` | `[]` | Host devices and extra Linux capabilities that components may use |
| `host_alias` | `true` | Containers reach the computer that runs Docker as `host.docker.internal` (added on Linux Docker Engine 20.10 and later) |

| Kubernetes setting | Default | Meaning |
|---|---|---|
| `publish` | `node-port` | How published ports are exposed: `node-port`, `ingress`, `load-balancer`, or `port-forward` |
| `base_domain`, `ingress_class` | Not set | Ingress host names are `<component>-<environment>-<id>.<base_domain>` |
| `tls_secret` or `cluster_issuer` | Not set | HTTPS for ingress hosts: a wildcard certificate Secret, or a cert-manager ClusterIssuer |
| `storage_class` | Cluster default | Storage class of volumes |
| `network_policies` | `true` | Create network policies that isolate each environment's namespace |
| `pod_security` | `baseline` | Pod Security level of environment namespaces |
| `default_cpu`, `default_memory` | `1`, `1Gi` | Limits of containers that set none |
| `registry`, `build_target` | Not set | Where source builds for this cluster are built and pushed (clusters do not build images) |

Each Kubernetes environment gets its own namespace with a resource quota, limits, Pod Security, and network policies.

## Remote agents

A remote agent runs environments on a Docker engine or Kubernetes cluster that the server cannot (or should not)
reach directly: a lab machine, a Windows server, an arm64 host, a cluster behind a firewall, a host reserved for
untrusted workloads, or a developer's laptop. The agent connects **out** to the server over HTTPS. It never listens on
a port, and the owner of the host limits what it may do with a local policy.

### Add an agent

1. An Owner or Admin opens **Settings → Runtime targets and agents** and clicks **Add an agent**.
2. Enter a **Target name** (for example `qa-docker-01`), choose **Docker host** or **Kubernetes cluster**, and click
   **Create join token**.
3. TestCloudlet shows the join token (`tcj_...`) and the commands. The token works once and expires after 24 hours. It
   is shown only now.
4. On the agent's computer, install TestCloudlet (`pip install testcloudlet`; for Kubernetes agents
   `pip install "testcloudlet[kubernetes]"`) and start the agent once with the token:

   ```bash
   export TESTCLOUDLET_JOIN_TOKEN=tcj_...
   testcloudlet agent --server https://testcloudlet.example.com
   ```

   The agent prints `Joined as agt_...`, stores its own credential in `agent.json` (readable only by its user), and
   appears as a new runtime target. Later starts need no token.

5. Keep the agent running as a service (see below).

**API:** `POST /api/v1/agents/join-tokens` with `{"target_name": "qa-docker-01", "target_type": "docker"}`.

The **Agents** list shows each agent's **Status**, **Target**, **Version**, and when it was **Last seen**. An agent
that misses its heartbeats for 60 seconds is offline: its target becomes unavailable and waiting operations pause, but
its environments keep running. To remove an agent, click **Revoke**: its credential stops working immediately. Then
stop the service and delete the agent's state folder on the host.

### The agent's local policy

The policy file is written by the owner of the agent's host. The server cannot change it: a task that breaks it fails
with `TC-AGT-403`, and nothing changes on the host. Start the agent with `--policy agent-policy.yaml`. The file
`deploy/agent/agent-policy.yaml` in the TestCloudlet repository is a documented starting point.

| Field | Default | Meaning |
|---|---|---|
| `runtime` | `docker` | `docker` or `kubernetes` |
| `allowed_registries` | `[]` (any) | Registries or repository prefixes that images may come from |
| `allowed_context_folders` | `[]` (none) | Folders of this host that may be used as build contexts |
| `max_environments` | No limit | Most environments this agent runs at the same time |
| `max_cpu`, `max_memory` | No limit | Most CPU and memory one component or job may ask for |
| `allow_builds` | `true` | Whether this agent builds images |
| `allow_exec` | `true` | Whether commands may run in containers (database consoles, data loading, snapshots, and initialization steps need it) |
| `port_range` | No limit | Host ports that published ports may use, for example `20000-29999` |
| `public_host` | Not set | The name other computers use to reach this host's published ports. When set, published ports listen on every interface instead of `127.0.0.1` only. |
| `allowed_capabilities`, `allowed_devices` | `[]` | Extra Linux capabilities and host devices that containers may use |
| `allow_image_import` | Allowed unless `allowed_registries` limits images | Whether image archives sent by the server may be loaded |
| `trusted_builders` | `[]` | Buildpack builder images this host trusts |

Unknown fields are refused, so a typing error never turns off a limit. Restart the agent after you change the policy.

### Run the agent as a service

- **Linux (systemd):** `deploy/agent/testcloudlet-agent.service` runs the agent as an unprivileged user with a
  hardened sandbox. Put the server URL and the join token in `/etc/testcloudlet/agent.env`, enable the service, and
  empty the token after the first start. `journalctl -u testcloudlet-agent -f` shows its log.
- **Windows:** `deploy/agent/install-windows-service.ps1` installs the agent as the Windows service
  `testcloudlet-agent` (with WinSW). Run it in an elevated PowerShell:
  `.\install-windows-service.ps1 -Server https://testcloudlet.example.com -JoinToken tcj_...`. It removes the join
  token after the agent joined. Logs are in `%ProgramData%\TestCloudlet\agent\logs`.
- **Container:** `deploy/agent/docker-compose.yml` runs the agent image `ghcr.io/testcloudlet/testcloudlet-agent`
  next to the host's Docker engine. Keep its volume: it holds the agent's identity.
- **Kubernetes agents** use a kubeconfig whose account may manage environment namespaces.
  `deploy/kubernetes/runtime-rbac.yaml` creates that account. Set `runtime: kubernetes` in the policy and pass the
  kubeconfig with `--kubeconfig`.

The agent guide (`docs/agents.md`) has every option and step.

## Secrets

Secrets are credentials that definitions use: registry passwords, API keys, Git tokens. Open **Settings → Secrets**.

![Secrets: names, scopes, and versions, never values.](images/light-settings-secrets.png)

- Secret values are write-only. They are encrypted (AES-256-GCM), masked everywhere, never exported, and never
  returned by the API, not even to you.
- Definitions refer to secrets as `${secret.NAME}`. TestCloudlet looks for the name in the environment's secrets
  first, then the project's, then the workspace's.
- Names use letters, digits, `_`, `.`, and `-`, start with a letter or `_`, and have at most 128 characters.

**Create a secret:**

1. Click **New secret**.
2. Enter the **Name**, and choose the **Scope**: **Workspace**, **Project**, or **Environment** (and which one).
3. Choose where it is **Stored**: **Encrypted in TestCloudlet** (enter the **Value**), a **HashiCorp Vault
   reference**, or an **Environment variable of the server** (enter the **Reference**).
4. Optionally add a **Description**, and click **Create secret**.

**Rotate a secret:** click the edit icon (**Set a new value**), enter the new value, and click **Save new version**.
Running environments get the new value when they restart or when a revision is applied.

**Delete a secret:** click the delete icon. Definitions that reference it fail validation (`TC-REF-004`) until a
secret with that name exists again.

The list also shows:

- **Generated** secrets: the passwords TestCloudlet generated for each environment's services;
- **Managed by TestCloudlet** secrets: credentials TestCloudlet keeps for integrations, AI connections, and runtime
  targets. Environments can never reference them. Names that start with `integration-` or `target-`, and names like
  `AI_..._CREDENTIAL`, are reserved for them.

Who manages what: Owners and Admins manage workspace secrets. Project and environment secrets follow project
permissions: QA Engineers manage them, and Developers manage those of their own environments.

**Vault and server variables** are off unless the operator allows them in the installation settings
(`TESTCLOUDLET_SECRET_VAULT_PREFIXES` for Vault paths such as `kv/qa`, and `TESTCLOUDLET_SECRET_ENV_ALLOWLIST` for
server variable names). Only Owners and Admins create such references. A Vault reference looks like
`vault://kv/payments#api_key` and is read when the environment is deployed.

**CLI:**

```bash
testcloudlet secret set PAYMENT_API_KEY --from-env PAYMENT_API_KEY   # value from a variable
testcloudlet secret set GIT_TOKEN --scope project --scope-id prj_01M8CDF2...
testcloudlet secret list            # names, scopes, and versions; never values
testcloudlet secret delete OLD_TOKEN
```

## Policies and quotas

Open **Settings → Policies and quotas**. Only Owners and Admins change policies; other members can read them.

![Policies and quotas.](images/light-settings-policies.png)

| Group | Setting | Meaning |
|---|---|---|
| Time to live | **Default time to live** | The TTL of new environments, for example `8h` |
| | **Maximum time to live** | The longest TTL and extension, for example `7d` |
| | **Days to keep expired environments** | Expired environments are deleted after this many days |
| | **Roles that may create environments without expiration** | By default Owners and Admins |
| Quotas and limits | **Running environments (workspace)** | The most environments that run at the same time |
| | **Largest upload (MB)** | Lower than the server's limit, if you want |
| | **Artifact storage quota (GB)** | The most storage the workspace's uploads and snapshots may use |
| Data | **Allowed import hosts**, **Blocked import hosts** | Where live database copies may come from |
| | **Snapshot retention (days)** | How long snapshots are kept (30 by default) |
| Sharing and network | **Maximum share link lifetime (days)** | 90 by default |
| | **Allow requests to private network addresses** | Lets webhooks, downloads, and connectivity checks reach private network ranges. Cloud metadata and link-local addresses are always blocked. |
| | **External dependencies must be reachable** | Validation fails (instead of warning) when an external URL cannot be reached from the target |

Click **Save policies**. The bottom of the page shows the bug report evidence limits.

### Image scanning

TestCloudlet can scan every image an environment pulls or builds for known vulnerabilities, before its components
start. Trivy or Grype runs on the host of each runtime target, and the results appear on the environment's
[Image scans tab](#image-scans-tab). Owners and Admins set it up in the **Image scanning** card of
**Settings → Policies and quotas**.

![The image scanning policy: block mode, exceptions with a reason and a last day, and a row that still needs fixing.](images/light-settings-policies-scan-exceptions.png)

| Setting | Meaning |
|---|---|
| **Mode** | **Off** (the default): images are not scanned when environments start, but people who may operate an environment can still scan it by hand. **Report**: every image is scanned before its components start and the findings are shown; nothing is stopped. **Block**: findings at or above the chosen severity stop the start unless an exception accepts them, and so does a scan that fails. |
| **Block findings rated** | **Critical** (the default), **High or critical**, **Medium or higher**, or **Low or higher**. Used in block mode. Findings without a rating never block. |
| **Scanner** | **Trivy** (the default) or **Grype**. The installation decides which version of the scanner runs. |
| **Ignore findings without a fix** | Vulnerabilities that no version fixes yet are not reported and never block. |
| **Exceptions** | Up to 500 accepted vulnerabilities, each with its ID (for example `CVE-2024-1234` or `GHSA-xxxx-xxxx-xxxx`), a **Reason** (why it is acceptable, and who decided it), and an optional **Last day**. |

An exception stops a finding from blocking starts until its last day; leave the last day empty for no end. After the
last day, the exception's status shows **Expired**, and the finding blocks again. Findings with an exception stay
visible in the scan results, with the reason. Click **Add exception** to add a row and the bin icon to remove one,
then click **Save policies**; rows marked in red must be fixed first. Changes are recorded in the audit log.

## Integrations

Open **Settings → Integrations** and click **Connect**. Credentials are stored as workspace secrets.

![Integrations: an issue tracker and a webhook.](images/light-settings-integrations.png)

| Type | Fields |
|---|---|
| **Jira** | **Jira URL**, **Deployment** (**Jira Cloud**, or **Jira Server or Data Center**), **Project key** (for example `PAY`), **Issue type**, **User (email, for Jira Cloud)**, **API token** |
| **GitHub** | **Repository** (`owner/name`), **API URL** (change it for GitHub Enterprise Server), **Access token** (a fine-grained token with read and write access to issues) |
| **GitLab** | **Project path or ID**, **GitLab URL**, **Access token** (with the `api` scope) |
| **Azure DevOps** | **Organization**, **Project**, **Work item type**, **Area path (optional)**, **Server URL**, **API version**, **Personal access token** (Work Items read and write) |
| **Webhook** | **URL**, **Description (optional)**, **Signing secret** (generated when empty), **Events** |

For trackers you can also set:

- **Incoming webhook secret (optional)**: lets the tracker tell TestCloudlet when an issue changes, so the bug's status
  follows without polling. The card then shows the **Incoming webhook URL for status updates** to configure in the
  tracker.
- **Labels on created issues**, and for Jira, **Set the Jira priority from the bug priority**.
- **Status mapping (optional)**: when an issue reaches a tracker status, the bug moves to the status you choose.
  Without a mapping, closed issues mark the bug as fixed.

On each card, **Test the connection** (or **Send a test** for webhooks) checks it, the switch turns it on or off, and
the icons edit or remove it.

### Webhooks

A webhook sends a signed HTTP `POST` to your URL when something happens. The events are `bug.created`, `bug.updated`,
`bug.status_changed`, `bug.commented`, `bug.shared`, `bug.deleted`, `bug.tracker_linked`, `share.created`,
`share.revoked`, `share.claimed`, `package.exported`, `package.imported`, `package.recreated`, and
`ai.suggestion.accepted`.

The body is JSON: `{"id": "whd_...", "event": "bug.status_changed", "created_at": "...", "workspace_id": "wsp_...",
"data": {...}}`. The headers `X-TestCloudlet-Event`, `X-TestCloudlet-Delivery`, and `X-TestCloudlet-Timestamp` describe
the delivery, and `X-TestCloudlet-Signature: sha256=<hex>` is the HMAC-SHA256 of `"<timestamp>.<body>"` with the
signing secret. Your endpoint checks the signature and rejects old timestamps. Copy the signing secret when you create
the webhook: it is shown only once.

A delivery that fails with a network error, a timeout, or HTTP 408, 425, 429, or 5xx is retried after 1 minute, 5
minutes, 30 minutes, 2 hours, and 6 hours. Click **Deliveries** to see recent deliveries with their status, attempts,
and response, and **Send again** to retry one now.

## Email notifications

TestCloudlet sends invitations and notification emails when the installation has an SMTP server. Without one,
invitations and notifications appear in the web interface, and invitation links can be copied. Installation
administrators set these variables:

| Variable | Default | Meaning |
|---|---|---|
| `TESTCLOUDLET_SMTP_HOST` | Not set | SMTP server |
| `TESTCLOUDLET_SMTP_PORT` | `587` | SMTP port |
| `TESTCLOUDLET_SMTP_USERNAME`, `TESTCLOUDLET_SMTP_PASSWORD` | Not set | SMTP account (sign-in happens when both are set) |
| `TESTCLOUDLET_SMTP_FROM` | `TestCloudlet <noreply@localhost>` | Sender address |
| `TESTCLOUDLET_SMTP_STARTTLS` | `true` | Upgrade the connection with STARTTLS |

`TESTCLOUDLET_PUBLIC_URL` must be the address people use, because links in emails point to it.

## Single sign-on

TestCloudlet supports single sign-on with OpenID Connect, for example with Microsoft Entra ID or Keycloak.
Installation administrators register `<public URL>/api/v1/auth/oidc/callback` as the redirect URI with the identity
provider and set:

| Variable | Meaning |
|---|---|
| `TESTCLOUDLET_OIDC_ISSUER` | The issuer URL |
| `TESTCLOUDLET_OIDC_CLIENT_ID`, `TESTCLOUDLET_OIDC_CLIENT_SECRET` | The client registration (leave the secret empty for public clients) |
| `TESTCLOUDLET_OIDC_DEFAULT_ROLE` | Role of accounts created at their first sign-in without an invitation (default `developer`) |
| `TESTCLOUDLET_OIDC_ALLOWED_DOMAINS` | Email domains that may sign in; empty means only invited people |

The sign-in page then shows **Sign in with single sign-on**. Email addresses the provider did not mark as verified
never link an existing account or match an invitation.

## Trial and licenses

A TestCloudlet installation is always in one of three states:

| | Trial (30 days) | Licensed | Free edition |
|---|---|---|---|
| Environments, catalog, templates, data, logs, bug reports, packages, CLI, MCP, AI assistance, image scanning, `env connect` | Yes | Yes | Yes |
| People | Unlimited | The licensed number (seats) | One: the first installation administrator |
| Sharing and share links, remote agents, Kubernetes, environments on several targets | Yes | Yes | Paused |
| Single sign-on, audit log viewer, sanitization profiles, reservations, issue trackers and webhooks | Yes | Yes | Paused |

- **Trial:** starts on the first start of a new installation and lasts 30 days, with every feature and no limit on
  people.
- **Licensed:** after you install a license file from your vendor. Everything is included for the licensed number of
  people until the expiry date, and for 14 more days of grace.
- **Free edition:** when the trial or a license has ended. Only the first installation administrator can sign in;
  other people see a message that a license is needed. Paused features cannot be used, but nothing is deleted and
  nothing is stopped: environments on Kubernetes, or spread over several targets, can still be stopped and deleted.

### The License page

Open **Settings → License**. The page shows the state, the date the trial or license ends, the number of people
allowed, the **installation code**, what a license includes, and the buttons to request and install a license.

![Settings → License during the trial: days left, the installation code, and the buttons to get a license.](images/license-trial.png)

Installation administrators also see a banner on every page when the trial ends within 7 days, while the free edition
is active, and during a license's grace period, and receive notifications: 7, 3, and 1 days before the trial ends; 30,
7, and 1 days before a license ends; and when the grace period or the free edition starts.

![The banner an installation administrator sees when the trial is about to end.](images/license-banner.png)

### The installation code

A license is made for one **installation code**, for example `TC-7Q2M-K9XD-4HRB-Z6PA`. The code identifies the
computer or cluster TestCloudlet runs on, not the program:

| Where TestCloudlet runs | The code comes from |
|---|---|
| Kubernetes (the Helm chart) | The cluster; every replica shares the code |
| Docker Compose with access to the Docker host | The Docker host |
| An installer or `testcloudlet server` on Windows, macOS, or Linux | The computer |
| Anything else | The installation's database |

Only a short hash is shown; nothing about the computer leaves it. This has three consequences:

- **Reinstalling or upgrading** on the same computer or cluster keeps the same code. An installed license keeps
  working, and a new trial does not start (the trial's start is also recorded outside TestCloudlet's own folders).
- **Moving to another computer or cluster** gives a new code: ask your vendor to reissue your license for it.
- **Setting the system clock back** does not extend a trial or a license. TestCloudlet keeps counting from the latest
  time it has seen and says so on the License page.

On Kubernetes, the Helm chart grants the two permissions licensing needs: reading the cluster's `kube-system`
namespace object, and keeping one ConfigMap named `testcloudlet-installation-state` in TestCloudlet's own namespace. If
you turn them off (`rbac.licensing: false`), the code comes from the database, and reinstalling with a new database
starts a new trial.

### Get and install a license

1. Open **Settings → License** and click **Copy the license request**, or **Email it to ...** when your vendor has
   set an address. The request contains the installation code, the version, the number of active people, and the
   current state; nothing about your environments or data.
2. Send the request to your vendor. You receive a license file, for example `customer.tclic`.
3. Under **Install a license**, paste the text or click **Choose a license file**, then click **Install license**.
   Only installation administrators can install licenses.

From the command line:

```bash
testcloudlet license request > request.txt     # the text to send
testcloudlet license install customer.tclic    # install the file you received
testcloudlet license show                      # the state and the installation code
testcloudlet license code --local              # on the server itself, also when it is not running
```

On a server installed with an installer, run `license code --local` the way
[Backups and restore](#backups-and-restore) describes: as administrator on Windows, and as the service's account on
Linux and macOS.

A license made for another installation is refused with a message that shows both codes. A changed or damaged file
is refused too.

![The free edition after the trial: team features are paused until a license is installed.](images/license-free.png)

### Seats

A license allows a number of people (seats), or unlimited people. When every seat is in use, inviting or adding
another person is refused (`TC-LICENSE-SEATS`). Deactivate an account you no longer need, or ask your vendor for a
license with more seats; a new license replaces the old one when you install it.

### When a license expires

For 14 days after the expiry date everything keeps working, with a warning on the License page and a banner for
installation administrators. After that, the installation runs the free edition until a new license is installed. The
moment you install it, everything is back, including the accounts and features that were paused.

Vendors create license files with a separate tool that is not part of TestCloudlet.

## Usage

- The dashboard shows the CPU and memory in use by ready components.
- **Settings → AI assistance → Usage this month** shows the AI tokens used.
- The REST API `GET /api/v1/usage` reports the workspace's environments, operations this month, storage, members, and
  agents.

## Audit log

The audit log records security-relevant actions: who did what, through which channel (web, CLI, API, MCP, or agent),
and from which address. Open **Settings → Audit log** (Owners and Admins).

![The audit log.](images/light-settings-audit.png)

- Filter by **Area** (for example **Sign-ins and sessions**, **Credential reveals**, **Secrets**, **Sharing**, or
  **Database console**) and by **Person**.
- Select a row to see its details. Details are always redacted.
- Click **Export CSV** to download the log.

Recorded actions include sign-ins and failed sign-ins, token and secret changes, credential reveals, member and role
changes, target and agent changes, shares and package exports, snapshot changes, database console queries, downloads,
connections forwarded with `env connect` (`environment.connected`), starts stopped by image scanning
(`environment.start_blocked`), AI requests, and every operation.

**REST API:** `GET /api/v1/audit` and `GET /api/v1/audit/export` (CSV).

## Backups and restore

Back up three things for any installation:

1. the **database** (the SQLite file, or the PostgreSQL database);
2. the **artifact store** (uploads, snapshots, archived logs, test results);
3. the **master key** (`master.key` in the data folder, or the value of `TESTCLOUDLET_MASTER_KEY`). Without it, stored
   secrets cannot be decrypted. Keep it apart from the database backups.

**Local installations** (the server may keep running):

```bash
testcloudlet admin backup ~/backups/testcloudlet-2026-11-27.zip --with-artifacts
```

The ZIP file contains a consistent copy of the database, the master key when it is kept in a file, and (with
`--with-artifacts`) the stored files. A backup with the master key gives access to every secret: store it like a
password. To restore, stop TestCloudlet first:

```bash
# into an empty data folder:
testcloudlet admin restore ~/backups/testcloudlet-2026-11-27.zip
# replacing an existing installation:
testcloudlet admin restore ~/backups/testcloudlet-2026-11-27.zip --force
```

A backup made by a newer release cannot be restored by an older one.

**Installations with a service** (the installers): run the administration commands as the account that TestCloudlet's
service runs as, so that every file they create belongs to it. On Linux and macOS, TestCloudlet refuses to run them
as root and shows the right command instead.

| Installation | Run the commands | Put backup files |
|---|---|---|
| Windows | In a terminal that runs as administrator | Anywhere an administrator can write |
| Linux | `sudo -H -u testcloudlet testcloudlet admin ...` | In a folder the `testcloudlet` account can write, for example `/var/lib/testcloudlet/backups` |
| macOS, team server | `sudo -H -u _testcloudlet testcloudlet admin ...` | In a folder the `_testcloudlet` account can write |
| macOS, for you | As yourself, without `sudo` | Anywhere you can write |

```bash
sudo -u testcloudlet mkdir -p /var/lib/testcloudlet/backups
sudo -H -u testcloudlet testcloudlet admin backup --with-artifacts \
  /var/lib/testcloudlet/backups/testcloudlet-2026-11-27.zip
```

Copy the backup to another computer. To restore, stop the service first (`sudo systemctl stop testcloudlet` on Linux,
`testcloudlet service stop` on Windows), run `admin restore ... --force` the same way, and start the service again.
The operations guide (`docs/operations.md`) has the exact steps for every system.

**Docker Compose:** back up the PostgreSQL database with `pg_dump` (in the `postgres` container), the `data` volume,
and the `.env` file (it holds the master key and the database password). **Kubernetes:** back up the database with
your provider's backups or `pg_dump`, the artifacts with S3 versioning or volume snapshots, and keep a copy of the
master key in your secret manager. The operations guide (`docs/operations.md`) has the exact commands.

## Upgrades

Read the release notes (`CHANGELOG.md`) first and make a backup. Database migrations only go forward: to go back,
restore the backup.

| Installation | Upgrade |
|---|---|
| Windows installer | Open the installer of the new version; the settings and the data stay. Migrations run when the service starts. |
| Linux packages, `install.sh` | Install the new package (`sudo apt install ./testcloudlet_<version>-1_amd64.deb` or `sudo dnf install ./testcloudlet-<version>-1.x86_64.rpm`), or run `install.sh` again |
| macOS package | Install the new package; the settings and the data stay |
| Python package | `pip install --upgrade testcloudlet` (or `uv tool upgrade testcloudlet`), then start `testcloudlet server`. Migrations run on start. |
| Docker Compose | Set `TC_VERSION` in `.env`, then `docker compose pull && docker compose up -d` |
| Kubernetes | `helm upgrade` with the new chart version: a migration job runs first, then the pods roll |
| Agents | Upgrade them after the server. An agent with another protocol major version is refused with upgrade instructions. |

Upgrades within a minor version (for example 1.0.0 to 1.0.3) need no downtime. `testcloudlet admin migrate --check`
reports pending migrations.

## Master key rotation

`testcloudlet admin rotate-master-key` re-encrypts every data key with a new master key; secret values are not
touched. Stop every TestCloudlet process first (agents may keep running).

- **Key in a file (local installations):** run `testcloudlet admin rotate-master-key --yes`. The new key replaces
  `master.key`. Make a new backup afterwards.
- **Key in `TESTCLOUDLET_MASTER_KEY`:** run `testcloudlet admin rotate-master-key --new-key-file ./new-master.key
  --yes` with the current key set, put the new key into `TESTCLOUDLET_MASTER_KEY` for every process, start
  TestCloudlet, and delete the file.

If a rotation stops half-way, the next start finishes it. A process started with a different key refuses to start
("The master key does not match this database") instead of producing unreadable secrets.

## Monitoring

| Endpoint | Meaning |
|---|---|
| `GET /healthz` | The process answers. For liveness checks. |
| `GET /readyz` | The process can reach its database. For readiness checks and load balancers. |
| `GET /metrics` | Prometheus metrics: environments by state, operations by type and status, and the operation queue depth. Open to the server itself, to `TESTCLOUDLET_METRICS_NETWORKS`, or with the bearer token `TESTCLOUDLET_METRICS_TOKEN`. |

Useful alerts: the operation queue stays above 20 for 10 minutes (too few workers, or a runtime cannot be reached);
many failed operations in an hour; `/readyz` fails for 2 minutes; environments stay degraded for 30 minutes.

Logs go to standard output; set `TESTCLOUDLET_LOG_JSON=true` for one JSON object per line. Secrets are redacted before
anything is logged.

## Retention

TestCloudlet cleans up automatically:

| What | When |
|---|---|
| Environments with a time to live | When they expire (after warnings to their owner); expired environments after the days set in the policy |
| Unfinished uploads | After 24 hours |
| Snapshots | After their expiry date, unless pinned |
| Safety copies of sanitizations | After one day |
| Uploaded files that nothing uses | After 90 days |
| Stored content that nothing refers to | 7 days after the last reference disappears |
| Idempotency keys | After 24 hours |
| Runtime resources of deleted or unknown environments | After 10 minutes, by the reconciler |

# Security and privacy in practice

TestCloudlet is designed so that secrets and private data do not leak by accident. This chapter explains what that
means for your daily work.

## What is never shown

- **Secret values** are write-only. The web interface, the API, the CLI, and the MCP server never return them. The
  Variables tab shows them masked (`••••••`).
- **Generated passwords** of an environment's services are revealed only on request, with **Reveal** or `testcloudlet
  env credentials`, and only to people who may reveal credentials. Every reveal is recorded in the audit log. Values
  that come from stored secrets stay hidden even then.
- **Exports, templates, packages, and bug reports** never contain secret values or generated passwords. They keep
  references such as `${secret.PAYMENT_API_KEY}`.
- **Sharing** never shares secret values. Recipients provide their own secrets; the pre-flight check lists which ones.

## Redaction

The redactor replaces sensitive text with `••••••` before anything is stored or shown. It removes:

- every known secret value of the environment: resolved secrets, generated passwords, and values that contain them
  (such as connection URLs), also in URL-encoded and base64 form;
- common credential patterns: private keys, `Authorization` headers, passwords inside URLs, AWS access keys, and JSON
  Web Tokens.

It applies to logs, operation output, error messages, bug report evidence, attachments that are text, packages,
exports, API responses, CLI output, and MCP output. HAR files lose their cookies and authorization headers when you
attach them.

> **Warning:** The redactor only knows values it can recognize. Do not paste real passwords or personal data into
> descriptions, comments, or plain variables. Use secrets for credentials.

## Data access rules

- Data loaded by an operation is checked against the person who asks for it. Restoring a snapshot needs the right to
  take snapshots of its environment, or a level-3 share of sanitized, synthetic, or approved data (`TC-DATA-ACCESS`).
- Copying a live database needs the permission `data.import`, and the workspace policy can block source hosts.
- Definitions can use only files you may read: your own uploads, or every file with the workspace-wide right.
- Unsanitized snapshots are shared only after an Admin approves them with a reason.
- The database console is read-only by default; write mode needs `env.data.write`, a confirmation, and is audited.
- Live access (level 4) never includes commands, credentials, the database console, or deleting.

## Network exposure

- A local installation listens on `127.0.0.1` only, and published ports of its environments too.
- The server checks the host name of every request, which protects local installations from malicious web pages.
- Team installations use HTTPS, and the first account needs a one-time setup code.
- Each environment has its own network (Docker) or namespace (Kubernetes). Components of different environments cannot
  see each other.
- `network.egress: deny` in a definition keeps an environment off the internet; `allowlist` (Kubernetes) allows only
  the hosts in `egress_allow`.

## Accounts and tokens

- Passwords have at least 12 characters. They are stored as Argon2id hashes.
- Web sessions end after 12 hours without activity, or after 7 days.
- After 10 failed sign-ins the account pauses for 5 minutes. Sign-in never reveals which accounts exist.
- Personal access tokens have scopes (`read`, `write`, `admin`), expire after at most one year, are shown once, and
  are stored as hashes.

## Containers, agents, and assistants

- Containers are not a complete security boundary against hostile code. Run untrusted workloads on dedicated hosts or
  agents.
- Containers never run privileged; they get only a safe set of Linux capabilities unless the target's administrator
  allows more.
- Image scanning checks every image for known vulnerabilities before it runs, and can stop images with critical
  findings. See [Image scanning](#image-scanning).
- Remote agents connect out over HTTPS only, and the host owner's local policy limits what they may do.
- AI assistance receives only redacted data, never secret values or database rows, and it only suggests.
- The MCP server acts with your token, and every change needs your confirmation in your MCP client.

## Good habits

1. Store credentials as secrets, never as plain variables. Accept the wizard's **Store as secret** offer.
2. Share at the lowest level that does the job. Use level 1 or 2 when the developer does not need your data.
3. Sanitize snapshots before you share them.
4. Give each pipeline and each AI assistant its own token, with the smallest scope and an expiry date.
5. Reveal credentials only on your own environments or copies, and hide them again when you are done.
6. Delete environments you no longer need, and keep time to live short.

# Troubleshooting and FAQ

## Common problems

### Signing in and the server

| Problem | Cause and solution |
|---|---|
| The browser shows `TC-HOST: The host "..." is not allowed` | You opened TestCloudlet with an address the server does not accept. Use the official address. Administrators set `TESTCLOUDLET_PUBLIC_URL` to the address people use, or add the name to `TESTCLOUDLET_ALLOWED_HOSTS`. |
| The setup code is wrong (`TC-SETUP-CODE`) | Without `TESTCLOUDLET_SETUP_CODE`, each server process makes its own code: a server started by hand prints it, and a service writes in its log where the code is (its configuration file, or `setup-code.txt` in its data folder). Use the code of the server you reach, set the variable, or create the first account with `testcloudlet admin setup`. |
| "Too many sign-in attempts" | Wait a minute and try again. After 10 failed attempts the account pauses for 5 minutes. |
| "Your session ended" | Sessions end after 12 hours without activity, or after 7 days. Sign in again. |
| "TestCloudlet is not reachable" | The server is stopped, or your network cannot reach it. Start `testcloudlet server`, or ask your administrator. |
| Pages do not update by themselves; the sidebar shows **Reconnecting** | A proxy blocks streaming connections. Pages still refresh every 15 seconds. Turn off **Live updates** in your profile, or ask the administrator to turn off response buffering for `/api/` in the proxy. |
| The invitation link does not work | Invitations expire after 7 days and can be used once. Ask for a new invitation. |

### Creating and running environments

| Problem | Cause and solution |
|---|---|
| There is no **Local Docker** target | Docker was not running when TestCloudlet created the first account. Start Docker; an installation administrator can add the target in **Settings → Runtime targets and agents**. To try TestCloudlet without Docker, start the server with `--simulator`. |
| "Runtime not available" (`TC-RT-001`, `TC-RTE-UNAVAILABLE`) | Docker is not running, the agent is offline, or the cluster cannot be reached. Start Docker or check the agent and the cluster, then click **Retry**. |
| "Not allowed by the runtime" (`TC-RTE-PERMISSION`) | TestCloudlet may not use the Docker engine. Add the account that runs TestCloudlet to the group that owns the Docker socket (for example `docker`). |
| "Another operation is running on this environment" (`TC-OPS-001`) | Only one changing operation runs per environment. Wait for it on the **Operations** page, or cancel it. |
| "... is not possible while the environment is ..." (`TC-OPS-002`) | The action does not fit the current state, for example starting an environment that is being deleted. |
| "The environment is reserved" (`TC-OPS-003`) | Someone reserved it. Wait until the reservation ends, or ask an Admin. |
| "An environment named ... already exists" (`TC-ENV-EXISTS`) | Names are unique within a project. Choose another name. |
| The environment stays in **Creating** for a long time | Open the operation page (**Show progress**) to see the current step. Large images and builds take time. A step that waits for a worker or an offline agent continues when it is back. |
| "Out of memory" (exit code 137) | Raise the **Memory limit** of the component in its advanced options. |
| "The component is not listening on the expected port" | The application listens on another port, or only on `127.0.0.1`. Fix the container port, or make the application listen on `0.0.0.0`. |
| "Image not found" or "Registry sign-in failed" | Check the image name and tag. For a private registry, add **Registry credentials** (a secret). |
| "Vulnerable image blocked" (`TC-IMG-001`) | An image has known vulnerabilities at or above the severity your workspace blocks. Open the **Image scans** tab, update the base image or the packages, or ask an Owner or Admin for exceptions, then click **Retry**. |
| "Image scan failed" (`TC-IMG-002`) | The scanner could not finish, for example because the target cannot download the vulnerability database or the scan timed out. Check the target's internet access, or the database mirror your administrator set, then click **Retry**. In report mode this is only a warning. |
| "Port already in use" (`TC-NET-002`, `TC-RTE-PORT`) | A fixed public port is taken. Use an automatic port. |
| "The storage quota would be exceeded" (`TC-QUOTA-STORAGE`) | Delete old snapshots and uploads, or ask an Admin to raise the quota. |
| An upload fails with `TC-TOO-LARGE` | The file is larger than the upload limit, or a proxy in front of TestCloudlet limits request bodies. Administrators allow at least 70 MB in the proxy. |
| Requests fail with `TC-RATE-LIMIT` (HTTP 429) | Too many requests per minute from one token or address. Wait for the time in the `Retry-After` header. |

### Sharing, data, and developers

| Problem | Cause and solution |
|---|---|
| A share link says it was revoked, has expired, or was used as often as allowed | Ask the person who shared it for a new link. |
| A share link says "This link is meant for other people" | The link is limited to certain email addresses or domains. Sign in with the invited account, or ask for a new link. |
| The pre-flight check shows **Secrets you must provide** | Sharing never includes secret values. Create the listed secrets with your own values in **Settings → Secrets**, then click **Check again**. |
| "You may not use the data of the snapshot" (`TC-DATA-ACCESS`) | You need the right to snapshot its environment, or a level-3 share of sanitized, synthetic, or approved data. Ask the owner for a level-3 share or an Admin approval. |
| **Reveal** is disabled | Revealing needs `env.credentials.reveal`. You have it for your own environments and copies. Create your own copy. |
| `env connect` says the environment has no component with ports | Check the component name: `env connect` lists the components that have ports. |
| `env connect` says a component runs on a remote agent | Use the component's published port on the agent's host instead. |
| `env connect` says "Connections need a running environment" | Start the environment first. |
| `env connect` fails with `TC-CONNECT-LIMIT` | You have 32 open connections. Close some (stop other `env connect` commands or programs). |
| Containers cannot reach `http://host.docker.internal:8080` | Make your code listen on `0.0.0.0`, allow the connection in your firewall, and check that the environment runs on a Docker target on your own computer. The name is not added for Windows containers or Kubernetes. |
| A package fails verification (`TC-PKG-HASH`, `TC-PKG-SIGNATURE`) | The file was changed or damaged after export. Ask for a new export. |

### Administration

| Problem | Cause and solution |
|---|---|
| "The master key does not match this database" | The process uses another master key than the one the database was created with. Use the original `TESTCLOUDLET_MASTER_KEY`, or restore `master.key` from the backup. |
| A task on an agent fails with `TC-AGT-403` | The agent's local policy forbids it (for example an image registry, a folder, or `exec`). The owner of the agent host changes the policy and restarts the agent. |
| Validation reports `TC-SVC-006` | The component template is not approved yet. An Owner or Admin opens it in the **Component catalog** and clicks **Approve this template**. |
| An AI button is missing | AI assistance is off, the feature is off, or your role has no `ai.use`. See [AI assistance](#ai-assistance). |
| Kubernetes pods of TestCloudlet wait in `wait-for-migrations` | The migration job has not finished. Read its log with `kubectl logs job/...`; a schema from a newer release means a downgrade was attempted. |

## Error codes

Every message in TestCloudlet has a stable code that starts with `TC-`. You can search for it in this guide or give
it to your administrator. These are the codes users meet most often.

| Code | Meaning |
|---|---|
| `TC-AUTH-401` | You are not signed in, or the access token is invalid, expired, or revoked. |
| `TC-AUTH-403` | You do not have the permission for this action. |
| `TC-AUTH-SCOPE` | The access token can only read. Create a token with the `write` scope. |
| `TC-CSRF` | A browser request lacked its security token. Reload the page. |
| `TC-HOST` | The address you used is not allowed by the server. |
| `TC-SETUP-CODE` | The setup code for the first account is wrong. |
| `TC-NOT-FOUND` | The item does not exist, or it belongs to another workspace. |
| `TC-CONFLICT` | The item changed in the meantime, or a name is taken. Reload and try again. |
| `TC-IDEMPOTENCY` | An idempotency key was reused for a different request. |
| `TC-RATE-LIMIT` | Too many requests. Wait and try again. |
| `TC-TOO-LARGE` | The request or file is too large. |
| `TC-LICENSE` | The feature needs a license (the installation runs the free edition). See [Trial and licenses](#trial-and-licenses). |
| `TC-LICENSE-SEATS` | Every seat of the license is in use. See [Seats](#seats). |
| `TC-VALIDATION`, `TC-INPUT` | The request or the definition is not valid. The message lists every problem. |
| `TC-UNAVAILABLE`, `TC-TIMEOUT` | A runtime, a provider, or the server is not available, or did not answer in time. |
| `TC-INTERNAL` | An unexpected error. Give the `request_id` to your administrator. |
| `TC-OPS-001` | Another operation is running on this environment. |
| `TC-OPS-002` | The action is not possible in the environment's current state. |
| `TC-OPS-003` | The environment is reserved by someone else. |
| `TC-ENV-EXISTS`, `TC-PROJECT-EXISTS` | The name is taken. |
| `TC-DATA-ACCESS` | You may not use the data of this snapshot. |
| `TC-QUOTA-STORAGE` | The workspace's storage quota would be exceeded. |
| `TC-CONNECT-LIMIT` | You have too many open `env connect` connections. |
| `TC-AGT-403` | The agent's local policy refused the task. |
| `TC-IMG-001` | An image with known vulnerabilities was stopped by the workspace's image scanning policy. See [Image scans tab](#image-scans-tab). |
| `TC-IMG-002` | An image could not be scanned while the workspace blocks vulnerable images. |
| `TC-SHARE-REVOKED`, `TC-SHARE-EXPIRED`, `TC-SHARE-EXHAUSTED`, `TC-SHARE-RESTRICTED` | The share link was revoked, has expired, was used up, or is meant for other people. |
| `TC-SHARE-LEVEL` | You may not share at this level. A share never grants more than you have. |
| `TC-PKG-HASH`, `TC-PKG-SIGNATURE` | The package was changed or its signature does not match. |
| `TC-DEF-...` | A problem in the structure of a definition (missing or unknown fields, names, durations, sizes, YAML syntax). |
| `TC-REF-...` | A reference (`${...}`) points to something that does not exist. |
| `TC-SRC-...` | A problem with an application's source or build. |
| `TC-SVC-...` | A problem with a service: unknown type, unsupported version, missing setting, or unapproved template. |
| `TC-CON-...`, `TC-DEP-...` | A problem with connections or dependencies, for example a cycle. |
| `TC-NET-...` | A problem with ports, host names, egress, or the gateway domain. |
| `TC-ENV-001` to `TC-ENV-003` | A problem with an environment variable name or value. |
| `TC-INI-...` | A problem with an initialization step. |
| `TC-DAT-...` | A problem with initial data: backup format, version, policy, or an existing database. |
| `TC-EXT-...` | A problem with an external dependency or its mock. |
| `TC-RT-...` | The runtime target cannot run something: not available, a missing capability, platform, device, or Linux capability. |
| `TC-RES-...` | Not enough resources on the target, or the workspace quota is exceeded. |
| `TC-TTL-001`, `TC-TTL-002` | The time to live is longer than allowed, or your role cannot create environments without expiration. |
| `TC-HLT-...`, `TC-RTE-...` | Explanations of failed components and runtime errors (see [When something fails](#when-something-fails)). |
| `TC-AI-001` to `TC-AI-007` | AI assistance is not available for a request (see [When AI is unavailable](#when-ai-is-unavailable)). |

The most common validation codes and their fixes are listed in [Validate a definition](#validate-a-definition).

## Frequently asked questions

**Do I need to know Docker, Kubernetes, or YAML?**
No. The wizard creates complete environments without YAML. Definition files are available when you want them, for
example in CI.

**What happens when I close the browser during creation?**
Nothing bad. Operations run on the server and continue. Open the environment or the **Operations** page later to see
the result.

**Does sharing a bug report give the developer my passwords or my data?**
No. Sharing never includes secret values. Data is shared only at level 3, and only snapshots that are sanitized,
synthetic, or approved by an Admin.

**Does a developer's copy change my environment?**
No. A copy is a new, isolated environment owned by the developer. Your environment is never changed.

**Why does the developer's copy behave differently?**
Read the pre-flight check: it lists the differences between your runtime and theirs, with their impact. Data that was
not shared and secrets with other values can also change behavior.

**How do I start a test again from a clean state?**
Click **Reset data** on the **Data** tab. It restores the data baselines taken after initialization.

**Can I keep an environment longer?**
Click **Extend** in the header, up to the workspace maximum. Reserve it in the **Settings** tab if nobody else should
change it while you test.

**What happens when an environment expires?**
By default, its components stop and it becomes **Expired**; extend it to start it again. It is deleted after the
number of days in the workspace policy. Snapshots and bug reports are kept.

**How do I connect a database tool to an environment?**
Turn on **Publish the main port to the runtime host** for the service, and reveal its credentials on the **Endpoints**
tab. Or use `testcloudlet env connect` (needs the right to run commands in the environment).

**My application runs on my computer. Can TestCloudlet give it fresh databases?**
Yes. Use infrastructure-only mode. See [Infrastructure-only mode](#infrastructure-only-mode).

**Can I try TestCloudlet without Docker?**
Yes. Start the server with `testcloudlet server --simulator --open`. Simulated environments show every screen and step,
but no containers run.

**Does TestCloudlet send data to an AI provider?**
Only when an Admin turns on AI assistance and a feature, and only redacted data that the feature needs. Secret values
and database rows are never sent.

# Reference

## Glossary

| Term | Meaning |
|---|---|
| Agent | A TestCloudlet program on another computer or next to a cluster. It runs environments there and connects out to the server over HTTPS. |
| Application | A component you test: frontend, backend, worker, scheduler, job, function, toolbox, or other service. |
| Artifact | A stored file used to recreate environments: uploads, build contexts, snapshots, packages. Artifacts are identified by their SHA-256 hash. |
| Baseline | A snapshot taken after initialization, restored by **Reset data**. |
| Blueprint | The standard definition of a project. |
| Capability | A feature a runtime target supports (for example network policies or GPUs), or that a service provides (for example `postgresql`). |
| Catalog | The list of component templates you can add as services. |
| Component | One part of an environment: an application, a service, or an external dependency. |
| Connection | A "uses" relationship that injects variables and orders startup. |
| Control plane | The TestCloudlet server: the API, the workers, and the database that coordinate everything. |
| Definition | The YAML or JSON description of an environment. |
| Environment | A running or saved instance of a project. |
| External dependency | A service outside the environment, in real, sandbox, or mock mode. |
| Gateway | An optional component that serves every web component of an environment on its own host name over HTTPS. |
| Image scan | A check of an image for known vulnerabilities, with Trivy or Grype, before its components start. |
| Infrastructure-only mode | A mode where TestCloudlet creates only dependencies for an application that runs elsewhere. |
| Installation administrator | A person who administers the whole TestCloudlet installation, above all workspaces. |
| Lock | The exact versions recorded when an environment is created: image digests, commits, template versions, ports. |
| MCP | Model Context Protocol: the standard way AI assistants use tools. |
| Mock | A local stand-in for an external service, such as WireMock or Mailpit. |
| Operation | A persisted, long-running action, made of steps. |
| Package | A signed `.tcpkg` file that carries a bug report or an environment to another workspace or installation. |
| Pre-flight check | The check that runs before a copy is created: artifacts, data, secrets, runtime, and definition. |
| Preset | A named set of variables that a connection injects. |
| Redactor | The part of TestCloudlet that removes secrets from all output. |
| Reservation | A time during which only you (and Admins) may change an environment. |
| Revision | An immutable, numbered version of a definition. |
| Runtime target | A place where environments run: Docker, Kubernetes, an agent, or the simulator. |
| Sanitization profile | Rules that replace sensitive values in data before it is shared. |
| Secret | A credential stored encrypted and used through `${secret.NAME}`. |
| Service | Infrastructure created from a catalog template, such as PostgreSQL or Redis. |
| Share | Access to one environment or bug report, for a person, a team, or a link, at a level from 1 to 4. |
| Simulator | A runtime for demos, training, and tests that creates no containers. |
| Snapshot | A stored copy of a service's data or structure. |
| TTL | Time to live: how long an environment exists before it stops or is deleted. |
| Workspace | The boundary between teams. Everything belongs to one workspace. |

## Roles and permissions

"All" means every resource of the workspace. "Own" means resources you created. "Own and team" means your own
resources and other members' environments in projects where you are a QA Engineer or higher.

| Permission | What it allows | Owner | Admin | QA Engineer | Developer | Viewer |
|---|---|---|---|---|---|---|
| `workspace.manage` | Workspace settings and policies | All | All | | | |
| `workspace.license` | The license (also needs installation administration) | All | | | | |
| `members.manage` | Invite, change roles, remove members (Admins cannot change Owners) | All | All | | | |
| `audit.read` | Read the audit log | All | All | | | |
| `targets.manage`, `agents.manage` | Runtime targets and agents | All | All | | | |
| `templates.manage` | Install and approve component templates | All | All | | | |
| `integrations.manage` | Issue trackers and webhooks | All | All | | | |
| `secrets.manage.workspace` | Workspace secrets | All | All | | | |
| `secrets.manage` | Project and environment secrets | All | All | All | Own | |
| `project.read` | See projects | All | All | All | All | All |
| `project.create` | Create projects | All | All | All | All | |
| `project.update`, `project.delete` | Change or delete projects | All | All | Own | Own | |
| `env.read`, `env.definition.read` | See environments, their status, endpoints, logs, events, and definitions | All | All | All | All | All |
| `env.create` | Create environments | All | All | All | All | |
| `env.update` | Edit and apply definitions | All | All | Own and team | Own | |
| `env.operate` | Start, stop, restart | All | All | Own and team | Own | |
| `env.delete` | Delete environments | All | All | Own | Own | |
| `env.snapshot`, `env.restore` | Take and restore snapshots, reset data | All | All | Own and team | Own | |
| `env.credentials.reveal` | Reveal generated connection credentials | All | All | Own and team | Own | |
| `env.exec` | Run commands in containers, `env connect` | All | All | Own and team | Own | |
| `env.data.read` | The database console, read-only | All | All | All | Own | |
| `env.data.write` | The database console, write mode | All | All | Own | Own | |
| `data.import` | Copy from live databases | All | All | All | | |
| `env.share` | Share environments at levels 1 to 3 | All | All | Own and team | Own | |
| `env.share.live` | Share live access (level 4) | All | All | Own | Own | |
| `env.reserve` | Reserve environments | All | All | All | Own | |
| `snapshot.approve_unsanitized` | Approve sharing unsanitized snapshots | All | All | | | |
| `bug.read` | Read bug reports | All | All | All | All | All |
| `bug.create`, `bug.comment` | Create and comment on bug reports | All | All | All | All | |
| `bug.update` | Edit bug reports | All | All | Own | Own | |
| `bug.share`, `bug.export` | Share and export bug reports | All | All | All | Own | |
| `bug.delete` | Delete bug reports | All | All | Own | | |
| `test.run` | Run test suites | All | All | Own and team | Own | |
| `artifact.upload` | Upload files | All | All | All | All | |
| `artifact.read` | Download files | All | All | All | Own uploads | |
| `ai.use` | Use AI assistance | All | All | All | All | |
| `ai.manage` | Configure AI assistance | All | All | | | |

Changing a bug's status follows the rules in [Bug status](#bug-status). Shares add permissions on single items to
people who would not otherwise have them; a share never grants more than its creator has. Active reservations block
changes by others, except Admins. Access tokens act only within their scopes: a `read` token never changes anything,
and administration needs the `admin` scope.

## Sharing levels

| Level | Name | Permissions on the environment |
|---|---|---|
| 1 | Blueprint | `env.read`, `env.definition.read`, `env.recreate` |
| 2 | Blueprint and artifacts | Level 1 and `env.artifacts.read` |
| 3 | Blueprint and test data | Level 2 and `env.snapshots.read` (sanitized, synthetic, or approved snapshots only) |
| 4 | Live access | `env.read`, `env.definition.read`, `env.live.read`, `env.logs.read`; optionally `env.operate` (**Let them operate it**) |

Sharing a bug report also grants `bug.read`, `bug.comment`, and `bug.status` on the report. Private links expire after
1 hour to 90 days (7 days by default) and can be limited to email addresses or domains, a number of claims, and a
password.

## States

**Components:**

| State | Meaning |
|---|---|
| Pending | Not started yet |
| Waiting | Waiting for a dependency to be ready |
| Pulling, Building | The image is being pulled or built |
| Scanning | The image is being scanned for known vulnerabilities |
| Starting | The container is starting |
| Running | The runtime reports it as running |
| Ready | It passes its readiness check, and its dependencies are ready |
| Unhealthy | It failed its health check three times in a row |
| Stopped, Exited | It was stopped, or its process ended |
| Failed | It could not start or crashed |
| Removed | It was removed from the environment |

**Health:** Healthy, Unhealthy, Starting, Unknown, or No check.

**Operations:** Queued (waiting for a worker), Running, Cancelling, Succeeded, Failed, Cancelled. Steps can also be
Skipped.

**Runtime targets:** Online, Offline, Unavailable, or Not checked. **Agents:** Connected, Disconnected, Revoked, or
Waiting to join.

Environment states are listed in [Environment states](#environment-states), and bug statuses in [Bug
status](#bug-status).

## Keyboard shortcuts

| Keys | Where | Action |
|---|---|---|
| **Ctrl+K** (Mac: **Cmd+K**), or **/** | Everywhere | Open the command palette (search pages, environments, projects; start a new environment) |
| **Enter** | Command palette | Open the selected item |
| **Ctrl+Enter** (Mac: **Cmd+Enter**) | Database console | Run the query |
| **Ctrl+F** | Code editors (YAML, SQL) | Search |
| **Tab** | Code editors | Indent. Press **Esc**, then **Tab**, to move to the next control. |
| **Enter** | A reproduction step in the bug report form | Add the next step |
| **Enter** | Labels, domains, and email fields | Add the typed value |
| **Enter** | A component in the architecture graph | Select the component |
| **Tab** (first press on a page) | Everywhere | Show **Skip to content** |

## CLI command summary

Every command has `--help`. The CLI reference (`docs/cli.md`) describes every option. `env` is short for
`environment`.

| Command | What it does |
|---|---|
| `server`, `api`, `worker` | Run TestCloudlet: all in one process, or the API and the workers separately |
| `agent` | Run a remote agent |
| `mcp serve` | Run the MCP server for AI assistants |
| `login`, `logout`, `whoami`, `version` | Sign in and out, show the signed-in user, show the version |
| `validate FILE` | Validate a definition file (exit code 3 on errors) |
| `import compose FILE` | Convert a Docker Compose file into a definition |
| `env list`, `env show`, `env status` | List environments; show one with its components and endpoints |
| `env create -f FILE` | Create an environment from a definition |
| `env start`, `env stop`, `env restart` | Lifecycle (`restart --component NAME` restarts one component) |
| `env apply ENV -f FILE` | Save a new revision from a file and apply it |
| `env duplicate ENV NAME`, `env clone ENV NAME` | Copy the definition into a draft, or copy with data |
| `env snapshot`, `env restore`, `env reset-data` | Snapshots, restores, and baselines |
| `env logs`, `env events` | Logs (redacted) and the timeline |
| `env endpoints` | Addresses (`--public`, `--format dotenv`) |
| `env credentials ENV COMPONENT` | Reveal a service's generated credentials (audited) |
| `env scan ENV`, `env scans ENV` | Scan the images now; show the scan results and the findings of a component |
| `env connect ENV [COMPONENT[:PORT][=LOCAL_PORT]]...` | Forward ports to your computer through the server |
| `env extend`, `env reserve`, `env release` | Time to live and reservations |
| `env export` | Export the definition (`--pin` for exact versions) |
| `env destroy ENV --yes` | Delete an environment |
| `project create`, `project list` | Projects |
| `secret set`, `secret list`, `secret delete` | Secrets (values are never shown) |
| `target list`, `target add`, `target update`, `target check` | Runtime targets |
| `template list`, `template show` | The component catalog |
| `operation show`, `operation wait`, `operation cancel` | Follow and control operations |
| `test run`, `test list`, `test show` | Test suites and their results (`--junit`) |
| `job run`, `job list` | Jobs of an environment |
| `function invoke` | Invoke a serverless function with an event or a sample event |
| `bug create`, `bug list`, `bug show` | Bug reports |
| `bug comment`, `bug status`, `bug share` | Collaborate on bug reports |
| `bug reproduce` | Recreate a bug's environment as your own copy |
| `bug export` | Export a signed reproduction package |
| `package verify`, `package import`, `package preflight`, `package recreate` | Reproduction packages |
| `admin setup`, `admin create-user`, `admin reset-password`, `admin installation-admin` | Accounts on the server |
| `admin backup`, `admin restore`, `admin migrate`, `admin rotate-master-key` | Server administration |
| `license show`, `license code`, `license request`, `license install` | The trial or license, the installation code, license requests, and installing license files |

Global options: `--server`, `--token`, `--profile`, `--output table|json|yaml`, `--non-interactive`, `--no-color`.
Exit codes are listed in [Exit codes](#exit-codes).

## Definition file quick reference

**Top level**

| Field | Meaning |
|---|---|
| `version` | Always `"1"` |
| `project` | `name` (lowercase, digits, hyphens), `display_name`, `description` |
| `environment` | `name`, `display_name`, `description`, `mode` (`full` or `infrastructure-only`), `ttl` (for example `8h`, `7d`, or `never`), `on_expire` (`stop` or `destroy`), `labels` |
| `applications` | The software you test, by name |
| `services` | Infrastructure from the catalog, by name |
| `externals` | Dependencies outside the environment, by name |
| `connections` | Who uses what |
| `initialization` | Steps that prepare the environment |
| `network` | Egress, public host, and the HTTPS gateway |
| `tests` | Test suites, by name |
| `volumes` | Volumes shared by several components, by name (`size`) |
| `schedules` | Cron schedules |
| `defaults` | `environment` (variables for every application) and `resources` |

Names of applications, services, and externals share one namespace: each name is unique and becomes the component's
host name. Durations use `s`, `m`, `h`, and `d` (for example `1h30m`); sizes use `Ki`, `Mi`, `Gi`, and `Ti` (for
example `512Mi`).

**Application**

| Field | Meaning |
|---|---|
| `kind` | `frontend`, `backend`, `worker`, `scheduler`, `job`, `function`, `toolbox`, or `service` (default) |
| `source` | Where it comes from (see below) |
| `ports` | List of `name`, `container`, `public` (a number, `auto`, or `false`), `protocol` (`http`, `https`, `tcp`, `udp`, `grpc`) |
| `readiness` | `type` (`http`, `tcp`, `grpc`, `command`, `container`, `none`), `path`, `port`, `command`, `expect_status`, `interval`, `timeout`, `start_period`, `failure_threshold`, `max_wait` |
| `environment` | Variables; they override connection variables |
| `command`, `entrypoint`, `working_dir` | Replace the image defaults |
| `requires` | Capabilities it needs, for example `postgresql` |
| `depends_on` | Components that must be ready first |
| `resources` | `cpu`, `memory`, `gpus` |
| `replicas` | Number of instances |
| `volumes`, `files` | Volumes (`name` or shared `volume`, `path`, `size`) and mounted files (`path` with `content`, `file`, or `artifact`) |
| `aliases`, `platform`, `target` | Extra host names, platform, runtime target |
| `sidecars` | Extra containers next to the application (`name`, `image`, `command`, `environment`) |
| `parameters`, `run_on_create` | For jobs: parameters (`default`, `description`), and whether to run once at creation |

**Sources**

| `type` | Fields |
|---|---|
| `docker` | `image`, `pull` (`always`, `if-not-present`, `never`), `registry_auth` |
| `git` | `repository`, `ref`, `context`, `auth` (`type`: `token`, `basic`, `ssh-key`; `secret`; `username`), `submodules`, `lfs`, and build options |
| `local` | `path` (or an uploaded `artifact`), and build options |
| `dockerfile` | `context`, `dockerfile`, `target`, `build_args` |
| `executable` | `runtime` (`java`, `node`, `python`, `dotnet`, `linux-binary`, `static`), `path`, `url` with `sha256`, or `artifact`; `args`, `start_command`, `version` |
| `external` | `url`, `health` (`path`, `expect_status`) |
| `function` | `platform` (`aws-lambda`, `azure-functions`, `gcp-functions`), `runtime`, `handler`, `code` (`path`, `repository`, `ref`, or `artifact`) |
| `helm` | `chart`, `repository`, `version`, `values`, `values_files` (Kubernetes only) |
| `manifests` | `path`, `kustomize` (Kubernetes only) |

Build options (Git and local sources): `strategy` (`auto`, `dockerfile`, `runtime`, `buildpacks`), `dockerfile`,
`target`, `build_args`, `build_secrets`, `builder`, and `runtime` (`type`, `version`, `install_command`,
`build_command`, `start_command`, `port`, `output_dir`, `server`, `system_packages`).

**Service**

| Field | Meaning |
|---|---|
| `type` | A catalog template, for example `postgresql` |
| `version` | A supported version (default: the template's default) |
| `settings` | Template settings, for example `database`; they can also be written directly under the service |
| `storage` | Size, or `{size, persistent}` |
| `expose` | `true` (or `{port: N}`) publishes the main port |
| `image` | A compatible custom image instead of the template's |
| `resources`, `environment` | Limits, and extra container variables |
| `data` | Initial data: `source` (`empty`, `dump`, `import`, `snapshot`), with `dump` (`file`, `artifact`, `url` with `sha256`; `format`; `options`), `import` (`from`, `mode`, `tables`, `where`, `limit`, `follow_references`, `sanitize`), or `snapshot` (an ID) |
| `baseline` | Keep a baseline for **Reset data** |
| `aliases`, `platform`, `target` | Extra host names, platform, runtime target |

**External dependency**

| Field | Meaning |
|---|---|
| `mode` | `real`, `sandbox`, or `mock` |
| `url` | The address (real and sandbox) |
| `type`, `connection`, `allow_writes` | For existing databases: the catalog type, `host`, `port`, `database`, `username`, `password`, `url`, and whether TestCloudlet may write to it |
| `mock` | `template` (for example `wiremock`), `version`, `settings`, `files`, `intercept_hosts`, `recording` |

**Connection**

| Field | Meaning |
|---|---|
| `from`, `to` | The application that uses, and the component it uses |
| `preset` | Which variables are injected (default: the target's default preset) |
| `prefix` | Renames the injected variables |
| `env` | Adds or overrides variables |
| `startup` | `wait-ready` (default) or `none` |
| `local_port` | Makes the target reachable on `localhost:<port>` inside the application |
| `faults` | `latency`, `jitter`, `bandwidth`, `timeout`, `down` |
| `capture` | `true` records HTTP traffic (HAR) |

**Initialization step**

| Field | Meaning |
|---|---|
| `name`, `action` | A unique name, and `sql`, `seed`, `restore`, `job`, `command`, or `http` |
| `target` | The component it runs in |
| `sql`, `seed`, `restore`, `http` | The details of the action (`file`, `artifact`, or `inline` SQL; seed `file` and `format`; snapshot ID; `url`, `method`, `headers`, `body`, `expect_status`) |
| `command`, `image`, `environment` | For `job` and `command` steps |
| `after`, `before` | What must be ready first, and what waits for the step |
| `run` | `on-create` (default) or `every-start` |
| `timeout` | Default `10m` |

**Network, tests, and schedules**

| Field | Meaning |
|---|---|
| `network.egress` | `allow` (default), `deny`, or `allowlist` with `egress_allow` |
| `network.public_host` | Host name in published URLs |
| `network.gateway` | `enabled`, `https`, `domain` (default `localhost`), `port` |
| `tests.<name>` | `runner` (`container`, `command`, `ci-trigger`), `image`, `command`, `environment`, `results` (`format: junit`, `path`), `artifacts`, `trigger`, `timeout`, `reset_data` |
| `schedules` | `name`, `cron`, and `target` with `command`, or `job`; `parameters`, `enabled` |

**References:** `${service.NAME.OUTPUT}`, `${app.NAME.host|port|internal_url|public_url|public_host|public_port}`,
`${app.NAME.port.PORT}`, `${external.NAME.url}`, `${secret.NAME}`, `${environment.name|id|short_id}`,
`${project.name}`, and `${param.NAME}` (jobs only). Write `$${` for a literal `${`.
