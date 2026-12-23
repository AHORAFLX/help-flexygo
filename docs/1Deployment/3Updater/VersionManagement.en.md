# Version management <span class="fh-version-tag" title="Available since version 10">10.0+</span>

!!! info "New in version 10.1"

    In IIS installations already on 10.1, you can schedule an update to run at a time you choose. The version is prepared beforehand. You can change the time or cancel the update from the notice at the top of the screen. You can also preview it in Playground.

    At the scheduled time, maintenance mode turns on and the update runs automatically. During maintenance, a single notice is shown, and the administrator who started the update can access the application. When the update ends, the application becomes available again. If something prevents the update, it stops and administrators are notified in the bell and by email.

**Version Management** is the window administrators use to keep the installation up to date: it shows which version is installed and which ones are available, and from it you update, go back to an earlier version, delete the ones you no longer need, schedule an update and read the release notes. Its **More actions** menu leads to maintenance mode, refreshing the users' screens, the operation history and the updater settings.

It opens from the **version row** at the foot of the sidebar in the 2026 skin, or at the application's `/version-info` address. Only administrators can use it.

<figure markdown="span">
  ![The Version Management window with the installed version and a new one available](../../docs_assets/images/VersionManagement/overview-en.png)
  <figcaption>A new version available (<i>New</i>) and the installed one (<i>Current</i>)</figcaption>
</figure>

!!! info "How the update works inside"
    This page tells what you can do in the window. What the updater does at each step, the permissions it needs in IIS and how to resolve configuration differences are in [Flexygo updater](UpdateFlow.md). On Docker, the window says the installation is updated with its images: see [Updating Docker containers](DockerUpdate.md).

