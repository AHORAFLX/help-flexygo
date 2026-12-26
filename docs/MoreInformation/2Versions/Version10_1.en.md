# Version 10.1

Flexygo 10.1 makes updates easier to manage and brings the application’s health, resources and settings together in one panel. It also includes changes for safer deployment and development, and expands the ways you can work with the interface, integrations and AI.

## Highlights

### Scheduled updates

Schedule, change or cancel an update from the version information, and review the action before confirming it. Flexygo prepares the version and installs it at the scheduled time without you keeping the screen open; it enables maintenance mode during the process and notifies you when it finishes.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources in one panel

View alerts, recommendations, connected users and metrics alongside the application settings. The panel also records changes and lets you undo suggested indexes; it is available to administrators and from the skin 2026 dashboard.

![Health and resources in one panel](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: application panel](../../Help/Administration/HealthPanel.md)

### Flexygo on .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before upgrading, install the .NET 10 Hosting Bundle on the server; products built with Flexygo must also be updated, and builds will stop if they contain packages with critical or high vulnerabilities.

![Flexygo on .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: install .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates

- **Pre-update checks:** review database issues, permissions, features being removed and warnings before upgrading. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater preparation:** it can update itself and complete tasks that exceed the usual timeout; it also prepares the next version every night. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker updates:** a wizard guides the process and shows a summary when it finishes. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Faster checks:** updates check unchanged tables and the configuration copy more quickly; the version-change window closes when the connection is restored. [More information](../../1Deployment/3Updater/UpdateFlow.md)

### Administration and settings

- **Page values:** fill in configuration values, formats, icons and alternatives using data from the page. [More information](../../Help/Administration/AppSettings.md)
- **Application settings:** administrators can view and change them; in development, changes take effect on the next request, and you can configure how long calls can run. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Monitoring:** system alerts detect disabled cleanup tasks and old backups.
- **Skin 2022:** displays the settings and health panels in a light design adapted to its colours. [More information](../../Help/Administration/HealthPanel.md)

### Installation and deployment

- **Availability check:** the `/health` address lets you check whether the application and its databases are available.
- **Deployment resources:** the installation advisor compares the environment with recommendations, and the calculator estimates the servers needed for the expected usage. [More information](../../1Deployment/Architecture.md)
- **Export a product:** choose whether to include the connection’s data model when exporting a project. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Installations and updates:** translations, static data and other content load faster.
- **Configuration database:** SQL Server 2017 or later is required. [More information](../../1Deployment/SystemRequirements.md)

### Development tools

- **Object filters:** create and configure them from the object wizard with their properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **New tables:** select the schema when creating a table with the wizard.
- **Object management:** configure collections from the object workbench and manage menu nodes with a right-click in skin 2026. [More information](../../Help/Administration/Skin2026.md)
- **Scripts and processes:** generate scripts from quick access; scripts respect the user’s culture and can wait for processes to finish.
- **C# 14:** integrated processes and views recompiled at runtime can use this version.
- **Page design:** place modules with a right-click or by dragging them, and change the layout from a clearer toolbar. [More information](../../Help/Modules/ModuleManagement.md)

### Integrations and artificial intelligence

- **Email with Microsoft 365:** send application emails without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Stored procedures:** accept empty parameters as `NULL` and avoid errors when updating parameters or displaying connection passwords. [More information](../../Help/Programming/CustomStored.md)
- **JSON procedures:** objects saved with them support numeric keys and GUIDs when inserted or modified. [More information](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)
- **AI assistants:** query parameterised views, validate their values and can work with Flexygo screens if the user approves. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP:** improves tool approvals and lets you track the progress of long-running processes. [More information](../../Help/AIAssistants/3Decisions.md)

### Interface and skins

- **Search and navigation:** search works in the Users, Roles, Faculties and Profiles tabs; skin 2026 adds shortcuts for search, favourites and recent pages, navigation and working with records. [More information](../../Help/Information/KeyboardShortcuts.md)
- **Menus:** the Ctrl+Shift+M shortcut no longer opens module placement without design permission; the sidebar shows Import only when an active import configuration exists. [More information](../../Help/Administration/Skin2026.md)
- **Alerts:** indicate whether WebSocket is blocked and who enabled maintenance mode. [More information](../../MoreInformation/3DidYouKnow/MaintenanceMode.md)
- **jQuery 3:** Flexygo replaces jQuery 2.2.4; adapt your project’s JavaScript and templates to use jQuery 3, as the option to return to the previous version will disappear in 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **Skin 2026:** the image cropper and skeleton views adapt to dark mode; navigation better preserves context when refreshing or returning to a page. [More information](../../Help/Administration/Skin2026.md)

### Data, forms and reports

- **Offline synchronisation:** supports documents and images, keeps their category and applies deletions made on the device. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Hidden fields:** offline applications keep them when submitting changes. [More information](../../Help/OfflineApp/DesigningApp.md)
- **Form validation:** errors show their translations, including when they contain variable values. [More information](../../Help/Programming/FormValidators.md)
- **List search:** distinguishes filtering the current page from searching all results; kanban boards show “No results” if the board record is missing. [More information](../../Help/Modules/Kanban.md)
- **Reports:** export reports and lists to Excel at the same time without the files getting mixed up; the designer includes more translations.
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)

