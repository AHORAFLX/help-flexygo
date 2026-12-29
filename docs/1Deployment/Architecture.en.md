# Flexygo architecture <span class="fh-version-tag" title="Available since version 10">10.0+</span>

Since version 10, Flexygo runs on **.NET**, the current Microsoft platform, instead of .NET Framework: 10.0 on .NET 9 and, from 10.1 on, on **.NET 10**. It is faster and safer, and it keeps receiving updates from Microsoft.

The application is split into three parts that can run **together on one server or each on its own**:

![Flexygo architecture: users, frontend, backend and SQL Server](../docs_assets/images/Architecture/net10-architecture-en.png)

| Part | What it does |
| --- | --- |
| **Frontend** | What the browser opens: the screens, the menus and the skin, and the setup and version wizards. It does not connect to the database: it asks the backend for everything. |
| **Backend** | Does the work: the logic, the security, the processes, the scheduled jobs and the reports. It also serves the **WebAPI** and the **MCP server** for integrations. |
| **SQL Server** | Keeps the configuration of the application and the data of the product. |

Keeping them apart lets you, for example, place the frontend on a server reachable from outside and the backend and the database on the internal network, or give more resources only to the part that does most of the work.

## Where it can be installed

- **IIS**, on Windows: the [installer](1Installer/Introduction.md) does everything. In **basic IIS** mode the frontend and the backend share one site; in **advanced IIS** they can go on different sites or servers.
- **Docker**: the frontend and the backend in containers, with the database outside Docker in production. See [Deployment with Docker](4Docker/index.md).
- **Standalone service (Kestrel)**, on Windows or **Linux**, usually behind a reverse proxy such as nginx. It has no installer of its own. See [Deployment with Kestrel](5Kestrel/index.md) and [Reverse proxy](6ReverseProxy/index.md).

Before installing, check the [system requirements](SystemRequirements.md).

## Frontend and backend on different servers: which paths must match { #two-servers-paths }

| What | Same on both? |
|---|---|
| The **DocumentPath**, **ImagePath** and **MailPath** folders, if they have a value | **Yes.** The backend gives the full path and the frontend uses it as it is on its own server. A network folder, `\\server\share\MyProject`, is the simplest way, with permission for the accounts of both |
| Those three parameters empty | Nothing to match: the files are stored on the frontend server |
| The installation folder | **No.** Each server can have its own |
| `FrontendEndpoint` and `BackendEndpoint` | **No.** Each one holds the address of the other: see [the steps](2ConfigWizard/EncryptedSettings.md#backend-and-frontend-steps) |

If you used to have both parts on the same server, remove the old copy of the one you moved. If it stays in the same path it has on the new server, the update wizard checks that copy instead of the real one.

How to move the documents to a shared folder: [Move documents and images out of the custom folder](3Updater/DocumentsOutsideCustom.md). What each server needs before updating: [Two servers](3Updater/Net10Runtime.md#two-servers).

## Updating

Flexygo is updated from the application itself with the version wizard, which checks the requirements before it starts and can undo an update. See [Flexygo Updater](3Updater/UpdateFlow.md). To go from 10.0 to 10.1, install .NET 10 on the servers first: see [Install .NET 10 before updating to 10.1](3Updater/Net10Runtime.md).

## Checking that it answers: `/health` <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

Since 10.1, the frontend and the backend have the address `/health`. A monitoring tool (or a load balancer) uses it to know whether the application and its databases answer. No sign-in is needed.

- **Who it is for:** whoever watches the server.
- **What you need:** nothing. It is on and has no settings.
- **Address:** the application's address plus `/health`, for example `https://erp.contoso.com/health`. In an IIS sub-application, with its folder: `https://contoso.com/myapp/health`.

### What it answers

| Answer | HTTP code | What it means |
| --- | --- | --- |
| `OK` | 200 | The frontend, the backend and both databases answer. |
| `BACKEND_UNREACHABLE: The backend does not answer` | 503 | The frontend gets no answer from the backend. |
| `CONFIG_DB_UNREACHABLE: The configuration database does not answer` | 503 | The configuration database does not answer. |
| `DATA_DB_UNREACHABLE: The data database does not answer` | 503 | The product's data database does not answer. |
| `DATABASES_UNREACHABLE: The configuration and data databases do not answer` | 503 | Neither database answers. |

To watch the whole application, query the **frontend's** `/health`: it asks the backend, and the backend runs `SELECT 1` on both databases. The backend's `/health` checks only the databases.

### How it behaves

- It only accepts `GET` and `HEAD`. Any other method gets 405.
- It also answers in **maintenance mode**: an administrator turns maintenance on on purpose, and it is not a failure.
- Each step waits **3 seconds** at most, with no retries.
- It keeps the result for **5 seconds**: querying it very often does not load the databases.
- The answer carries `Cache-Control: no-store` and never includes servers, paths, database names or the error text.
- If the product's data database is not SQL Server, or is not written, it is not checked.
- An installation that has not gone through the setup wizard yet answers `OK`: there is no database to check yet.

### Trying it

```powershell
Invoke-WebRequest https://erp.contoso.com/health -UseBasicParsing | Select-Object StatusCode, Content
```

With `curl`: `curl -i https://erp.contoso.com/health`.

### What it does not do

- It does not measure performance or resource use: that is what the [application panel](../Help/Administration/HealthPanel.md) is for.
- It does not exist before 10.1. There, check that the sign-in page answers.
