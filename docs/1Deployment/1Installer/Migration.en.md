# Installer: Migration Mode

The installer's **Migration** mode lets you move projects and applications from .NET Framework to .NET Core (Flexygo). It offers two variants depending on the starting point.

<figure markdown="span">
  ![Main screen — Migration section](../../docs_assets/images/CoreDeployment/installer/migrate-en.png)
  <figcaption>Migration mode offers 2 options</figcaption>
</figure>

!!! danger "Flexygo 10 requires SQL Server 2017 or later"
    Starting with Flexygo 10, the minimum SQL Server version is **SQL Server 2017**. Before migrating, check that the SQL server hosting the application's databases meets this requirement; if it doesn't, upgrade it first. See the [System requirements](../SystemRequirements.md).

---

=== "Migrate Products"

    ## Migrate projects

    This option scans the workspace for Flexygo .NET Framework solutions and lets you migrate them to the Flexygo (modern .NET) structure.

    ### Migrate from VS Code with Claude Code

    If you open a Flexygo .NET Framework project in VS Code with the [Flexygo extension](../../2ProductDevelopment/5IDEExtensions.md#migrate-an-old-project), the panel warns that it uses an outdated version and offers **Migrate to Flexygo Core**. The window that opens offers two paths:

    - **With AI (Claude Code)**: the extension installs the `flexygo-migrar-core` skill, which does the whole migration for you: it creates the branch, updates the Flexygo NuGet, runs this installer, places the Core solution in the repository, validates and fixes it, and writes a report, with one commit per phase. Copy the `/flexygo-migrar-core` command and paste it into Claude Code opened in the project folder, or click **Open Claude Code in a terminal**.
    - **Without AI**: download the installer and migrate the project by hand with the steps in this section.

    <figure markdown="span">
      ![Migrate to Flexygo Core from VS Code](../../docs_assets/images/CoreDeployment/installer/Migracion/migrarVSCodeClaude-en.png)
      <figcaption>The VS Code extension detects the .NET Framework project and offers to migrate it with the Claude Code skill</figcaption>
    </figure>

    ### Loading the workspace

    Specify the **working folder** where the projects are located and click **Scan projects**. The installer will analyze the workspace looking for Flexygo .NET Framework solutions.

    ### Product list

    The projects found are shown with their current version. You can switch between list and grid view, and filter by name.

    <figure markdown="span">
      ![List of migratable projects](../../docs_assets/images/CoreDeployment/installer/migrate-products-list-en.png)
      <figcaption>List view with the projects available for migration</figcaption>
    </figure>

    ### Migrate

    Click **Migrate** on the desired project. The installer creates the new project in a `core` folder and copies your custom content and your C# processes. **The original project is not modified.** If it cannot tell which one is the configuration database, it asks you.

    ### Migration completed

    When finished, the installer offers to open the migrated project directly in VS Code.

    !!! warning "Checks required after migrating the project"
        Before building and testing the migrated project, review the following points:

        **Conf.Database**

        - Open the `Conf.Database` project and review the configuration file and the integrity of the migrated **postdeploy** script.
        - Also review the **staticdata** scripts to make sure they were migrated correctly and don't contain obsolete references.
        - Also check the **config.sql** file and verify its integrity. The migrator automatically replaces `AutoUpdatePackageId` with `AutoUpdatePackageNamespace` in this file, but if you have this value configured in any other script you'll need to replace it manually. Also check that `AutoUpdatePackageNamespace` holds the namespace of your NuGets and `AutoUpdateURL` your feed or package folder; otherwise the installations will look for updates in the Flexygo feed ([Your product's namespace and feed](../../2ProductDevelopment/2Template.md#your-products-namespace-and-feed)).

        **Old artifact folders**

        Manually delete the `Properties`, `obj`, and `debug` folders that may remain from the previous solution in the **Frontend**, **Backend**, and **Processes** (if it exists) projects. These folders can contain .NET Framework assemblies that are incompatible with the new solution. They will be regenerated correctly when building.

        **Obsolete namespaces in Processes**

        If the Processes are written in C#, they may use namespaces that no longer exist in modern .NET. The most common cases are:

        | .NET Framework Namespace | .NET Equivalent |
        |--------------------------|---------------------|
        | `System.Web` | `Microsoft.AspNetCore.Http` |
        | `System.Web.HttpContext` | `Microsoft.AspNetCore.Http.HttpContext` |
        | `System.Web.HttpRequest` | `Microsoft.AspNetCore.Http.HttpRequest` |
        | `System.Web.HttpResponse` | `Microsoft.AspNetCore.Http.HttpResponse` |
        | `System.Web.HttpServerUtility` | `Microsoft.AspNetCore.Hosting.IWebHostEnvironment` |
        | `System.Web.SessionState` | `Microsoft.AspNetCore.Http.ISession` |

        Review the `using` statements of each Process and replace the obsolete ones with their equivalents. If there are cases not covered in the table, see the [official ASP.NET to ASP.NET Core migration guide](https://learn.microsoft.com/en-us/aspnet/core/migration/proper-to-2x/).

=== "Migrate Applications"

    ## Migrate IIS applications

    This option detects Flexygo .NET Framework applications deployed in IIS and migrates them to .NET Core in place.

    ### Source application version <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

    The installer checks the file version of `bin\Flexygo.dll` in the IIS application. All products, including custom products, require **Flexygo 9.2.0.1 or later**. The product may also have its own minimum version.

    If the installer cannot detect the version, check that the DLL exists at that path. If it is too old, first update the application with your product's NuGet package for the latest Flexygo release on .NET Framework, then retry the migration.

    This video walks through migrating an application step by step (in Spanish):

    <div class="video-wrapper">
      <iframe src="https://www.youtube.com/embed/cClDqheVsCc" title="Cómo migrar tu aplicación Flexygo de .NET Framework a .NET 9" frameborder="0" allowfullscreen></iframe>
    </div>

    ### Applications found

    The installer lists the Flexygo Framework IIS applications detected on the system.

    ### NuGet package source

    Before starting, the installer asks for the product's namespace and the URL of the NuGet feed from which it will download the packages corresponding to the application being migrated.

    ### Confirmation — Read before continuing

    The installer shows a confirmation dialog with important warnings:

    !!! warning "Before confirming, keep in mind:"
        - The process **can take several minutes**
        - The application **may be affected** during the process — it's recommended that no one works on it while the migration is in progress
        - If the application uses **custom DLLs**, they must be tested after migration to validate they work correctly
        - If you have **pending differences between versions** to review, do so **before** continuing — once the application is migrated, they will no longer be available
        - The **old Application Pool is NOT stopped or deleted** automatically — if other applications share it, you'll need to manage it manually after the migration

    ### What gets copied and updated <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

    The installer works on a copy of the configuration database. Before confirming, check the `DataConnectionString` row in `DbConnectionStrings` for the application's data database.

    | Setting | Effect on migration |
    |---|---|
    | `UpdateDataModel` | With `0`, the installer skips the data database. With `1`, it applies the data DACPAC according to the next two settings. |
    | `BackupDataModel` | With `1`, the installer updates a copy and then swaps the databases. With `0`, it updates the original database in place. |
    | `IncludeCompositeObjects` | With `0`, the deployment excludes objects from referenced projects, such as an ERP. With `1`, it includes them. If the column is missing, the default is `1`. |

    The installer generates a new JWT key and writes it to both the Backend and Frontend before registering the Backend in IIS. There is no need to copy it by hand.

    !!! note "One application at a time"
        The installer migrates a single application at a time. If it says there are **folders from a previous migration**, delete them, or rename them if they belong to another installation, and migrate again. Nothing has been changed.

    ### Progress

    You will see the overall progress, the current step and the status messages.

    !!! warning "What rollback can recover"
        When switching applications, the installer keeps the original folder and configuration database with the suffix `_OLD_<timestamp>`. If something fails, it tries to restore the originals. It can only restore the data database this way if it worked on a copy.

        If you see a warning that the database is being updated **in place** (`BackupDataModel = 0`), changes already applied to that database **remain in effect even if the migration rolls back**.

    ### Migration completed

    When finished, the installer shows a summary with the IIS sites created (Frontend and Backend) and their physical paths, confirms that the database has been updated to the .NET Core schema, and offers to open the application directly.

    !!! warning "Actions required after migration"
        - **License regenerated** — the license is automatically regenerated to keep the same existing license under the new technology. No additional action is needed.
        - **All users must log in again** — the migration invalidates active sessions.
        - **Browser cache reload recommended** — since the same site and IIS are kept, the browser may serve previous static files. Reload with `Ctrl + Shift + R` or clear the cache before using the application.

    !!! tip "Next steps"
        The deployment and update cycle is identical to that of any Flexygo installation. See the [Deployment](Deployment.md) and [Update](../3Updater/UpdateFlow.md) guides for the next steps.

<!-- MIG-01, MIG-02, MIG-03 -->
