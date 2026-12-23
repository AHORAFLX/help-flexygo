# Version 10.1

Before you update from 10.0 you only have to prepare two things:

1. **[Install .NET 10](../../1Deployment/3Updater/Net10Runtime.md)** on the servers. Version 10.1 does not start without it. With Docker you do not need to: the images already include it.
    - If you build your own product, also install the [.NET 10 SDK](../../1Deployment/3Updater/Net10Runtime.md#sdk-10) where you build.
2. **[Adapt your code to jQuery 3](../../1Deployment/3Updater/JQuery3.md)** if your product has its own JavaScript or templates.

Then update from [Version management](../../1Deployment/3Updater/VersionManagement.md). The updater makes the backups and, if something fails, goes back to the previous version. With Docker you update [as usual](../../1Deployment/3Updater/DockerUpdate.md).

When you update from 10.0 you will see a warning with the [features that 10.1 removes](../../1Deployment/3Updater/VersionManagement.md#removed-items). If your product uses less common features, also see [what changes when updating](../../1Deployment/3Updater/UpgradeNotes.md).

## Problems you may find on the server { #server-101 }

For whoever administers the server. **These are not steps to do beforehand**: if your 10.0 already works well on that server, you normally do not have to touch anything. They are the two most common problems and how to solve them from the start.

!!! warning "There is a proxy in front and it does not let WebSockets through"
    **What you notice:** the application opens from outside, but real-time notices do not arrive or the connection is lost, while inside the server it works well.

    **What to do:** allow WebSockets on the proxy (Apache, nginx, IIS with ARR or a WAF). The guide has [how to check it and the settings for each proxy](../../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md), also if IIS is on `https`.

!!! warning "IIS does not let PUT and DELETE through, or blocks the application"
    **What you notice:** the application does not open and returns **500.19** with code **0x80070021**, or it opens but editing and deleting through the WebAPI returns **405**.

    **What to do:** allow the `modules` and `handlers` sections in IIS, and remove WebDAV from the application. The guide explains [how to do it for your site or for the whole server](../../1Deployment/IisWebDav.md).

## Highlights

### Health and resources { #health-101 }

Open **Admin → Environment → Health and resources** and select an alert to identify the database or job to investigate. For example, if the last full backup is over 30 hours old, check when the last run finished. If a cleanup job is disabled, check how many rows are waiting.

![Alerts for an old backup and a disabled cleanup job](../../docs_assets/images/HealthPanel/backup-cleanup-en.png)

If an operation would leave less than 15% free space, review the proposed scope or free up space. Both the health and configuration panels also support the 2022 skin.

Go straight to what you need:

- [Alarms and warnings](../../Help/Administration/HealthPanel.md#health) for the machine, SQL Server and the backups
- [Metrics](../../Help/Administration/HealthPanel.md#metrics): where the time goes
- [Locks, slow queries and indexes](../../Help/Administration/HealthPanel.md#investigate)
- [Connected users](../../Help/Administration/HealthPanel.md#live-users)
- [Resource calculator](../../Help/Administration/HealthPanel.md#calculator): which server you need

### Schedule an update { #schedule-101 }

Once 10.1 is installed, you can schedule the updates that follow:

1. In **Version management**, select the target version and choose [**Schedule update**](../../1Deployment/3Updater/VersionManagement.md#schedule). Check the date and time. A banner then shows when it starts: use **Manage** to change the time or cancel the schedule.
2. Review the [removed items](../../1Deployment/3Updater/VersionManagement.md#removed-items) and their removal versions before confirming.
3. At the scheduled time, the updater checks the [prerequisites](../../1Deployment/3Updater/VersionManagement.md#prerequisites). Check the updater's permissions and inspect the affected records before applying a database fix.

![Target version, date and removed features when scheduling](../../docs_assets/images/VersionManagement/removed-schedule-en.png)

The version is prepared in the background. Maintenance mode starts when the update begins. A prerequisite error stops the attempt. If only warnings remain or file locks persist after retries, the person who scheduled the update has **10 minutes** to take over. [Check the update steps, notifications and cancellation](../../1Deployment/3Updater/UpdateFlow.md).

In the same window you can [close the application at a given time](../../1Deployment/3Updater/VersionManagement.md#maintenance), [change what users read](../../1Deployment/3Updater/VersionManagement.md#users-screen) and see in the [history](../../1Deployment/3Updater/VersionManagement.md#history) what was done and how long it took.

### .NET 10 and product compatibility { #net-101 }

Run `dotnet --list-runtimes` on every frontend and backend server. Look for **Microsoft.AspNetCore.App 10.0.x**. On IIS, check the [.NET 10 Hosting Bundle](../../1Deployment/3Updater/Net10Runtime.md) before starting the updater.

If the check finds only earlier versions, the update stops. Install the missing runtime and click **Retry**. In the example, the frontend has versions 8 and 9.

![The updater blocks the update because the frontend lacks .NET 10](../../docs_assets/images/Versions/Version10_1/runtime-en.png)

10.1 updates server dependencies, including the cryptography library, and browser plugins. It also adds protection for PDF signing. If you customise the interface, check **jQuery Migrate** warnings in the console and close tags in your templates, for example `<i></i>`. Flexygo ships jQuery 3.8.0. The emergency option to switch back to 2.2.4 goes away in 10.2. [Adapt your project to jQuery 3](../../1Deployment/3Updater/JQuery3.md).

## Installation, updates and deployment { #install-101 }

- **Databases.** The [wizard](../../1Deployment/2ConfigWizard/Configuration.md) distinguishes a missing database from an access failure. You can reuse an existing configuration, and databases that are already configured show as done. If the package source cannot be read, the wizard lets you enter another one. Check the validated target before deploying a model to an existing database such as an ERP database.
- **Progress.** Follow the database update by phase and table. Configuration copy checks are faster and tables without user changes skip detailed comparison. Translations, static data, configuration and screens also load faster.
- **Preparation.** [UpdaterWarmup](../../1Deployment/3Updater/UpdateFlow.md) prepares the next version at 01:00 and logs the outcome. Its description is available in Catalan, French, German, Italian, Portuguese and Spanish. The updater can update itself and complete lengthy preparations beyond the usual timeout.
- **Updater configuration.** Reading the full configuration requires an administrator session or the service token. Only that token allows applications to exchange the package feed and its options. Installers omit test configuration.
- **Docker.** With Docker you update [as usual](../../1Deployment/3Updater/DockerUpdate.md). The maintenance page keeps your branding and tells users that it reloads automatically.
- **IIS.** The application finds its files after updates and starts with inherited ASP.NET settings such as impersonation. Jobs stop on restart or update. If a job fails to start, check the log. [Deployment troubleshooting](../../4Troubleshooting/1Deployment.md).
- **Monitoring.** Query [`/health`](../../1Deployment/Architecture.md) even during maintenance. A 200 response means the frontend, backend and both databases are available. A 503 identifies the failing component. Reconnection also works behind an HTTPS proxy.
- **Products.** When [exporting](../../2ProductDevelopment/8ExportProject/2Reference.md), check the SDK path and version and whether to include the model from the product connection. The ERP database cannot be selected. The 10.1 template frontend starts correctly. Built-in processes and views recompiled at runtime support C# 14.

## Configuration and sign-in { #settings-101 }

- **Settings.** Administrators can [view and edit application settings](../../Help/Administration/AppSettings.md). Saving is immediate again with caching off. Manage connections outside that panel. If the configuration file is read-only, Flexygo starts and tells administrators how to fix it. Check [what `encrypt` does](../../1Deployment/2ConfigWizard/EncryptedSettings.md) in the configuration file.
- **Diagnostics.** In the System group, `BackendCallTimeoutSeconds` changes the backend call timeout in seconds without a restart. An invalid or missing value gives a 10-minute limit. Telemetry sends both diagnostic and product logs again.
- **Mail.** System mail, the mail the application itself sends, now supports [OAuth with Microsoft](../../1Deployment/2ConfigWizard/Microsoft365Mail.md) as well as a user and password. Automated security messages and mentions are marked to prevent automatic replies and duplicate tickets. Use [`AutoSubmitted`](../../Help/Information/MailAccountsSettings.md) in `SendTemplateMail` for your own notifications.
- **Home.** The data collection notice, origin selector, tour and release news appear in sequence. After closing the tour, open the news in the version row, including patches and betas. Health, Version and Licence cards keep their content while refreshing.
- **Authentication.** The offline app supports Microsoft sign-in without opening the web app. LDAP validates the password against the directory. For [two-step verification](../../Help/Information/MFA.md), confirm your mobile number to receive codes by SMS. Request another code if delivery fails.
- **Accounts and messages.** Only accounts that share an email address prompt for the username. When you create a user, the message says which value is wrong. Messages distinguish access denied from missing pages or modules. Preferences are retained. Fixes cover new record titles, outbox attachments and missing module and process settings.

## Application design { #design-101 }

- **Control panel.** [Filter by origin and project](../../Help/Administration/ControlPanel.md), select a new table’s schema and configure the collection from its object. Replace field placeholders before saving a description. Quick access also lets you generate scripts.
- **Live configuration.** In `Development`, enable [`FlexygoDev:LiveConfig:Enabled=true`](../../Help/Administration/ControlPanel.md#live-101) to apply detected designer or SQL changes on the next request. The option is off by default. Saving data keeps the configuration cache intact.
- **Page values.** [Formats](../../Help/Templates/Formats.md), icons, fallback values, `switch` and `isnull` resolve when filling list and menu values. `fromnow` and `tonow` keep the correct time across time zones. Searches, filters and conditions accept quotes, accents and braces.
- **Forms.** [Create a filter in the object wizard](../../Help/Modules/ObjectFilters.md#wizard-101) and choose its properties and buttons. Resize fields after adding, removing or moving them between tabs. Errors show the appropriate translated validation message.
- **Scripts.** You can reopen pages using `let` or `const`, [await a process](../../Help/Programming/CommonFunctions.md#await-101), suppress its messages and find a module by name. Scripts and the table editor display numbers and dates using the user’s culture.
- **2026 skin.** Designers enter development mode at sign-in. Right-click to edit the menu or [place modules](../../Help/Administration/Skin2026.md#placement-101). You can also drag modules and change the layout. **Ctrl+Shift+M** requires design permission. In the tour editor, markers follow scrolling and show module IDs. A line indicates where the step will go.

## Integrations and data { #integrate-101 }

- **WebAPI.** When creating a record over WebAPI, [omit properties](../../Help/Programming/WebAPI.md#values-101) that should receive their default. Views accept empty parameters and calculate counts with subqueries, custom ordering and module filters.
- **Databases.** [Empty stored procedure parameters](../../Help/Programming/CustomStored.md#null-101) become `NULL` whether passed by name or position. Parameters can be refreshed during a call and errors hide the connection password. [JSON procedures](../../Help/Programming/UpdateTypes.md#keys-101) accept numeric keys and GUIDs on insert or update. Use MySQL 8.0 or later. The first query on 8.4 now works.
- **Webhooks and email.** [Webhooks](../3DidYouKnow/Webhooks.md#signed-101) retain the signed request and original files. The response includes the result and any warnings or errors, hiding traces and server paths from guests. In [Brevo](../../Help/Connectors/SendinBlue.md), add or remove list contacts by email address.

## Navigation and everyday work { #ui-101 }

- **Menu and search.** Try the [2026 skin shortcuts](../../Help/Information/KeyboardShortcuts.md) and search the Users, Roles, Faculties and Profiles tabs. A drag only selects the item where it starts. Import appears when an import configuration is active.
- **Performance.** Pages, modules and processes reuse definitions in memory. Reloading the cache or changing the language no longer waits for the license server. Menus and views stay available after a busy start. In the 2026 skin, going back restores the scroll position and a module keeps its previous content during refresh. Row changes are highlighted and the button confirms saving.
- **Appearance.** The badge counts all unread notices and the 2022 skin restores its notification styling. Duplicate module columns are gone and five layout images are back on Linux and Docker. The image cropper and skeleton views follow dark mode in the 2026 skin.
- **Editing.** Chatter buttons and the cron job editor work again. Forms can save even when a dependency fails to load. Editable lists save the row before changing pages. Read and count failures show an error. Only administrators and designers see the SQL.

## Lists, calendars and maps { #lists-101 }

- **Search scope.** In the 2026 skin, quick search filters the loaded page. Open filters to search all pages. Actions combine the module and additional filters. **Select all** includes all pages. Viewers identify the signed-in user. Turning off **Can Print** hides printing and reports even for administrators. Export stays available.
- **List values.** Lists and views preserve dollar signs and exports treat values as text. In the 2026 skin, dependent controls appear on load, receive row values and keep focus. Press **Esc** to restore the previous value.
- **Conditions.** Additional conditions are validated before use in lists, charts, kanbans, planners and records. A [kanban](../../Help/Modules/Kanban.md) with no board record displays “No results”.
- **Calendar and timeline.** Dates are calculated correctly and all-day events show the end time. Optional legend fields can be left blank. Double-tap a timeline item to update it. You can focus on events with no end date.
- **Maps.** Choose [Google, open maps or automatic selection](../../Help/Modules/Maps.md). If the Google key is missing or rejected, automatic selection can use MapLibre with OpenFreeMap.

## Reports and processes { #reports-101 }

- **Reports.** The designer adds translations in Catalan, French, German, Italian, Portuguese and Spanish. Related reports use the correct record and filters. Concurrent report and list exports to Excel keep files separate. Crystal Reports works with Windows database authentication.
- **Processes.** Check [record parameters](../1FAQ/ProcessParamFromRecord.md). Hidden and locked parameters keep configured values. When a required record is missing, the message identifies the parameter. Filtered lists support composite keys without a unique ID. “Where it runs” descriptions are translated and generic process buttons can have no icon.

## Permissions, security and diagnostics { #security-101 }

- **Logs.** The WebAPI records the actual error code, masks sensitive data and omits submitted data for successful calls. The certificate password is hidden. Initial configuration survives restarts.
- **External calls.** Use Scalar for WebAPI documentation. The old Swagger UI route is unavailable. [Review allowed origins](../../Help/Programming/WebAPISecurity.md#origins-101) for the WebAPI. Role permissions apply to reads and edits. Processes only run on their own object and the server supplies the caller’s identity.
- **Content.** [`SanitizeHtmlEdit`](../../Help/Programming/Controls.md#html-101) is on by default and sanitises field content on save and display. Review custom tooltips and popovers. Validation messages display tags such as `<b>` literally. Lists and views display names and email addresses as text.
