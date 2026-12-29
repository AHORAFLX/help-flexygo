# What to check in each version

Everything to check before updating is here, **ordered by version**. This is the only page you need, even if you skip several versions at once.

!!! info "How to use it"
    Check the versions **later than the one you have installed**, up to and including the one you are going to install. For example, from 10.0 to 10.1, only **Version 10.1**; from 1.4 to 10.1, **Version 10.0** and **Version 10.1**.

There are also two **recommendations** that apply to any version and make the update take less time: [move documents out of the custom folder](DocumentsOutsideCustom.md) and [keep the log tables tidy](LogTables.md).

## In any update { #always }

| What to check | When it affects you |
|---|---|
| [Prerequisites, permissions and database checks](VersionManagement.md#prerequisites) | If the wizard shows errors or warnings |
| [Notices and removed features](VersionManagement.md#removed-items) | If you are about to update now or schedule an update |

## Version 10.1 { #version-10-1 }

The detail of each point is further down or in its guide.

| What to check | When it affects you |
|---|---|
| **Required.** [.NET 10 on the servers](Net10Runtime.md) | Always on IIS servers, and if you build a product. Not needed on Docker |
| **Required.** [`<i/>` tags and your own jQuery code](JQuery3.md) | If your product has its own JavaScript, templates or HTML |
| **Required.** [Security improvements that may need changes](SecurityChanges.md) | If your product has its own processes, permissions, screens or integrations |
| **Required.** [SQL Server 2017 or later](#3-configuration-and-deployment) | If the SQL server is older than SQL Server 2017 |
| [Libraries no longer included](#removed-libraries) | If your code uses SheetJS, pdfmake, lodash or another one on the list |
| [Configuration changed through SQL](#configuration-by-sql) | If something of yours writes directly to the configuration database |
| [Hidden or read-only fields an integration writes](../../Help/Programming/WebAPISecurity.md#fields-not-allowed) | If an integration creates or changes records |
| [Embedded processes with C# 14](#5-for-product-developers) | If you have embedded C# processes |

## Version 10.0 { #version-10-0 }

| What to check | When it affects you |
|---|---|
| [Moving to the current version by reinstalling](#reinstall-1x) | If your application is on 1.0, 1.1 or 1.2 |
| [How the notices look on 1.3 or 1.4](#earlier-version) | If your application is on 1.3 or 1.4 |
| [Process calls through the WebAPI](#1-integrations-through-the-webapi) | If you have integrations that run processes with `/webapi/exec` |
| [Columns an integration reads](#only-the-defined-properties-are-served) | If an integration reads columns that are not properties of the object |
| [Reverse proxy and IP lockout](#ip-lockout-after-failed-token-attempts) | If the application is behind a proxy or a load balancer |
| [Your own administration pages](#node-security-and-page-security) | If you created pages that only an administrator should see |
| [Your own style sheets, interface and logo](#4-moving-a-profile-from-flexy2022-to-skin2026) | If you are going to move users from flexy2022 to skin2026 |
| [Your own code on calendars, forms or icons](#5-for-product-developers) | If your product has custom JavaScript or CSS |

---

## Coming from an earlier version { #earlier-version }

What happens when you click **Update** depends on the version you have installed:

| Installed version | What happens when updating | What to do |
|---|---|---|
| **1.0** | A window titled **Unknown Error** is shown, with no text inside | It cannot be updated from this screen: [reinstall over your database](#reinstall-1x) |
| **1.1 and 1.2** | **Update failed** is shown, with `install.map.json not found` in the details. **Retry** gives the same error | It cannot be updated from this screen: [reinstall over your database](#reinstall-1x) |
| **1.3 and 1.4** | The wizard stops **once**, with the [notices](VersionManagement.md#removed-items) in red and the title **Some checks have failed** | **It is not an error**: read them and click **Retry** to go on |

<figure markdown="span">
  ![Flexygo notices in red on a 1.4 application, with the text "Read them and click Retry to go on. It is not an error"](../../docs_assets/images/VersionManagement/notices-1x-retry.png)
  <figcaption>A 1.4 application. The notices ask you to read them and click <b>Retry</b>. The picture is from a preview of 10.1.</figcaption>
</figure>

On 1.3 and 1.4, the notices are not repeated after clicking **Retry**. If something is still in red, that does have to be solved. If you leave and come back more than an hour later, the notices are shown again.

### A 1.4 application stays on "Update in progress" { #update-in-progress }

Sometimes the window stays on the same step and does not move, without saying anything:

1. If a few minutes go by with no change, **reload the page** and go back to **Version Management**.
2. If your version is still 1.4, start the update again.
3. If it happens again, check that the server has the [.NET 10 Hosting Bundle](Net10Runtime.md).

If a step turns **red**, click it: the reason is there. **Cancel** takes you back to the version list, and the application stays on the version it had.

### If the update of a 1.3 application fails { #fallo-1-3 }

The application goes back by itself to the version it had, but the 1.3 screen does not always explain it well:

| What you see | What to do |
|---|---|
| The tab stays **blank** | **Reload the page**, sign in and go back to **Version Management** |
| A red message that disappears after a few seconds | It says the reason; for example, a folder that another program had open. Close it and start the update again |
| **Object reference not set to an instance of an object** while checking the requirements | Click **Retry** |

### Moving from 1.0, 1.1 or 1.2 to the current version { #reinstall-1x }

The updater of these versions looks for a file that the current packages no longer carry. That is why it fails before it starts: your application does not change and still opens as before. Trying again does not help.

<figure markdown="span">
  ![The "Update failed" window on a 1.2 application, with "install.map.json not found at expected path" in the details and the Cancel and Retry buttons](../../docs_assets/images/VersionManagement/update-failed-1x.png)
  <figcaption>A 1.2 application. Click <b>Cancel</b> to go back to the version list.</figcaption>
</figure>

To move to the current version, install it **in a new folder** with the installer and give it your database. The configuration wizard looks at its version and, if it is an earlier one, offers to update it.

!!! danger "Do not uninstall the old application from the installer"
    **Uninstall** [deletes the configuration database](../1Installer/Uninstall.md#confirmation) of that application. It is the same one the new application is going to use, so both would be left without it, even if you do it once you have finished.

!!! warning "Rehearse it with a copy first"
    Go through all the steps once with the databases restored **under another name**, and check your application there. Then repeat it with the real ones.

#### Before you start

- **If the product is yours**, you first need a version built with Flexygo 10: the installer installs the packages you publish. Start by [updating your product](../../2ProductDevelopment/3ProductManagement.md); moving on from 1.2 has its own [migration guide](../../2ProductDevelopment/4Migration131.md).
- **Check the server**: [SQL Server 2017 or later](../SystemRequirements.md) and the .NET Hosting Bundle the new version needs.
- **Read the rest of this page** and [the security changes](SecurityChanges.md). The installer does not show the notices the updater shows.

#### Step by step

1. **Tell the users and stop the old application** in IIS: its site, or the application pools of the Frontend and the Backend. Do not start it again on the updated database.
2. **Take the backups**, and check that they can be restored:
    - the configuration database;
    - **every** data database of the product: the wizard may update them directly, without backing them up first;
    - the whole Frontend and Backend folders, with their `conf` folder.
3. **Install the new version.** In the installer, choose your product and go to [Deployment](../1Installer/Deployment.md). Enter a **new physical directory** and a site or virtual directory the old application does not use. When it finishes, click **Open application**.
4. **Give it your configuration database.** In [step 2 of the wizard](../2ConfigWizard/Configuration.md#2-configuration-database), type the server and the name of the database the old application used and click **Check**. It has to say **An update is available**. Click **Update and use**.
    - If it says **It will be created**, the server or the name are not yours: correct them and do not go on until it finds the database.
    - If the update fails, click **View details**: the reason is there.
5. **Give it the data databases**, [one by one](../2ConfigWizard/Configuration.md#4-data-databases), also with their usual names. Finish with mail.
6. **Copy what is yours** from the old folders to the new ones. None of this is in the database:
    - the `custom` folder of the Frontend (inside `wwwroot`) and the one of the Backend;
    - your own files outside `custom`, such as documents or images;
    - the changes you made to `web.config`;
    - your own values in `conf`. Type them into the new files, without replacing those files with the old ones.
7. **Restart the application and sign in** with your usual user. Go through the [checklist](#version-10-0), your screens and your data.
8. **Switch the address** when everything is right: move the site or the name that users and integrations use to the new application. Then correct `FrontendEndpoint` in the Backend's `conf` and `BackendEndpoint` in the Frontend's, if their address has changed ([what each one is](../2ConfigWizard/AppSettingsReference.md)).

**If something goes wrong**, stop the new application, restore the backups of **all** the databases and start the old one.

**To retire the old one**, remove its site and its application pools in IIS Manager and keep its folders until you no longer need them. From then on, the application is updated from [Version management](VersionManagement.md).

---

## 1. Integrations through the WebAPI

### An object's processes are called with their object

A process defined on an object always runs **through that object**: `POST /webapi/exec/{Process}/{Object}/{id}`, or `POST /webapi/exec/{Process}/{Object}?filter=…` for the collection. Called without the object, it answers `400`; so does a collection without `filter`. Processes that hang from no object are called as before.

Refusals now have their own status (`403` for the role, `404` if the record does not exist, `409` if its state does not allow it) instead of a `500` or a `200` with the error inside. The details and the "before and now" table are in [WebAPI security](../../Help/Programming/WebAPISecurity.md).

!!! warning "If you generate the client from the OpenAPI"
    Each token's OpenAPI only announces what its role can see or run, paging starts at 0 and the operations have their own names. **Regenerate the client** after updating.

### Only the defined properties are served

The **`WebAPI_OnlyDefinedProperties`** setting comes **on** (also when it is missing from the settings table): the WebAPI and the MCP server return only the object's **defined properties** and its keys, in lists, records, insert schemas and the OpenAPI. Before, they returned every column of the table, property or not.

If an integration reads a column that is not a property, define it as a property of the object or, if there is no other way, set the option to `false`.

### IP lockout after failed token attempts

**50 failed `POST /token` attempts in 60 seconds** from the same address lock it out, **in the whole application** (sign-in page included) and **with no end date**: it stays locked until an administrator removes the row in **IP Lockouts**. A user that does not exist, a wrong password and an invalid `refresh_token` count. Every failure is written to the WebAPI log.

| Setting | Default | `0` |
|---|---|---|
| `WebAPI_MaxFailedTokenAttempts` | `50` | turns the lockout off |
| `WebAPI_FailedTokenInterval` | `60` (seconds) | turns the lockout off |

!!! danger "Behind a proxy, declare the proxy"
    If the application is behind a reverse proxy or a load balancer that is not in `ForwardedHeaders:KnownProxies`, every request arrives with **the proxy's IP**: an integration with an expired password locks out **every user**. Configure it as explained in [Deployment behind a reverse proxy](../6ReverseProxy/index.md).

    And if the Frontend and the Backend are on different machines, both need the same `JwtSettings:SecretKey`: the Frontend uses it to sign the client's real IP.

### Other changes an integrator notices

- **Validated filters.** A `filter` with comments (`--`), `;` or unclosed brackets or quotes answers `400`. A role's collection filter always applies to the rows; if it cannot be applied, the request fails instead of being served unfiltered.
- **Dates.** Inserts and edits through the WebAPI read and write the date as it is stored in the database, with no time-zone conversion. `GET /webapi/context` gives the server's time zone (`serverTimeZone`, `serverUtcOffset`). Check the clients that compensated for the time zone.
- ***OnChange* processes.** On an insert through the WebAPI, a property's change process runs even if the property has no dependents.
- **Hidden or read-only fields.** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> An insert or an edit that writes a field the role cannot see or change answers `403` and saves nothing. [How it looks and how to fix it](../../Help/Programming/WebAPISecurity.md#fields-not-allowed).
- **Licence.** The WebAPI's data operations require a valid licence.

---

## 2. Security and access

### Node security and page security

The security of a menu **node** only decides whether **the shortcut is shown**: the page it opens can still be opened by typing its address. For one of your administration pages to be seen by nobody else, set **page security** as well (`allUsers` without permission). Administrators and designers bypass that check.

### Screens for administrators only

**Change profile** in the user menu is only shown to administrators, and develop mode only to designer roles. The global search over system objects (objects, pages, processes…) is only offered to administrators and designers: what a regular user should search for is configured in their searches.

### Process security

An object-and-process rule on an object the process is **not linked to** stops applying: the process's general rule is used.

The **general** rules are new: they are set per process (by role, user or faculty) and also protect the processes that hang from no object. Without general rules, each process behaves as before.

### Other changes

- **Role and permission changes** apply within a few seconds, without the user signing in again.
- **The after-sign-in process** (`AfterLoginProcess`) runs only once and, if it fails, the user still gets in and sees the error. If you relied on it to stop the sign-in, review it.
- **Account lockout**: it is configured with `UserLockoutMaxFailedAttempts` and `UserLockoutMinutes` (5 and 5). The user's `LockoutEndDateUtc` property is renamed **`LockoutEnd`**: change it in your templates or code.
- **Live notices of inserts and changes**: an object with `InsertTriggerEvent`, `UpdateTriggerEvent` or `DeleteTriggerEvent` turned on **starts notifying**; before, those columns had no effect.
- **A module security condition that fails** no longer leaves the page blank: the module is hidden and the error is written to the log.

---

## 3. Configuration and deployment

| What | Now | What to do |
|---|---|---|
| SQL server | The minimum requirement is **SQL Server 2017** or later | Update the SQL server before updating the application. See [System requirements](../SystemRequirements.md) |
| The servers' .NET | From 10.1 on, Flexygo runs on **.NET 10** | Install the .NET 10 Hosting Bundle before updating. See [Install .NET 10 before updating to 10.1](Net10Runtime.md) |
| Configuration file | `appsettings.{Environment}.json` is loaded; `appsettings.Development.json` is not published | Check which file holds your configuration |
| Updater packages | In `C:\ProgramData\Flexygo\Packages` (`FLEXYGO_PACKAGES_ROOT` wins if it exists) | Permissions and space on the new path |
| Maintenance mode | It is turned on from the application's panel and keeps everyone out except the administrator who turned it on. The system processes `EnableMaintenanceMode` and `DisableMaintenanceMode` are withdrawn | If you called them from a button or an integration, use the panel |
| Upload size | Up to 2 GB in Kestrel, IIS and `web.config` | Check the proxy's limit, if there is one (in nginx, `client_max_body_size`) |
| Static resources | Compressed and with long caching; the address changes with the content | Check the cache of a CDN or proxy |
| News on the sign-in page | They are fetched from an external service | Without internet access, set `DisableNews` to `true` |

**New scheduled tasks.** The update adds three tasks that start on their own:

- **Webhook sending** (`flxWebhookDispatcher`, every minute): sends the pending notices to external systems and retries those that failed. It only does something if you have set up outbound webhooks.
- **Task escalation** (`flxTaskEscalation`, every 5 minutes): approval tasks that go past their deadline are escalated to the person named; if they name no one, they expire.
- **Health watch** (`HealthWatch`, every 15 minutes): checks the same as the health panel (machine, SQL Server, databases, backups, Frontend…) and, if something is in alarm or warning, notifies the administrators in the bell. Alarms also by email, if there is an email account configured. Each notice is sent only once and is not repeated for a week.

Check that the email account is configured if you want to receive the alarms.

### The configuration is not changed with SQL <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #configuration-by-sql }

**Do not change the configuration by writing directly to its database.** Pages, modules, processes, objects and settings are changed from the Flexygo screens.

From 10.1 <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> on, Flexygo keeps that configuration in the server's memory to answer faster. A change made with SQL, by hand or from a process of your own, stays in the database but **is not seen in the application**, not even when the page is reloaded with F5.

If somebody has done it anyway, an administrator has to reload the server's cache:

- **Skin 2026:** **Quick access** → **Reload cache**.
- **Flexy 2022:** tools menu → **Reload Cache**.

Check whether your product has processes or jobs that write to the configuration tables.

---

## 4. Moving a profile from flexy2022 to skin2026

Updating **does not change anyone's skin**: every user keeps their profile. **New installations** start in skin2026, and a new user inherits the skin of whoever creates them. When you decide to move a profile to skin2026, check this:

1. **Your own style sheets.** The sheets you registered for the flexy2022 skin in **Skins_Css** are not loaded in skin2026, and there is no warning. Whatever must be seen in both skins goes to **Plugins** as CSS (type `1`).
2. **Your own interface.** skin2026 uses its own menus (*Main Menu 2026*, *Work Area 2026*) and has no logo or script of its own. The easy way is to create a 2026 interface copied from the factory one and move your **nodes**, your **logo**, your **script** (the global functions your templates call) and your **style** to it.
3. **Logo.** With the sidebar folded, skin2026 looks for a `<name>-mini.<ext>` next to your logo; if it does not find one, it uses the logo scaled down. The dark variant is looked for as `<name>-dark.<ext>`.
4. **Nested CSS.** A sheet of yours with nesting (`&`) works, but it is served **unminified**. If weight matters, write it without nesting.

### What also changes in flexy2022

Some pieces were fixed in both skins and now bring out of the box what you may already have done by hand in your sheets. If you see a duplicated border or effect, **remove your patch**:

| Piece | What changed |
|---|---|
| Easy info | Common card structure; the card is asked for with `mode="card"` in the module parameters, and values are shown as text (the HTML returned by the SQL is no longer interpreted). See [Easy info](../../Help/Modules/EasyInfo.md#0-when-updating-a-product) |
| Calendars | FullCalendar 6, with a look similar to the previous one. See [Calendars with FullCalendar 6](../../Help/Modules/SchedulerCalendarV10.md) |
| Lists | Group by any column; the actions column stays in front |
| Default record views | At the top, the pending decision card, only when the record has one |

!!! danger "Easy info: the HTML returned by the SQL is no longer interpreted"
    An easy info's values are written as **text**. If the SQL of an existing easy info returns HTML (tags, styles, icons), the code will now show instead of the formatting, and the card can break. Check your easy info SQL before updating: what changes and what to do, in [Easy info · When updating a product](../../Help/Modules/EasyInfo.md#0-when-updating-a-product).

---

## 5. For product developers

- **Tell the people who use your product** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>: Flexygo's notices reach them on their own, so you do not have to repeat them. Use your notes to tell them what changes or is removed in **your** product. [How to do it](../../2ProductDevelopment/3ProductManagement.md#dep-notice).
- **Calendars**: they move to FullCalendar 6. What changes and how to migrate your own code, with examples, in [Calendars with FullCalendar 6](../../Help/Modules/SchedulerCalendarV10.md#0-when-updating-a-product).
- **Charts:** the ECharts module is the recommended one from now on. Move your charts to it following [Charts with ECharts](../../Help/Modules/ECharts.md#0-when-updating-a-product); the old module may be withdrawn in a future version.
- **C# 14 in processes and views** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>: embedded processes (C# code saved in the configuration) are compiled with C# 14; before, with C# 10. Views recompiled at run time also use C# 14; before, C# 12. What already compiled still compiles, with one exception: in C# 14, `field` inside a property's `get` or `set` is that property's backing field. If your process reads a member of its own called `field` there, it no longer compiles and the error (CS9258) says to write `this.field` or `@field`. Change it that way and save the process again.

| What | Before | Now | What to do |
|---|---|---|---|
| Forms (only your own code that touches their grid) | gridstack 0.2.5 (`data-gs-*`, `$(…).gridstack()`) | gridstack 12 (`gs-x`, `gs-y`, `gs-w`, `gs-h`, `GridStack.init`). Configured forms adapt on their own; below 768 px they go to one column | If your code touches the form's grid, look for `data-gs-`, `.gridstack(` and `gridstack-flexygo` |
| Font Awesome | 4.5 | 7 with v4 compatibility: `fa fa-*` still works | Check the CSS that adjusts icon widths (they now have a fixed width) |
| `flexygo.debug` | Reached everyone | Designers only | Check that it exists before using it: `if (flexygo.debug && flexygo.debug.isDevelopMode())` |

### Libraries no longer included <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #removed-libraries }

If your code uses any of these libraries, include it in your product, in a version with no known vulnerabilities:

| Where | No longer included | What to do |
|---|---|---|
| Browser | SheetJS (`XLSX`), pdfmake, jsPDF-AutoTable, lodash, mxGraph and Swagger UI | Add the library to your product and register it in **Plugins** |
| Browser | pdf.js is only loaded when signing a PDF | If you use it on another screen, add your own copy and register it in **Plugins** |
| .NET packages | `Ardalis.ApiEndpoints`, `Abp.Web.Common`, `System.ServiceModel.Duplex`, `System.ServiceModel.Federation`, `System.ServiceModel.NetTcp` and `System.ServiceModel.Security` | Add the reference to the project that uses it |

---

## 6. Export as project

**Export as project** (new, administrators only) generates from the installed application a zip with everything needed to keep developing it as a project: configuration, static files and DLLs always travel.

- **`custom` folder:** you choose which folders and files are included, seeing the size of each one. The document and image repositories, the folders the application writes while it runs and anything over 100 MB come unticked to start with.
- **Disk space:** the zip is written to the server's disk, and before that it is checked that there is room.

Check the `custom` selection before clicking **Export**. The complete guide is in [Export the application as a project](../../2ProductDevelopment/8ExportProject/2Reference.md).
