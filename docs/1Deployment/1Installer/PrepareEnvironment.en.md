# Installer: Prepare machine

**Prepare machine** is the Flexygo installer screen that reviews the computer before you work with Flexygo. It tells you which programs and tools are installed, what is missing and what has a newer version, and it installs or updates them from the same screen.

On the installer's main screen it is the **Prepare machine** card (*Work environment*), after **Deployment**, **Development** and **Migration**. When you open it, it checks the computer; it installs nothing until you ask it to.

<figure markdown="span">
  ![Prepare machine with the IIS deploy use: the WebSocket protocol is missing and SQL Server Management Studio has a newer version](../../docs_assets/images/CoreDeployment/installer/prepare-deploy-en.png)
  <figcaption>Prepare machine with <b>IIS deploy</b>: what is missing and what has a newer version</figcaption>
</figure>

## When to use it

- **On a new development computer**, before creating your first product with [Development mode](Development.md) and before using the [Flexygo MCP server](../../2ProductDevelopment/MCP/0Guide.md). It leaves the computer with the .NET SDK, Node.js, VS Code, SqlPackage, the Flexygo tools and the templates.
- **On a server**, before a [deployment](Deployment.md) on IIS or Docker, to have IIS, the Hosting Bundle, WSL 2 or Docker Desktop ready.
- **Every now and then**, to bring what you have up to date: the screen flags new versions of each item.

## Getting the installer

