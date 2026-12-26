# Version 10.1

Flexygo 10.1 makes updates easier and brings the application’s health, resources and settings together in one panel. It also moves the platform to .NET 10 and improves security, performance and development tools.

## Highlights

### Scheduled updates

Schedule, change or cancel an update from the version information, and review the action before confirming it. The version is prepared in advance and installed at the scheduled time, even if you close the screen. Maintenance mode is enabled during the process, and the application becomes available again when it finishes.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources

Check alerts, recommendations, connected users and metrics alongside settings and suggestions for optimizing the application. You can review recorded changes and undo suggested indexes. The panel is available to administrators and from the dashboard in the 2026 skin.

![Health and resources](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: application health](../../Help/Administration/HealthPanel.md)

### Flexygo on .NET 10

Flexygo and its server packages and browser plugins move to .NET 10 to reduce vulnerabilities. Before updating, install the .NET 10 Hosting Bundle on the server. Products built with Flexygo must also be updated using `flexygo-product update`.

![Flexygo on .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: installing .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and installation

- **Pre-update checks:** review database issues, required permissions and features being removed before updating. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** it can update itself and complete preparation tasks that exceed the usual timeout. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** follow the update wizard and review a summary of the result when it finishes. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Overnight preparation:** Flexygo prepares the next version in the background to speed up updates. [More information](../../1Deployment/3Updater/VersionManagement.md)

### Settings and administration

- **Setting values:** fill in values, formats, icons and options using page data. [More information](../../1Deployment/2ConfigWizard/Configuration.md)
- **Application settings:** administrators can view and change them from the settings screen. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Timeout:** set how long frontend-to-backend calls can run in the application settings. [More information](../../Help/Administration/AppSettings.md)

### Deployment and development

- **Service status:** the `/health` endpoint lets you check whether the application and its databases are available. [More information](../../1Deployment/Architecture.md)
- **Deployment resources:** the installation advisor compares settings and available space with the resource calculator’s recommendations. [More information](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Resource calculator:** calculate the recommended servers for a deployment based on its usage characteristics. [More information](../../1Deployment/Architecture.md)
- **Product export:** choose whether to include the connection’s data model when exporting a project as a product. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Development tools:** create filters in the object wizard and choose the schema when creating tables in a new database. [More information](../../Help/Modules/ObjectFilters.md)

### Integrations and artificial intelligence

- **Microsoft 365:** send application emails without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **AI assistants:** query parameterized data views and validate values against their declared type. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP:** connected assistants can work with Flexygo screens when the user approves. [More information](../../Help/AIAssistants/3Decisions.md)
- **Brevo connector:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)

### Interface and tools

- **2026 skin menu:** manage its nodes with right-click and use new shortcuts to navigate and work with records. [More information](../../Help/Administration/Skin2026.md)
- **Design permissions:** the Ctrl+Shift+M shortcut no longer opens module placement if you lack design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Scripts:** generate them from quick access, just as you can from the control panel. [More information](../../Help/Programming/DatabaseScriptJobs.md)
- **C# 14:** integrated processes and views recompiled at runtime can use it. [More information](../../2ProductDevelopment/2Template.md)

### Data and offline applications

- **Offline sync:** download documents and images while retaining each application’s own resources. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Record sync:** retain fields that were not received from offline applications. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Collections:** configure them from the object workbench. [More information](../../Help/Administration/ControlPanel.md)
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)

### Security and processes

- **Content protection:** forms, tooltips, popovers, records and editing fields prevent content from running code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Process parameters:** hidden or locked parameters support configured values and check whether they can retrieve them. [More information](../../Help/Programming/Events.md)
- **Stored procedures:** empty parameters are accepted as NULL, and errors when updating parameters or displaying connection passwords are avoided. [More information](../../Help/Programming/CustomStored.md)

### Performance and experience

- **Page loading:** pages, modules and processes open faster by reusing their definitions in memory.
- **Database update:** settings and several screens load faster, and you can track progress through the phases and tables. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Reports:** export reports and lists to Excel at the same time without the files getting mixed up.
- **List search:** distinguish between filtering the current page and searching all results.
- **Monitoring:** alerts about disabled cleanup tasks and old backups are improved.

## Fixes

??? note "See the fixes in this version"

    - **Updates and deployment:** version selection, waiting for web and server tasks, reconnection after updates, and startup in IIS, Docker and other environments are fixed.
    - **Settings:** access, saving settings, telemetry and reading configuration work again; errors when creating users are also clearer.
    - **Installation:** wizards recognize existing or missing databases, let you specify another package source and continue deployment on existing databases.
    - **Filters and forms:** date handling across time zones, values containing quotes, accents or braces, and field resizing are fixed.
    - **Development and reports:** async and generator functions run again; 10.1 projects, related reports and Crystal Reports with Windows authentication are fixed.
    - **Sign-in:** Microsoft sign-in in offline apps, SMS codes, LDAP validation and several connection and reconnection issues are fixed.
    - **Integrations and AI:** WebAPI, MCP and webhooks respect permissions, origins and processes; searches, default values, filters and availability notices are fixed. [More information](../../Help/Programming/WebAPISecurity.md)
    - **Interface and lists:** reconnection after heavy activity, unread notices, duplicate columns, filters, exports and list and chart views are fixed.
    - **Security:** visibility permissions, sensitive data protection, locked accounts and Swagger access are strengthened; known vulnerabilities are fixed. [More information](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Processes, schedules and views:** execution with compound keys, date and time calculations, task shutdown, and view parameters and counts are fixed.

## Deprecated

- **IIS:** install the .NET 10 Hosting Bundle on the server before updating to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** Flexygo 10.1 uses jQuery 3 instead of jQuery 2.2.4. Adapt your project’s JavaScript and templates; the option to switch back to jQuery 2.2.4 is removed in version 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** the configuration database requires SQL Server 2017 or later. [More information](../../1Deployment/SystemRequirements.md)
