# Troubleshooting: Deployment

Diagnostic guide for the most common problems when configuring and starting up Flexygo.

---

## Configuration

### The Frontend cannot connect to the Backend

**Symptom:** The Frontend application loads but shows no data. API requests return network errors (`Failed to fetch`, `ERR_CONNECTION_REFUSED`) or CORS errors.

**Cause:** The backend URL configured in the Frontend's `appsettings.json` is incorrect, points to a host that is not reachable, or is missing the protocol (`http://`).

**Solution:**

1. Open the Frontend's `conf\appsettings.json` in the installation directory.
2. Locate the `BackendEndpoint` key and verify that it points to the correct Backend URL, ending in `/api/backend/`:
   ```json
   {
     "BackendEndpoint": "http://localhost:7110/api/backend/"
   }
   ```
3. Make sure the URL includes the protocol (`http://` or `https://`) and the virtual path, if any. If the Frontend and the Backend are on the same server, use a local address (`localhost`), not the public domain.
4. If `BackendEndpoint` holds the public URL, the proxy one, check that the server itself can open it: see [The Flexygo server must open its own public URL](../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md#public-url).
5. Restart the Frontend's application pool in IIS.

!!! tip "Configuration wizard"
    You can use the built-in configuration wizard to set the backend URL without manually editing `appsettings.json`. See the [deployment configuration guide](../1Deployment/2ConfigWizard/Configuration.md).


### The Backend does not start: database error

**Symptom:** The Backend returns HTTP 500 on every request. The IIS logs or Event Viewer show messages such as `Cannot open database`, `Login failed for user`, or `A network-related error occurred`.

**Cause:** The SQL Server connection string in the Backend's `appsettings.json` is incorrect: the server name is misspelled, the credentials are wrong, or the database does not exist.

**Solution:**

1. Open the Backend's `conf\appsettings.json` in the installation directory.
2. Locate the `ConnectionStrings.ConfConnectionString` (configuration database) and `ConnectionStrings.DataConnectionString` (data database) keys and check each part:
   ```json
   {
     "ConnectionStrings": {
       "ConfConnectionString": "Data Source=SERVER_NAME;Initial Catalog=CONF_DATABASE;User ID=USER;Password=PASSWORD;Encrypt=False;Trust Server Certificate=True",
       "DataConnectionString": "Data Source=SERVER_NAME;Initial Catalog=DATA_DATABASE;User ID=USER;Password=PASSWORD;Encrypt=False;Trust Server Certificate=True"
     }
   }
   ```
   In IIS and in a production container the connection strings are encrypted (they start with `enc:v1:`). To read or change them, decrypt them with `Flexygo.Backend.exe config decrypt`, edit them and restart; they are encrypted again on startup. See [How do I decrypt and re-encrypt the configuration?](../MoreInformation/1FAQ/DecryptWebConfig.md) and [Encrypted appsettings](../1Deployment/2ConfigWizard/EncryptedSettings.md).
3. Check that you can connect with those credentials from SQL Server Management Studio or `sqlcmd`.
4. If you use Windows authentication, make sure the application pool account has access to the database.
5. Restart the Backend's application pool.


### Changes to appsettings.json have no effect

**Symptom:** `appsettings.json` is edited but the application keeps behaving the same way. The changes are not reflected.

**Cause:** The application has the file cached in memory. IIS does not automatically detect the change in every environment.

**Solution:**

1. In IIS, select the corresponding application pool.
2. Right-click → **Recycle**.
3. If the problem persists, stop and restart the application pool.


### A long operation is cut off after 10 minutes <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

**Symptom:** a process, a report or an export that takes long is cut off with a timeout error, always after the same time (10 minutes by default).

**Cause:** every call from the Frontend to the Backend has a time limit. It is set by the **BackendCallTimeoutSeconds** setting (*System* group), in seconds: 600 by default.

**Solution:**

1. In the application settings (*Settings*), find **BackendCallTimeoutSeconds** and set the seconds you need. Empty or an invalid value means 600; the maximum is 2000000.
2. Save. The Frontend picks it up from the Backend within seconds, **without restarting**.

Before raising it, see whether the operation can be made shorter: a call that takes minutes keeps a person waiting. The [application panel](../Help/Administration/HealthPanel.md) tells where the time goes.

### HTTP 500.19 with code 0x80070021, or 405 when editing and deleting

**Symptom:** the application does not open and shows **HTTP 500.19**, code **0x80070021**, "This configuration section cannot be used at this path"; or it opens, but the WebAPI's PUT and DELETE requests return **405**.

**Cause:** IIS has the `modules` or `handlers` sections locked, or WebDAV keeps those requests.

**Solution:** follow [IIS: WebDAV and locked sections](../1Deployment/IisWebDav.md).

When installing or migrating, the installer allows the sections by itself. If it says that IIS could not enable or verify the configuration, run the command from the message in **64-bit Windows PowerShell** as administrator and repeat the operation.

### HTTP 500.24 with inherited ASP.NET impersonation <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

If the Frontend or Backend fails to start under an IIS site that uses ASP.NET impersonation, check the affected application's `web.config`. The product template already includes this element in both projects.

1. Open the `system.webServer` block inside `<location path="." inheritInChildApplications="false">`.
2. If a `validation` element exists, update its attribute. Otherwise, add the following line inside the block.

    ```xml
    <validation validateIntegratedModeConfiguration="false" />
    ```

3. Save the file and reopen the application. You can keep the parent site's settings.

Check projects created from older templates too. The [updater preserves the existing file](../1Deployment/3Updater/UpdateFlow.md#what-happens-to-webconfig-in-iis).

### After copying the application to another server, it returns error 500.30

**Symptom:** the application worked on its server and, copied to another one, IIS returns **HTTP Error 500.30** (*ASP.NET Core app failed to start*).

**Cause:** the passwords and keys in `appsettings.json` are encrypted and can only be read on the server where they were encrypted. The Event Viewer confirms it, under **Windows Logs → Application**, with the text *Some values of the configuration cannot be decrypted on this machine*. If the text is different, so is the cause.

**Solution:** follow the [steps for the Backend and the Frontend](../1Deployment/2ConfigWizard/EncryptedSettings.md#backend-and-frontend-steps).

### After updating, the application answers error 500.31 <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

**Symptom:** after updating to 10.1 or later, IIS answers with **HTTP Error 500.31** (*Failed to load ASP.NET Core runtime*).

**Cause:** from 10.1 on, Flexygo runs on .NET 10 and the server does not have the **.NET 10 Hosting Bundle**. The version wizard checks it before updating, but it cannot see it if the update was done some other way or if it was uninstalled afterwards.

**Solution:** install the .NET 10 Hosting Bundle and restart IIS. See [Install .NET 10 before updating to 10.1](../1Deployment/3Updater/Net10Runtime.md).

### The site does not open after updating

**Symptom:** the update has ended, or was about to, and the application does not open or returns a **503** error.

**Cause:** after switching versions, the application takes a little while to start.

**Solution:** wait a couple of minutes and reload with **F5**. If it is still the same after five minutes, see [what to do for each error](../1Deployment/3Updater/VersionManagement.md#not-responding).

### Version Management only offers beta versions

**Symptom:** a stable version is published, but the list only shows a beta.

**Cause:** the **AutoUpdateBeta** setting is on. With it, Flexygo only looks for beta versions.

**Solution:** in **Version Management → More actions → Settings**, turn off **AutoUpdateBeta** and look for versions again. See [the updater settings](../1Deployment/3Updater/VersionManagement.md#settings).

### Updating a 1.4 application stays on "Update in progress"

**Symptom:** the window stays on the same step and does not move, with no error.

**Solution:** reload the page and start the update again. If it happens again, check that the server has the .NET 10 Hosting Bundle. See [the steps](../1Deployment/3Updater/UpgradeNotes.md#update-in-progress).

### The updater cannot check the notices

**Symptom:** the prerequisites show **The notices from… could not be checked**.

**Cause:** the server cannot reach the place where the packages are published.

**Solution:** check the connection and, if you cannot fix it now, read the notices yourself before going on. See [what to check for your version](../1Deployment/3Updater/VersionManagement.md#no-notices).

### Infinite redirect loop behind a reverse proxy

**Symptom:** The application never loads and the browser keeps redirecting. Inspecting the request shows a **307** response whose `location` header is **identical to the requested URL**. No error appears anywhere: not in the Event Viewer, not in the application logs, not in the IIS logs.

**Cause:** There is a reverse proxy in front (nginx, ARR, a load balancer) that terminates TLS and hands the request to Flexygo over `http` without forwarding the `X-Forwarded-Proto` header. The application then believes the request is insecure and redirects to `https`; the proxy hands it over again via `http` and the cycle never ends. A 307 is a valid response, which is why it is not logged anywhere.

**Solution:**

1. Configure the proxy to forward the original scheme. In nginx, inside the `location` block:
   ```nginx
   proxy_set_header X-Forwarded-Proto $scheme;
   ```
2. Reload the proxy and test again.
3. If you cannot change the proxy right away, disable the redirection in the Frontend's `appsettings.json` and recycle the application pool:
   ```json
   {
     "HttpsRedirection": false
   }
   ```

!!! tip "Full configuration"
    The requirements for a deployment with a proxy in front are in [Deployment behind a reverse proxy](../1Deployment/6ReverseProxy/index.md).


### WebSockets fail from outside and work inside the server

**Symptom:** from outside, the browser console shows a WebSocket connection error to `…/hubs/generic` or `…/_blazor`, and in **Network**, filtering by **WS**, those requests do not answer **101**. Inside the server, against IIS, they work.

**Cause:** there is a reverse proxy in front (Apache, nginx, ARR, a WAF) that does not let the request to switch to WebSocket through.

**Solution:** configure the proxy to let WebSockets through. The steps for each proxy are in [WebSockets and path case behind a reverse proxy](../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md). If they do not work inside the server either, install the **WebSocket Protocol** feature on IIS.


### The path with different letter case returns 404

**Symptom:** `https://server/myapp` works, but `https://server/MYAPP` or `https://server/MyApp` returns **404**. Against IIS, both work.

**Cause:** there is a reverse proxy in front, usually Apache or nginx, that is case-sensitive on the path. IIS is not, but the request never reaches it: the 404 comes from the proxy.

**Solution:** make the proxy redirect any letter-case combination to the correctly written path. See [WebSockets and path case behind a reverse proxy](../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md).


### Access auditing always records the same IP

**Symptom:** All sign-ins appear with the same IP address, or the per-user IP restrictions block people they should not.

**Cause:** There is a reverse proxy in front and the application sees its address instead of the client's. Flexygo only accepts the forwarded IP when the request comes from a declared proxy.

**Solution:**

1. Find out which address the proxy uses to open the connection to the server. In IIS it is the `c-ip` field of the site log, under `C:\inetpub\logs\LogFiles`.
2. Declare it in the `appsettings.json` of both Frontend and Backend:
   ```json
   {
     "ForwardedHeaders": {
       "KnownProxies": [ "192.168.1.10" ]
     }
   }
   ```
3. Check that the proxy forwards the `X-Forwarded-For` header.
4. Recycle the application pools.

!!! note "Proxy on the same machine"
    If the proxy runs on the same server as Flexygo, nothing needs to be declared: local addresses are accepted by default.


## Development environment

### VS Code does not recognize the project (IntelliSense does not work)

**Symptom:** VS Code shows reference errors in `.cs` files. IntelliSense offers no suggestions or shows "Unable to resolve...". The C# Dev Kit extension shows warnings in the status bar.

**Most common cause A:** The required .NET SDK is not installed, or the version is incorrect.

**Most common cause B:** VS Code was opened in a parent directory instead of the root directory of the project/`.sln` solution.

**Solution A — Check the SDK:**

```bash
dotnet --version
dotnet --list-sdks
```

The Flexygo project requires **.NET 10** for the backend/frontend from version 10.1 on (**.NET 9** with 10.0). The MCP server requires **.NET 10**. If either is missing, download it from [https://dotnet.microsoft.com/download](https://dotnet.microsoft.com/download).

**Solution B — Open the correct directory:**

1. In VS Code, use **File → Open Folder** and select the folder that contains your solution's `.sln` file.
2. Alternatively, open the solution directly from Visual Studio 2022.
3. Reload the window with `Ctrl+Shift+P` → **Developer: Reload Window**.

!!! note "Visual Studio 2022"
    To work with database projects (`.sqlproj`), **Visual Studio 2022** is required. VS 2026 Insiders does not support SDK-style database projects. See the [product requirements](../2ProductDevelopment/1Requirements.md).


### Docker: the container does not start or keeps restarting in a loop

**Symptom:** When running `docker compose up`, one or more containers enter the `Restarting` state. The logs show connection errors or undefined environment variables.

**Most common cause:** Environment variables not defined in the `.env` file, or an incorrect connection string.

**Solution:**

1. Check the container logs:
   ```bash
   docker compose logs flx-backend
   ```
2. Check that the `.env` file exists next to `docker-compose.yml` and defines all the required variables (at minimum `SQL_PASSWORD` and `FRONTEND_PORT`/`BACKEND_PORT`).
3. Make sure the ports are not already in use by another process:
   ```bash
   netstat -ano | findstr "8080"
   ```