Download the installer from [the download page](https://ayuda.ahora.es/Flexygo/files/flexygoinstallercore.zip), unzip it and open `flexygoinstallercore.exe`. It is a standalone executable: it does not need to be installed.

!!! warning "Administrator rights"
    When it opens, the installer relaunches itself as administrator and Windows asks you to confirm. It needs those rights to turn on IIS, install SQL Server and the programs installed for the whole computer. If your user is not an administrator, ask your IT department to open it with an account that is.

## What you will use the computer for

At the top you choose what you will use the computer for. It changes which items are shown and which are required; the installer remembers your choice for next time.

| Use | What it includes |
|-----|------------------|
| **IIS deploy** | IIS, its WebSocket protocol, the Hosting Bundle and SQL Server (optional). |
| **Docker deploy** | WSL 2 and Docker Desktop. |
| **Development** | .NET SDK, Node.js, VS Code and its Flexygo extension, SqlPackage, the Flexygo tools and templates. Optional: Git, SQL Server, WSL 2, Docker Desktop and the other VS Code extensions. |
| **All** | Every item. It is the starting option. |

The Flexygo NuGet feed, winget and SQL Server Management Studio appear for every use.

## What it checks and installs

Items are grouped as on the screen. What is installed with **winget** (the Windows package manager) uses the package id in the right-hand column.

### System

| Item | What it checks | How it installs or updates it |
|------|----------------|-------------------------------|
| **.NET SDK** | The SDKs listed by `dotnet --list-sdks`. If there is only a runtime, it is missing. With an SDK older than the one the templates need, it shows as an update. | winget (`Microsoft.DotNet.SDK.*`). |
| **Flexygo NuGet feed** | That the source of packages, templates and tools answers (`https://nuget.ahorabh.com/v3/index.json` or the one set in the installer). | It is not installed: if it does not answer, check the internet connection, VPN or proxy. |
| **Node.js** | `node --version`. It is needed to build the frontend. | winget (`OpenJS.NodeJS.LTS`). |
| **Git** | `git --version`. | winget (`Git.Git`). |
| **winget** | `winget --version`. The screen uses it to install most programs. | It is not installed from here: install or update **App Installer** from the Microsoft Store. |

### Web server

| Item | What it checks | How it installs or updates it |
|------|----------------|-------------------------------|
| **IIS** | That the Windows IIS features are turned on. | Turns them on with DISM. |
| **IIS WebSocket Protocol** | That the feature is turned on. Real-time notifications use it. | Turns it on. |
| **ASP.NET Core Hosting Bundle** | That the .NET 10 one is there, the one 10.1 needs. If you only have the .NET 9 one, it shows as missing. Requires IIS. | If missing, downloads from Microsoft the same version the deployment installs. If there is a newer version, winget (`Microsoft.DotNet.HostingBundle`). |

### Database

| Item | What it checks | How it installs or updates it |
|------|----------------|-------------------------------|
| **SQL Server** | The computer's instances, their version (**2017 or later** is required) and whether the service is running. It is optional: the database can be on another machine. | Its own setup. The row first asks for the installation type, the instance, the `sa` password and the collation, and suggests an edition based on the computer's memory and cores. SQL Server 2025 requires Windows 11 or Windows Server 2022. |
| **SqlPackage** | The `microsoft.sqlpackage` global tool. It publishes, extracts and imports databases (dacpac/bacpac) from the command line. | `dotnet tool`, from nuget.org. |
| **SQL Server Management Studio** | Whether it is installed and its version. | If missing, downloads Microsoft's setup. If there is a newer version, winget (`Microsoft.SQLServerManagementStudio`). |

### Containers

| Item | What it checks | How it installs or updates it |
|------|----------------|-------------------------------|
| **WSL 2** | That WSL answers. Docker Desktop needs it. | If missing, `wsl --install --no-distribution`. If there is a newer version, winget (`Microsoft.WSL`). If Docker Desktop is open, it is closed first: open it again when it finishes. |
| **Docker Desktop** | That it is installed and running. If it is installed but stopped, it shows **Check**: start it. | If missing, downloads Docker's setup. If there is a newer version, winget (`Docker.DockerDesktop`). |

### VS Code

| Item | What it checks | How it installs or updates it |
|------|----------------|-------------------------------|
| **Visual Studio Code** | Whether it is installed and its version. | winget (`Microsoft.VisualStudioCode`). |
| **Flexygo Developer Tools (VS Code)** | The Flexygo extension for VS Code and whether the Marketplace has a newer version. Requires VS Code. | Installs it in VS Code (`code --install-extension`). |
| **C# Dev Kit**, **SQL Server (mssql)** and **Docker** | The VS Code extensions for C#, SQL Server and Docker. Optional. | Same as the previous one. |

### Flexygo tools and templates

| Item | What it checks | How it installs or updates it |
|------|----------------|-------------------------------|
| **Flexygo MCP** | The `flexygo-mcp` global tool, Flexygo's MCP server for AI assistants, against the latest version in the feed. | `dotnet tool`, from the Flexygo feed. If it needs a .NET SDK the computer does not have, it installs it first. |
| **Flexygo Product Tools** | The `flexygo.tools.product` global tool, which updates products and builds their NuGets. | Same as the previous one. |
| ***Product* template** | One row for each product that can be developed (for example, Flexygo): the `dotnet new` template and whether there is a newer version. | Installs or updates it from the Flexygo feed. |

!!! info "What this screen does not install"
    Visual Studio, Claude Code and Google Chrome are not part of this screen. What the MCP server needs is in its [prerequisites](../../2ProductDevelopment/MCP/1Prerequisites.md), and what development needs is in [Requirements](../../2ProductDevelopment/1Requirements.md).

## Reading the screen

Each row shows the item's status:

- **Installed**: present and up to date.
- **Update**: present, but there is a newer version.
- **Missing**: not present and required for the chosen use.
- **Optional**: not present, but not required.
- **Check**: present, but something is wrong (for example, Docker Desktop stopped or the feed not answering).
- **Error**: it could not be installed; the reason is shown below.

At the top, the summary says how many required items are missing, how many can be updated and how many warnings there are, or that **this machine is ready to work with Flexygo**. By default only what needs attention is shown; **Inst.** also shows what is already up to date.

<figure markdown="span">
  ![Prepare machine with Inst. on: the ASP.NET Core Hosting Bundle is installed, with its versions](../../docs_assets/images/CoreDeployment/installer/prepare-installed-en.png)
  <figcaption>With <b>Inst.</b> on, what is up to date is shown too. Here, the Hosting Bundle with its versions: 10.1 needs one that starts with 10.</figcaption>
</figure>

## Installing and updating

- **Install** or **Update** on a row installs only that item; **Install / update (*n*)** on a group, everything pending in the group.
- To choose several, tick them and click **Install selected (*n*)**. The boxes at the top tick everything at once, the updates (**Upd.**) or what is missing (**New**).
- They are installed in the screen's order: the .NET SDK before the tools and templates, and VS Code before its extensions. It can take several minutes.
- **Check again** repeats the review. Use it too when you install something yourself: the screen detects programs installed by any means.

!!! warning "Open programs"
    An open program cannot be updated. Before starting, the screen lists what has to be closed (Git Bash terminals, also the ones in VS Code and Claude Code, Docker containers, Node.js servers, the Flexygo MCP server…) and lets you choose **Close them and update** or **Don't close (skip those)**. AI assistants using the MCP server lose it until they reconnect: `/mcp` in Claude Code, or restart the MCP server in VS Code.

## Pending restarts

- **Before installing IIS, its WebSocket protocol or SQL Server**, if Windows has a pending restart (updates or system components), the installer tells you, because installing them like that usually fails. You can **restart now** or **continue without restarting**.
- **If a program ends up asking for a restart**, its row says *Installed: restart the computer to finish* and it does not count as a failure. At the end, the installer offers to restart. After restarting, open the installer again and click **Check again**.

## If something fails

Each row that could not be installed shows the reason in one sentence, with these links:

- **View report** and **Copy report**: computer and installer data (version, whether it runs as administrator, feed), the commands that were run, their output and the end of the logs. It is what you send to support.
- **Open log**, when there is one: the setup log of that program. The winget ones are saved in `%TEMP%\Flexygo\winget\`, one per package and date. For SQL Server it opens its diagnostic package.

The installer also writes everything to the **Windows Event Viewer**: under **Windows Logs → Application**, with the source **FlexygoInstallerCore**, or in the **Flexygo Core Installer** custom view.

Common reasons:

| Message | What to do |
|---------|------------|
| *… is in use* or *the … installer failed* | Close the program and whatever uses it (terminals, editors, Git clients) and try again. |
| *Another installation is already running* | Wait for the other installation (Windows Update, another setup) to finish. |
| *The installation … was cancelled* | The Windows administrator prompt was rejected: try again and accept it. |
| *winget did not find the package* | Run `winget source update` in a console and try again. |
| *There is not enough disk space* or *No network connection* | Free some space or check the connection, VPN or proxy. |
| *The installer finished without errors but the previous version is still detected* | The program was open: close it (or restart the computer) and click **Check again**. |
| *A policy of this machine blocks installing …* | Your company blocks winget or that program: see the next section. |

## If your company blocks winget

On some company computers winget is blocked by policy, or missing because the Microsoft Store is turned off. You notice it because the **winget** row shows as missing, or because installations fail with *A policy of this machine blocks installing …*.

Not everything depends on winget. Without it, these still work:

- IIS and its WebSocket protocol (Windows features).
- SQL Server (its own setup).
- The Hosting Bundle, SQL Server Management Studio, WSL 2 and Docker Desktop **when missing**: they are downloaded from the vendor. Their **updates** do use winget.
- The VS Code extensions, SqlPackage, the Flexygo tools and templates, if the .NET SDK they need is already installed.

For the rest (.NET SDK, Node.js, Git, VS Code and the updates), you have two options:

1. **Ask your IT department** to allow those winget packages or to install them with their software distribution system. The ids in the tables above tell them exactly which program it is.
2. **Install them by hand** from each vendor's website, if the policy allows it.

Then click **Check again**: the screen recognises the programs even if it did not install them.