### Security and performance

- **Data protection:** form content, edit fields and records are protected against the execution of dangerous code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Permissions:** role permissions are respected when viewing records and saving changes. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Installers:** no longer include test settings with local credentials; PDF document signing is also protected against a vulnerability. [More information](../../MoreInformation/4Security/VulnerabilityManagement.md)
- **Faster loading:** pages, modules and processes reuse their definitions in memory; settings and several screens also load faster.
- **Database updates:** show the progress of their stages and tables. [More information](../../1Deployment/3Updater/UpdateFlow.md)

## Fixes

??? note "See the fixes in this version"

    - **Updater and settings:** version selection, waiting for web and server tasks, access to settings, saving without cache and sending diagnostic data are fixed.
    - **Installation and deployment:** database detection and reuse, choosing another package source, startup in IIS and finding files after an update are fixed.
    - **Sign-in and security:** LDAP validation, SMS codes and offline sign-in with Microsoft work again; permissions, sessions and data protection are strengthened. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
    - **WebAPI and MCP:** allowed origins and permissions are enforced; processes are limited to the relevant object, and issues with sessions, records and data are fixed. [More information](../../Help/Programming/WebAPISecurity.md)
    - **Artificial intelligence:** filters, sorting, schemas, counts and sums respect permissions and filters; assistants give notice if the server becomes unavailable. [More information](../../Help/AIAssistants/2Reference.md)
    - **Filters, views and lists:** issues with dates and time zones, values containing quotes or accents, empty parameters, print filters, conditions and values containing dollar signs are fixed.
    - **Forms and processes:** field resizing, async functions and processes with composite keys work again; parameter and validation issues are fixed.
    - **Interface:** reconnection behind an HTTPS proxy, page and menu loading, unread alerts, images on Linux and Docker, and several skin 2026 controls are fixed.
    - **Reports and scheduled tasks:** related reports use the right record and filters, Crystal Reports works with Windows authentication, and schedules calculate dates and times correctly.
    - **Offline applications and integrations:** search, validation, default values, external connections, webhooks and synchronisation are fixed; sensitive data is also protected. [More information](../../Help/OfflineApp/DesigningApp.md)

## Deprecated

- **Updater:** Install the .NET 10 Hosting Bundle on your IIS servers before updating to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **Deployment:** From 10.1 Flexygo uses jQuery 3 instead of jQuery 2.2.4: adapt your project's JavaScript and templates before you update, because some things break from day one. The way back to jQuery 2.2.4 goes away in 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **System requirements:** The configuration database requires SQL Server 2017 or later. [More information](../../1Deployment/SystemRequirements.md)
