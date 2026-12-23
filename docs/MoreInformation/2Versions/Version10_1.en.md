# Version 10.1

Flexygo 10.1 renews update management and adds more tools to monitor your application’s health and resources. It also moves the platform to .NET 10 and expands administration, development and integration options.

## Highlights

### Scheduled updates

Schedule an update to run in the background at a time you choose, or change or cancel it from the version details. The version is prepared in advance; during the update, maintenance mode notifies users and allows access to the administrator who started it.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources panel

Use a single panel to check application alerts, recommendations, connected users and metrics, along with settings and optimization suggestions. You can review recorded changes and undo suggested indexes; the panel is available to administrators and from the skin 2026 dashboard.

![Health and resources panel](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: application health](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before upgrading, install the .NET 10 Hosting Bundle on the server; products built with Flexygo must also be updated, and builds stop if they detect critical or high-severity vulnerabilities.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: install .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and deployment

- **Pre-update checks:** review database issues, permissions and possible effects of features being removed before upgrading. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** it can update itself, complete lengthy preparations and record the overnight preparation of the next version. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** follow an update wizard with a result summary; maintenance page customizations are preserved. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Installation:** the advisor compares settings and available space with resource recommendations, and you can estimate the servers needed for your workload.
- **Product export:** when exporting a project, you can choose whether to include the data model from its connection. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Administration and settings

- **Page-based settings:** fill in values, formats, icons and alternatives using data from the page itself.
- **Application settings:** administrators can view and change settings from the application settings screen. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Development settings:** changes take effect on the next request without reloading the cache; you can also set the time limit for frontend-to-backend calls. [More information](../../1Deployment/2ConfigWizard/AppSettingsReference.md)

### Development tools

- **Module layout:** place modules with a right-click or by dragging, change the layout and use the Ctrl+Shift+M shortcut if you have design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Object wizard:** create and configure filters with their properties and buttons, and choose the schema when creating a table in a new database. [More information](../../Help/Modules/ObjectFilters.md)
- **Development shortcuts:** generate scripts from quick access and configure collection settings from the object workbench. [More information](../../Help/Administration/ControlPanel.md)
- **Project export:** check which .NET SDK will be used and get a warning if it is too old. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Processes and views:** built-in processes and views recompiled at runtime can use C# 14.

### Integrations and AI

- **Microsoft 365 email:** send application emails without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Stored procedures:** empty parameters can be passed as NULL, with improved handling of parameters and sensitive connection data. [More information](../../Help/Programming/CustomStored.md)
- **JSON procedures:** objects support numeric keys and GUIDs when inserting or updating records. [More information](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **AI assistants:** query parameterized data views and validate values against their declared types; through MCP, they can also work with Flexygo screens with user approval. [More information](../../Help/AIAssistants/3Decisions.md)
- **MCP:** strengthens tool approval and lets you track the progress of long-running processes. [More information](../../Help/AIAssistants/2Reference.md)

### Interface and user experience

- **Skin 2026:** search works in Users, Roles, Faculties and Profiles, with new shortcuts for searching, viewing favorites and recent pages, navigating and working with records. [More information](../../Help/Administration/Skin2026.md)
- **Menu:** in skin 2026, edit and manage it with a right-click; the sidebar shows Import only when an import setting is active. [More information](../../Help/Administration/Skin2026.md)
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Dark mode:** skin 2026 adapts the image cropper and skeleton views. [More information](../../Help/Administration/Skin2026.md)
- **Navigation:** skin 2026 makes page changes smoother and better preserves context when refreshing or returning to a page. [More information](../../Help/Administration/Skin2026.md)

### Data, lists and reports

- **Offline sync:** receive documents and images, preserve their category and apply deletions made on the device. [More information](../../Help/Modules/DocAndImageManager.md)
- **List search:** distinguish between filtering the current page and searching all results.
- **Excel export:** export reports and lists at the same time without mixing up the files.
- **Kanban:** shows “No results” when the board record does not exist, instead of remaining in a loading state. [More information](../../Help/Modules/Kanban.md)

### Security

- **Form and list content:** it is displayed safely and cleaned to remove dangerous code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Role permissions:** visibility and editing restrictions apply when viewing and saving records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Installers:** they no longer include test settings with local credentials; PDF document signing is also protected against a security vulnerability. [More information](../../MoreInformation/4Security/VulnerabilityManagement.md)

### Performance and notifications

- **System health:** alerts about disabled cleanup tasks and old backups are improved. [More information](../../Help/Administration/HealthPanel.md)
- **Page loading:** pages, modules and processes open faster by reusing their definitions in memory.
- **Database updates:** settings and several screens load faster, and progress is shown by phase and table.
- **Automated email:** identifies automated messages to prevent automatic replies and duplicate tickets.

## Fixes

??? note "See the fixes in this version"

    - **Updater and settings:** permissions, data sharing between applications, saving settings and telemetry are corrected.
    - **Installation and deployment:** Flexygo finds its files after an update and starts on IIS with inherited settings; the wizard recognizes existing databases and lets you specify another package source.
    - **Filters and forms:** dates work correctly across time zones, values with quotes, accents or braces are accepted, and fields can be resized again.
    - **Development tools:** startup for 10.1 projects, scripts using let or const, and MCP confirmations before overwriting records are fixed.
    - **Reports, processes and views:** related and Crystal Reports, processes using composite keys, and empty parameters or view filters work correctly again.
    - **Sign-in and security:** offline Microsoft sign-in, SMS verification, LDAP, sensitive data protection and several security vulnerabilities are addressed.
    - **Integrations and WebAPI:** defaults for new records, signed requests, MySQL connections, allowed origins and process permissions are corrected. [More information](../../Help/Programming/WebAPISecurity.md)
    - **AI assistants:** totals respect filters and permissions; assistants can filter and sort views, and are notified if the server becomes unavailable. [More information](../../Help/AIAssistants/2Reference.md)
    - **Interface and notifications:** reconnection behind an HTTPS proxy, unread notifications, images on Linux and Docker, and page and menu loading are fixed.
    - **Lists and records:** filters, print permissions, values containing $, dependent controls, exports, and conditions for lists, charts and planners are corrected.