| You want to… | Go to |
|---|---|
| Update now | [Updating to a new version](#2-updating-to-a-new-version) |
| Leave an update for the night | [Scheduling an update](#schedule) |
| Close the application at a given time to work on it | [Maintenance mode](#maintenance) |
| Change what users read while it is closed | [The screen users see](#users-screen) |
| See what was updated, who did it and how long it took | [Operation history](#history) |

---

## 1. The versions

Each version is a card, with a label that says its state and the buttons for what you can do with it:

| Label | What it is | Buttons |
|---|---|---|
| **New** | A published version you have not installed yet. Below, when it was last checked. | **Update** and **Schedule update** |
| **Current** | The installed version, the one running. | **Tests** (the installation's diagnostic tests) and, when the last update left configuration differences, **Conflicts** |
| **Download** | A version you had installed, kept so you can go back to it. | **Switch** and **Delete** |

The **Refresh** button at the top asks the package repository again for new versions. When a button is disabled, hovering over it tells why; for example, while an operation is running or an update is scheduled.

---

## 2. Updating to a new version

1. On the **New** version, click **Update**. If you are told about [removed features](#removed-items), review them before going on.
2. The wizard first checks that the updater is up to date, that the [prerequisites](#prerequisites) are met and that no **files are locked**. If something fails, it says so and stops; if the prerequisites only give **warnings**, you can **Continue**. If one of them is the **custom folder** one, see [Move documents and images out of the custom folder](DocumentsOutsideCustom.md).
3. Then it shows the **progress** step by step: environment preparation, database schema update (DACPAC), deploy new version, verification and version switch. Meanwhile, Flexygo tips show on the right. **Show log** shows the detailed log, with filters by level and by frontend and backend.
4. At the end, the application restarts on the new version. The **Switching version** screen waits for it on its own and reconnects; you do not have to do anything.
5. The result tells how long it took, which version you came from and when it finished.

<figure markdown="span">
  ![Switching version screen while the new version is activated](../../docs_assets/images/VersionManagement/update-switching-en.png)
  ![Update completed result with the duration and the previous version](../../docs_assets/images/VersionManagement/update-result-en.png)
  <figcaption>The switch to the new version and the result</figcaption>
</figure>

An update takes a few minutes: in our tests, about nine. While it runs:

- The application is in **maintenance mode**: you can stay in, and other users see the maintenance page.
- The cards are covered by the **Update to … in progress** notice, and no other operation can start until it ends. Another administrator who opens the window sees who started it and can follow it with **Watch**, but cannot take decisions for you.
- If something fails, the updater leaves the installation as it was and the result says which step failed, with its technical details.

The version you came from stays as **Download**, in case you want to go back to it.

### Resolve prerequisite checks <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #prerequisites }

If the wizard stops before deployment, start with the expanded result. Blocking errors appear before warnings. Select another check’s heading to open its details. Check both **Frontend** and **Backend**, even if they share a server. Shared checks appear on both tabs. Expand the group at the bottom to see which checks passed.

=== "IIS permissions"

    Under **Updater permissions**, read **What was found**. The card identifies the account that ran the check and the operation that failed. In this example the frontend application pool cannot write to its folder or change the IIS configuration. Ask the server administrator to correct the listed permissions for that account, then select **Retry**. If the backend also fails, check its own account.

    ![The frontend fails the updater permissions check and offers Retry](../../docs_assets/images/VersionManagement/prerequisites-permissions-en.png)

=== "Database"

    On **Backend**, open the database structure or data origin check. Each entry identifies the database and table. In this example the origin of `DemoOrders` differs from the one in the package.

    1. Read the explanation and review the sample records. Open **Query** to find the remaining rows in the original database.
    2. When there is an unambiguous solution, **Fix** shows the proposed script. The copy icon only copies the text. Review which rows it would change and back up the database before applying it.
    3. To keep your own variant of a process supplied with the product, create a separate record. Changing the origin of the original record will not protect it during an update.

    ![A changed origin warning with the affected record and the Fix and Query tabs](../../docs_assets/images/VersionManagement/prerequisites-database-en.png)

For a result marked **Blocks**, correct the cause and select **Retry**. If only warnings remain, review their impact and select **Continue**, or **Cancel** and start again after resolving them. If the [.NET 10 runtime](Net10Runtime.md) is missing, install it on the indicated server.

The wizard checks for **locked files** next. Expand the process or session holding the file and verify its path before releasing it. Each process has its own command. Check again once the file is free.

### Removed features: where you are told { #removed-items }

Some versions remove features. Flexygo tells you **before updating**, so that you can check your application does not use them. Where you see it depends on the version you have **installed**: on 10.0, as a warning among the prerequisites; from 10.1 on, in a window you have to confirm.

=== "You are on 10.0"

    You have it in two places:

    **1. When you click Update, among the prerequisites.** The updater shows the **Removed features** warning, the same one in the **Frontend** and **Backend** tabs. It comes folded: **open it to read the list**. It does not block; once you have reviewed it, click **Continue**.

    **2. In the release notes, before you start.** In **Version management**, go down to **Release notes** and open **Deprecated**.

    <figure markdown="span">
      ![The Deprecated section, open, in the 10.1 notes seen from an application on 10.0](../../docs_assets/images/VersionManagement/removed-notes-en.png)
      <figcaption>An application on 10.0 with the <b>Deprecated</b> section open. The picture is from a preview of 10.1, and the notes are in Spanish.</figcaption>
    </figure>

    !!! note "If you did not see any warning"
        As it does not block and comes folded, it is easy to miss. It does not appear either if the updater could not read the release notes, for example with no connection to the package repository. After updating, the list is still in **Release notes**, under **Deprecated**.

=== "On 10.1 or later"

    When you click **Update** or **Schedule update**, a window shows the list. You cannot go on without ticking **I have reviewed the removed items**.

    <figure markdown="span">
      ![Two removed items with Update disabled until the checkbox is ticked](../../docs_assets/images/VersionManagement/removed-update-en.png)
      <figcaption>When updating. Both items are examples.</figcaption>
    </figure>

    <figure markdown="span">
      ![The removed items list next to the scheduled date and time](../../docs_assets/images/VersionManagement/removed-schedule-en.png)
      <figcaption>When scheduling, the same list and the same checkbox.</figcaption>
    </figure>

    - In the version list, a **New** version that removes something carries the tag **N removed** (or **1 removed**).
    - If nothing is removed, nothing is shown.
    - If you see **The removed items could not be checked: the release notes are not available**, you can go on.

The list comes from the "Deprecated:" points in the notes of every version between yours and the chosen one, and is written in Spanish. **The one for 10.1** has two: [.NET 10 on the servers](Net10Runtime.md) and [jQuery 3](JQuery3.md) (2.2.4 is removed in 10.2). If you update a product, the ones in that product's notes are shown: [how to give notice from yours](../../2ProductDevelopment/3ProductManagement.md#dep-notice).

---

## 3. Going back to an earlier version

On a **Download** version, **Switch** goes back to it. It is much faster than updating, because the version is already on the server: in our tests, less than a minute. It also goes through the **Switching version** screen and ends with its result.

<figure markdown="span">
  ![The installed version and the previous one kept as Download, with Switch and Delete](../../docs_assets/images/VersionManagement/downloaded-en.png)
  <figcaption>After updating, the previous version stays as <i>Download</i></figcaption>
</figure>

!!! warning "The configuration goes back to how it was"
    When updating, Flexygo keeps the configuration database as it was before. **Switch** uses that copy, so the configuration changes you made after updating are not kept.

---

## 4. Deleting a version

On a **Download** version, **Delete** removes it from the server to free space. It asks for confirmation and takes a few seconds. The installed version cannot be deleted.

If the deleted version is still published, it shows again as **New**, and you can install it again whenever you want.

---

## 5. Scheduling an update <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #schedule }

Available on **IIS** once the application is on 10.1. **The move from 10.0 to 10.1 cannot be scheduled**: start it by hand with **Update**.

Allow at least one minute before the start. Preparation accepts 0 to 1440 minutes. For example, to start at 02:00 and download the packages at 01:30, enter `30`. The button is disabled on Kestrel. On [Docker](DockerUpdate.md), update the images.

On the **New** version, **Schedule update** (the calendar button next to **Update**) leaves the update for a time with nobody around:

1. **Starts at**: the date and time, in the time zone shown below.
2. **Prepare the version beforehand (minutes)**: how long before it is downloaded and prepared, so the update takes less.
3. If there are [removed items](#removed-items), review the list and tick the checkbox. Click **Schedule** and confirm.

<figure markdown="span">
  ![Schedule update dialog with the date and the preparation minutes](../../docs_assets/images/VersionManagement/schedule-en.png){ width="520" }
  <figcaption>Scheduling the update to a version</figcaption>
</figure>

From then on, a band says when it starts. **Manage** opens its state, with **Reschedule** to change the time and **Cancel schedule** to call it off. While an update is scheduled you cannot update or switch versions by hand.

<figure markdown="span">
  ![Band Update to the version starts in 13 hours](../../docs_assets/images/VersionManagement/schedule-banner-en.png)
  ![Scheduled update window with Reschedule and Cancel schedule](../../docs_assets/images/VersionManagement/schedule-manage-en.png){ width="520" }
  <figcaption>The band of the scheduled update and its state</figcaption>
</figure>

What happens at that time, what happens if something prevents it and how administrators are told: see [Scheduling an update](UpdateFlow.md#scheduling-an-update-101).

---

## 6. The release notes

Under the versions, **Release notes** tells what each one brings:

- When there is a newer version, **What you get by updating**: what the versions you are missing bring.
- When you are up to date (**Up to date**), **What … brought**: a summary with the highlights, the **new features** and the **fixes**, with the ones new since the last build marked **New**.
- **Version history** unfolds the notes of the earlier versions, with **Notes** to open each one.

<figure markdown="span">
  ![Release notes with the version history unfolded](../../docs_assets/images/VersionManagement/release-notes-en.png)
  <figcaption>The release notes, with the version history unfolded</figcaption>
</figure>

---

## 7. More actions { #more-actions }

The three-dot button next to **Refresh** opens **More actions**. A red dot on it says maintenance mode is on; a dot of another colour, that a maintenance is scheduled.

<figure markdown="span">
  ![More actions menu with Maintenance mode, Refresh screens, Operation history and Settings](../../docs_assets/images/VersionManagement/more-actions-en.png){ width="360" }
  <figcaption>The More actions menu</figcaption>
</figure>

### 7.1 Maintenance mode { #maintenance }

Closes the application to users while you work on it. It is also in 10.0. Whoever turns it on stays inside; everyone else sees the maintenance page.

**To close it at a given time:**

1. In **When should it start?**, choose **Schedule** (or **Start now**).
2. In **Start date and time**, set when it closes, in the time zone shown underneath.
3. Write the **Message for users**, for example what time you will be back.
4. Click **Activate** and confirm.

!!! warning "There is no end time: you open it again"
    Maintenance goes on until an administrator clicks **Deactivate**. The return time you write in the message is only for information.

A banner in **Version management** reminds you that it is scheduled or on. With **Manage** you can **Reschedule**, **Cancel schedule** or, once it has started, **Deactivate**.

<figure markdown="span">
  ![Maintenance mode with Schedule selected, the start date and the message for users](../../docs_assets/images/VersionManagement/maintenance-schedule-en.png){ width="520" }
  ![Maintenance scheduled for 28 December at 02:00, with Reschedule and Cancel schedule](../../docs_assets/images/VersionManagement/maintenance-scheduled-en.png){ width="520" }
  <figcaption>Scheduling the closing at 02:00 and how it looks afterwards</figcaption>
</figure>

**If you close the browser during maintenance**, sign in at the application's `/account/login` address. Another administrator can also sign in there and open `/version-info` to turn it off.

#### The screen users see { #users-screen }

- **The message** is changed in the panel itself, up to 280 characters. **This is what users will see** shows the result.
- **The look** (colours, logo) is changed with a style sheet in `custom/css/views/maintenance/maintenance.css`. The customisation folders are explained in [Assets customization](../../2ProductDevelopment/6Customization.md).

<figure markdown="span">
  ![Maintenance page with the text We will be back at 3:00](../../docs_assets/images/VersionManagement/maintenance-users-en.png)
  <figcaption>What a user sees while the application is closed</figcaption>
</figure>

Updates and version switches put the application in maintenance on their own while they run; that maintenance cannot be turned off by hand and goes away when they end. If you had also closed the application yourself from here, your closure is separate: when the update ends, click **Deactivate**.

### 7.2 Refresh screens

Forces the connected sessions to **reload their screen**, for example after changing something in the configuration they must see now. Choose **All users** or **Specific users**, looking them up among the connected ones, and **Refresh**. It asks for confirmation, because whoever has unsaved changes may lose them.

<figure markdown="span">
  ![Refresh screens panel with All users and Specific users](../../docs_assets/images/VersionManagement/refresh-screens-en.png){ width="520" }
  <figcaption>Refreshing the screens of the connected users</figcaption>
</figure>

### 7.3 Operation history { #history }

Lists the latest updates, switches and deletions of versions, newest first, with who started them, when, how long they took and how they ended. Scheduled updates that did not go through are also listed here, with the reason.

Click one to see its result and, with **Show log**, its full log, with filters by level (*Debug*, *Information*, *Warning*, *Error*, *Critical*), by frontend and backend, and a search box. **Back to history** returns to the list. **Clear history** deletes every operation and its logs.

<figure markdown="span">
  ![Operation history with completed updates and deletions](../../docs_assets/images/VersionManagement/history-en.png)
  ![An operation of the history with its filterable log](../../docs_assets/images/VersionManagement/history-log-en.png)
  <figcaption>The history and the log of an operation</figcaption>
</figure>

### 7.4 Settings { #settings }

Opens the list of updater settings, which are changed like any other Flexygo setting. The main ones:

| Setting | What it is for |
|---|---|
| **AutoUpdateEnable** | Turns on the search for new versions. |
| **AutoUpdateBeta** | Allows updating to beta versions. |
| **AutoUpdateCheckInterval** | Every how many seconds new versions are looked for. |
| **AutoUpdateURL**, **AutoUpdateNugetUser** and **AutoUpdateNugetPassword** | The package repository the versions are downloaded from, and its credentials. |
| **AutoUpdatePackageNamespace** | The base name of the packages: `Flexygo`, or your product's when it publishes its own. |
| **OverrideUpdateVersion** | Fixes the version offered, instead of the latest published. |
| **UpdaterPrerelease** | Makes the updater itself download its beta versions too. |
| **UpdaterLogTableRowLimit** | Above how many rows a log table of the configuration database gives a warning in the update prerequisites, because rebuilding a very large table can time out. `0` turns the check off. |

**MaintenanceMode** keeps the state of maintenance mode: do not change it by hand, use the panel of section 7.1.

<figure markdown="span">
  ![List of the updater settings](../../docs_assets/images/VersionManagement/settings-en.png)
  <figcaption>The updater settings</figcaption>
</figure>
