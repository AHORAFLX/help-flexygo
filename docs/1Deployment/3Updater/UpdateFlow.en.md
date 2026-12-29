# Flexygo Updater

!!! info "New in version 10.0"

    In **Version management**, you can review what each version includes and use **Update** to start a wizard that can also revert the application or switch it to another version. Before continuing, the wizard checks the requirements and shows progress step by step, with Flexygo tips. When it finishes, it displays the result, the time taken and the version it started from. Select **Show log** to view the detailed log.

    Other administrators can follow an operation in progress. Each update or removal keeps its result and log. Administrators only can access this feature.

    ![New in version 10.0](../../docs_assets/images/UpdateFlow/updater-wizard.png)

The Flexygo updater lets you update the version of the deployed application without having to reinstall from scratch. The process coordinates the Frontend and Backend to validate, download, and apply the new version, automatically performing the necessary backups and configuration changes.

## Update flow

Below is the complete flow of the Flexygo update process:

```mermaid
flowchart TD
    A[User clicks 'Update version' in Flexygo] --> B{Are Front and Back on the same server?}
    B -- Yes --> C[Backend updates its Updater and the Frontend's]
    B -- No --> D[Backend notifies Frontend to update its Updater]
    C --> E[Frontend and Backend Updaters notify their applications]
    D --> E
    E --> F[Frontend and Backend validate requirements]
    F --> G{Validations correct?}
    G -- No --> H[Show error and stop the process]
    G -- Yes --> I[Download and prepare NuGets for the new version]
    I --> J{Application to update}
    J -- Frontend --> K[Copy new content and customizations]
    J -- Backend --> L[Copy content, customizations, back up DB, and apply DACPAC]
    K & L --> M[Final step: IIS configuration, rename app and DB, merge appsettings]
    M --> N[Application ready on the new version]
```
!!! tip "Summary"
    As shown in the diagram above, the Flexygo update process coordinates Frontend and Backend to validate, download, and prepare the new version, perform the necessary backups, and finish by updating files, the database, and the configuration — ensuring a fast and secure update.

!!! warning "Application Pool permissions"
    If the updater cannot overwrite files during the update process, make sure the IIS **Application Pool** user has write permissions on the destination folder. Without these permissions, the update process will fail when trying to replace the application's files.

!!! warning "Permissions to stop processes"
    In addition to write permissions, the **Application Pool** user needs permissions to **stop processes** (*kill process*) during the update. Without these permissions, the updater will not be able to stop the running application before replacing the binary files.

!!! warning ".NET 10 to update to 10.1"
    From version 10.1 on, Flexygo runs on **.NET 10**. Before updating from 10.0, install the .NET 10 Hosting Bundle on the frontend and backend servers: the wizard checks it among its requirements and does not let you continue without it. See [Install .NET 10 before updating to 10.1](Net10Runtime.md).

!!! warning "Documents and images in the custom folder"
    Every update copies the application's **custom** folder **file by file**. If the prerequisites warn that it has more than 100 files or more than 2 GB, it is almost always because it holds the files of the document or image manager. Move them out with **DocumentPath** and **ImagePath**: see [Move documents and images out of the custom folder](DocumentsOutsideCustom.md).

## What happens to `web.config` in IIS <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #what-happens-to-webconfig-in-iis }

The updater handles the root `web.config` files for the Frontend and Backend separately. If a file exists, the updater copies it in full over the packaged file. This preserves local IIS settings. If either application has no file, it keeps the one from the package.

Look for `'web.config' preserved` in the update log to check which files were copied. If the new version requires a change to this file, compare the two versions and apply the change to the retained file.

## Resolving the customized differences <span class="fh-version-tag" title="Available since version 10">10.0+</span>

If you had changed configuration values that the new version also changes, the update leaves them as **differences to review** (*Update conflicts · Modified values that differ from the new version*). They open with the **Conflicts** button of the installed version in **Version management** or, in skin2026, from the version row of the sidebar (*n differences to review*).

