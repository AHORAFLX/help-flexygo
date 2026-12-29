# Install .NET 10 before updating to 10.1 <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

!!! info "New in version 10.1"

    Along with the move to .NET 10, server libraries with known vulnerabilities have been updated or replaced; the security analysis no longer finds any. Browser plugins have also been renewed to reduce risks. Reports use DevExpress 25.2, and the MySQL, Oracle, Power BI and mail libraries have been updated; MySQL 8.4 servers now work too.

    Also update products built with Flexygo by running `flexygo-product update` to move the whole solution to .NET 10. Builds stop if they detect packages with critical or high vulnerabilities.

!!! danger "Required"
    Without .NET 10 on the IIS server, the application does not start after updating to 10.1.

From version **10.1** on, Flexygo runs on **.NET 10**. Version 10.0 ran on .NET 9. Before you update an application from 10.0 to 10.1 or later, install the **.NET 10 Hosting Bundle** on every IIS server that runs its frontend or backend. Without it the new version does not start: IIS answers with **HTTP Error 500.31** (*Failed to load ASP.NET Core runtime*).

## If you develop a product { #sdk-10 }

To **build** on 10.1 you need the **.NET 10 SDK** on the development machines and on the build server. It is not the same as the Hosting Bundle, which goes on the servers and is only for running. Download it from [the same page](https://dotnet.microsoft.com/download/dotnet/10.0), in the **SDK** column.

1. Open a console **inside the solution folder** and run:

    ```bat
    dotnet --version
    ```

    It must answer `10.0.` and a number.

2. If it answers `9.0.` or says *A compatible .NET SDK was not found* and you have already installed SDK 10, a `global.json` file is pinning version 9. Look for it in the solution folder and in every folder above it, and change it to:

    ```json title="global.json"
    {
      "sdk": {
        "version": "10.0.100",
        "rollForward": "latestFeature"
      }
    }
    ```

    Run `dotnet --version` again to check it. If you do not change it, `flexygo-product update` and the build fail even with SDK 10 installed:

    ```text
    error NETSDK1045: The current .NET SDK does not support targeting .NET 10.0.
    ```

3. Run `flexygo-product update -s "PATH_TO_YOUR_SOLUTION"` in the [product project](../../2ProductDevelopment/3ProductManagement.md) to move the solution to .NET 10.

On the servers, `global.json` has no effect: it is only used when building.

Check the SDK when exporting too. The Flexygo build stops if it detects dependencies with high or critical severity advisories.

Version 10.1 also updates server libraries and browser plug-ins. If you have custom JavaScript, check [jQuery Migrate](JQuery3.md) messages when opening a page, returning to it and refreshing its modules.

## What the updater does

The **Version management** wizard checks it before it starts, among its requirements (**.NET runtime**):

- If the chosen version needs .NET 10 and the server does not have it, it shows an **error** and does not let you continue.
- If it cannot tell what the chosen version needs, it shows a **warning**: you can continue, since the version may not need it (for example, a 10.0 fix).
- When the update starts it checks again: if it is missing, the update stops **before it changes anything**, and the application stays on its current version.

If you update with the updater's command line or by copying the packages by hand, do not rely on this check: install .NET 10 first and confirm it with the steps below.

The updater does not install .NET itself: installing it restarts IIS and affects every application on the server, so it is up to whoever administers the server.

## Steps on IIS

!!! tip "The easy way: the Flexygo installer"
    Open the [installer](../1Installer/PrepareEnvironment.md) on the server, go to **Prepare machine** and choose **IIS deploy**. In **ASP.NET Core Hosting Bundle**, select **Install**: it installs the .NET 10 one for you. Then continue from step 4.

1. **Choose the moment.** Installing restarts IIS, and every application on the server stops answering for a few seconds. The application stays on its current version, on .NET 9: it does not have to be stopped.
2. **Download the Hosting Bundle.** On [dotnet.microsoft.com/download/dotnet/10.0](https://dotnet.microsoft.com/download/dotnet/10.0), in the **ASP.NET Core Runtime 10.0** column, under **Windows**, choose **Hosting Bundle**. If the server has no internet access, download it on another machine and copy it.
3. **Install it as an administrator** on every server with the frontend or the backend. If they are on different servers, on both.
4. **Restart IIS** if the installer has not. In an administrator console:

    ```bat
    net stop was /y
    net start w3svc
    ```

5. **Check that it is installed.** In a console:

    ```bat
    dotnet --list-runtimes
    ```

    A line `Microsoft.AspNetCore.App 10.0.x` must appear. The .NET 10 SDK also adds it, but that is not enough for IIS: the Hosting Bundle is required.

6. **Go back to Version management** and start the update. The **.NET runtime** requirement now passes.

!!! warning "Do not uninstall .NET 9 yet"
    The current version needs it until you update, and so does going back to a 10.0 version from the wizard. Once the application is on 10.1 and you are not going back, you can remove it if no other application on the server uses it.

## If the frontend and the backend are on two servers { #two-servers }

Each server needs its own. Prepare **both** before updating:

- **The .NET 10 Hosting Bundle**, installed on each one with the steps above.
- **Free space on the application's disk**: twice what the part on that server takes up.
- **Free space on `C:`**, even if the application is on another disk: packages are downloaded to `C:\ProgramData\Flexygo`. The wizard does not check that space if the application is on another disk.

Among the prerequisites, the **Frontend** tab is about one server and the **Backend** tab about the other: check both.

During the update, one server can finish ten minutes before the other: [that is normal](VersionManagement.md#waits). Also see [which paths must match](../Architecture.md#two-servers-paths).

## Standalone service (Kestrel)

Install the **ASP.NET Core Runtime 10.0** (on Windows the Hosting Bundle also works) and restart each application's service. On Linux, install your distribution's `aspnetcore-runtime-10.0` package: see [Install .NET on Linux](https://learn.microsoft.com/dotnet/core/install/linux). See also [Deploying with Kestrel](../5Kestrel/index.md).

## Docker

There is nothing to install: the 10.1 images already carry .NET 10. Update as usual: see the [Container update guide](DockerUpdate.md).

## If you already updated and see error 500.31

Install the Hosting Bundle as in the steps above and restart IIS. There is no need to reinstall or to repeat the update.
