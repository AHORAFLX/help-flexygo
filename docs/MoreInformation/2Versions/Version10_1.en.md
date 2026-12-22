# Version 10.1

Flexygo 10.1 makes updates easier and brings application health, metrics and settings together in one panel. It also updates the platform to .NET 10 and improves deployment, development tools and security.

## Highlights

### Scheduled updates

Schedule an update to run in the background at a time you choose, and change or cancel it before it starts. Maintenance mode begins when the update starts; once it finishes, the application becomes available again. Administrators receive notifications and can review a preview.

[More information: update process](../../1Deployment/3Updater/UpdateFlow.md)

### Health and resources

Check alerts, recommendations, connected users, metrics and settings in one panel. You can also review suggestions to optimize the application, undo suggested indexes and see a record of changes. The panel is available to administrators and from the skin 2026 dashboard.

[More information: health panel](../../Help/Administration/HealthPanel.md)

### Flexygo on .NET 10

Flexygo moves to .NET 10 and stops using server packages with known vulnerabilities. Before updating, install the .NET 10 Hosting Bundle on the server; products built with Flexygo must also be updated using `flexygo-product update`. Builds will stop if they detect packages with critical or high vulnerabilities.

[More information: .NET 10 requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and installation

- **Before updating:** check database issues, required permissions and features that will be removed. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Preparation:** the updater can update itself, complete long-running tasks and prepare the next version each night. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** follow a guided update and review a summary of the result when it finishes. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Faster checks:** updates check tables without user changes and the configuration copy sooner. [More information](../../1Deployment/3Updater/UpdateFlow.md)

### Settings and email

- **Values and formats:** fill in page, list and menu values, and apply formats to data through settings. [More information](../../Help/Templates/Formats.md)
- **Application settings:** administrators can view and change settings on their settings screen; in development, changes take effect on the next request. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** separates items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Email with Microsoft 365:** send application email without using a user's password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Deployment and products

- **Application status:** the `/health` endpoint lets you check whether the application and its databases are available. [More information](../../1Deployment/Architecture.md)
- **Deployment resources:** the installation advisor compares settings and available space with the resource calculator's recommendations. [More information](../../1Deployment/SystemRequirements.md)
- **Deployment sizing:** calculate the recommended servers based on usage patterns. [More information](../../1Deployment/SystemRequirements.md)
- **Export a product:** choose whether to include the project's connection data model. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Development tools

- **Filters:** create and configure them in the object assistant. [More information](../../Help/Modules/ObjectFilters.md)
- **Tables:** select the schema when creating a table in a new database.
- **Modules:** place them with a right-click or by dragging, and change their layout; the Ctrl+Shift+M shortcut requires design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Scripts and collections:** generate scripts from quick access and configure collections from the object workbench.
- **C# 14:** built-in processes and views recompiled at runtime can use this version.

### Integrations and artificial intelligence

- **Stored procedures:** support empty parameters as NULL and numeric or GUID keys in operations using JSON procedures. [More information](../../Help/Programming/CustomStored.md)
- **Brevo:** add or remove contacts from a list using only their email address.
- **AI assistants:** query data views with parameters and validate their values against the declared type. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP and screens:** assistants can work with Flexygo screens when the user approves. [More information](../../Help/AIAssistants/2Reference.md)

### Interface and user experience

- **Skin 2026 shortcuts:** search, navigate, work with records and access design options using the keyboard. [More information](../../Help/Information/KeyboardShortcuts.md)
- **Administration search:** the skin 2026 search box works in Users, Roles, Faculties and Profiles. [More information](../../Help/Administration/Skin2026.md)
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Menu design:** in skin 2026, edit and manage the menu with a right-click. [More information](../../Help/Administration/Skin2026.md)
- **List search:** distinguish between filtering the current page and searching all results; kanban boards show when there are no results. [More information](../../Help/Modules/Kanban.md)

### Performance and reports

- **Faster loading:** pages, modules, processes, settings and several screens reuse information to open sooner.
- **Database updates:** show progress through their stages and tables. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Excel exports:** export reports and lists at the same time without the files getting mixed up.
- **Reports:** the designer includes more translated text in Spanish, Catalan, French, Italian, Portuguese and German.

### Security and compatibility

- **Protected content:** forms, records, lists and popovers prevent unwanted code from running. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Roles:** visibility and editing restrictions also apply when viewing and saving records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Installers:** no longer include test settings with local credentials. [More information](../../MoreInformation/4Security/SecureConfigurationGuide.md)
- **Skin 2026:** the image cropper and skeleton views adapt to dark mode, and navigation better preserves context. [More information](../../Help/Administration/Skin2026.md)

## Fixes

??? note "See the fixes in this version"

    - **Installation and deployment:** the application finds its files after an update, starts in IIS with inherited ASP.NET settings and reuses existing databases. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Settings:** fixes restore correct descriptions, settings saves, telemetry and connection handling. [More information](../../Help/Administration/AppSettings.md)
    - **Filters, forms and views:** work again with dates, time zones, special characters, empty parameters and designer changes.
    - **Tools and processes:** fixes restore project startup, scripts, MCP confirmations and process execution with composite keys. [More information](../../Help/Programming/Events.md)
    - **Sign-in:** Microsoft sign-in in offline apps, SMS codes and LDAP password validation work again.
    - **Integrations and AI:** fixes restore default values, webhooks, MySQL connections and MCP queries while respecting filters, permissions and sessions. [More information](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Security:** fixes address vulnerabilities and access controls for records, Swagger UI, WebAPI and MCP. [More information](../../Help/Programming/WebAPISecurity.md)
    - **Interface and lists:** fixes restore reconnection behind an HTTPS proxy, page and menu loading, notifications and data display.
    - **Reports and schedules:** fixes address related reports, Crystal Reports with Windows authentication, dates and scheduled tasks. [More information](../../Help/Modules/SchedulerCalendar.md)

## Deprecated

- **jQuery 2.2.4:** will be removed in Flexygo 10.2; adapt your projects to jQuery 3 before updating. [More information](../../1Deployment/3Updater/JQuery3.md)
- **GIPE designer:** is no longer available; manage workflows from the generic editing page.