- On the left, the list with **All**, **Pending** and **Resolved** filters, and the progress of what is resolved.
- For each difference, a **diff view** (*Custom vs New version*, *Previous vs Custom* or *Previous vs New version*) and the previous version's value as a reference.
- You choose **Keep custom** (your value), **Use new version** (the new version's) or a **Manual value**, which you can start from the previous value, yours or the new one. **All: custom** and **All: new version** decide for all of them at once.
- **Apply resolutions** saves what you decided; **Discard changes** leaves it as it was.

Only administrators see and resolve the differences. Since 10.1 <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> they can also be resolved in Docker and Kestrel installations, where the other maintenance actions stay as they were.

## Refreshing the users' screens <span class="fh-version-tag" title="Available since version 10">10.0+</span>

In **Version management**, the actions menu has **Refresh screens**, which makes the connected sessions **reload their screen**; for example, after changing a configuration they must see now. You choose **All users** (every other connected session) or **Specific users**, searching them in the list of connected users. It asks for confirmation before sending it, because anyone with unsaved changes may lose them.

## Scheduling an update <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

Once the application is on 10.1 (the move from 10.0 to 10.1 is started by hand), instead of updating right away you can leave the update **scheduled** for a time when nobody is working, for example at night. In **Version management**, on the version you want to go to, the **Update** button group has **Schedule update**:

1. Choose **Starts at**, the start date and time, in the time zone shown below it. It must be at least one minute from now.
2. **Prepare the version beforehand (minutes)**: how many minutes before the start the version is downloaded and prepared, so the update takes less. Between 0 and 1440 (one day).
3. If [removed items](VersionManagement.md#removed-items) appear, review them and tick the checkbox. Select **Schedule** and confirm the date and version.

Scheduling is for **IIS** installations. In Kestrel the button is disabled and says why when you hover it; Docker is updated with its images.

**At the scheduled time** the updater can still download packages if early preparation failed. It checks the version status, [prerequisites](VersionManagement.md#prerequisites) and locked files.

- A blocking error or unresolved differences that prevent the update stop the operation before deployment. Check the history for the reason.
- If only warnings remain or files are still locked after retries, the administrator who scheduled the update has **10 minutes** to open it in Version management and take over. If nobody intervenes, that attempt is cancelled.
- Once the checks pass, the update runs in the background. Administrators can follow its progress, including the current phase and table during the database update.

Meanwhile:

- A **banner** on the versions page says when it starts (*Update to 10.1.0.4 starts in 36 minutes*) or that the version is being prepared (*Preparing 10.1.0.4: the update starts in 5 minutes*). Its **Manage** button opens the state of the scheduled update, with **Reschedule** to change the time and **Cancel schedule** to call it off; cancelling also turns off its maintenance mode.
- There can only be **one** scheduled update. To update or switch version by hand, cancel it first from its banner.
- When it ends, the result is kept in the operations history and administrators get a notice in the **bell** and by **mail**.

!!! note "The maintenance mode follows the update"
    Maintenance mode comes on during the update. The administrator who started it can stay signed in. Other users see a single notice. Maintenance ends when the operation finishes, even if it fails. The change can take a few seconds to appear.

In a development environment, **Playground → Version info → Scheduled update** previews the banner and management dialog with sample data.

<figure markdown="span">
  ![Schedule update dialog with the date and the preparation minutes](../../docs_assets/images/VersionManagement/schedule-en.png){ width="520" }
  ![Band Update to the version starts in 13 hours, with Manage](../../docs_assets/images/VersionManagement/schedule-banner-en.png)
  <figcaption>Scheduling the update and the band that recalls it. See also <a href="../VersionManagement/">Version management</a></figcaption>
</figure>

## The updater updates itself <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

The installer adds the updater when it is missing. Reading its full configuration requires an administrator session or the internal service identity. Only the service exchanges the package source address and options between applications.

During a configuration update, the updater verifies the copy and skips detailed comparisons for tables without user changes. Detected customizations still go through the same review.

The updater (the `updater` folder of each application) keeps itself up to date. You do not install or update it by hand.

- **When:** when the wizard prepares each update, and every night in the **UpdaterWarmup** job (next section).
- **What it does:** it downloads the latest `Flexygo.Updater` package from the project's feed and replaces the backend's `updater` folder and, when it can reach it, the frontend's. It first saves a copy in `.updater` and puts it back if the copy fails. Then it deletes its old packages.
- **Frontend on another machine:** if the backend cannot reach the frontend's folder, it asks the frontend, which updates itself.
- **When an application is installed:** the updater is only installed if the `updater` folder has none.
- **Timeout:** the self-update and the preparation delegated to the frontend have their own timeout instead of the general limit. A slow preparation is no longer cut halfway.
- **Missing packages:** if the feed lacks one of the packages, the preparation does not fail: it goes on with the others and the log says so.

The **Application Pool** permissions above apply here too: if it cannot write to the `updater` folder, the self-update fails.

Before confirming an update, review the [removed items](VersionManagement.md#removed-items).

## The next version, prepared every night <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

The **UpdaterWarmup** system job (*System* group, enabled out of the box) runs **every night at 1:00 am**. It has the updater download and prepare the latest version available in the project's feed and remove the packages of earlier versions, so the next update does not wait for the downloads.

- First it **renews the updater itself**: the updater updates itself in the Frontend and the Backend and removes its old packages, so the next update does not need to download it.
- It does nothing while an update is running, nor in installations that are not on IIS (Docker and Kestrel are updated with their images or by hand).
- Its **log** says which packages it prepared, or why it did nothing. A run that fails is logged in the jobs log as an **error**, with its message.
- If you do not want it, disable it in the scheduled jobs list (*Jobs*), like any other.

---

To update dockerized applications, see [Update in Docker Containers](DockerUpdate.md).
