# Version 10.1

Flexygo 10.1 makes updates easier to manage and gives you more visibility into your application’s health and resources. It also updates the platform and expands the tools for administering, developing and integrating your applications.

## Highlights

### Scheduled updates

Schedule, change or cancel an update so it runs in the background at the time you choose. The version is prepared in advance; during the update, maintenance mode informs users and lets the administrator who started it continue working.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources

Review application alerts, recommendations, connected users, metrics and settings in one panel. You can also check optimization suggestions, undo suggested indexes and view a record of changes; it is available to administrators and on the skin 2026 dashboard.

![Health and resources](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health panel](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before upgrading, install the .NET 10 Hosting Bundle on the server; products built with Flexygo must also be updated using `flexygo-product update`.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: .NET requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and deployment

- **Pre-update checks:** the assistant checks for database issues, missing permissions and features that will be retired before updating. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Update tasks:** preparation and updates can continue beyond the usual timeout; the Updater can also update itself. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker and Kestrel:** administrators can review and resolve pending custom differences during an update. [More information](../../1Deployment/4Docker/index.md)
- **Availability check:** the `/health` endpoint lets you check whether the application and its databases are available. [More information](../../1Deployment/Architecture.md)
- **Upgrade requirements:** install the .NET 10 Hosting Bundle on IIS, adapt your code and templates to jQuery 3, and use SQL Server 2017 or later for the configuration database. [More information](../../1Deployment/3Updater/UpgradeNotes.md)

### Configuration and administration

- **Configuration values:** populate values, formats, icons and alternatives using page data. [More information](../../Help/Administration/AppSettings.md)
- **Application settings:** administrators can view and edit settings from the application settings screen. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Configuration changes:** in development, changes apply on the next request without reloading the cache; you can also set how long frontend-to-backend calls can take. [More information](../../Help/Administration/AppSettings.md)

### Development tools

- **Object filters:** create and configure filters in the object assistant, including their properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Page layout:** place modules using the right-click menu or by dragging them, and change their layout; the Ctrl+Shift+M shortcut requires design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Script generation:** create scripts from Quick Access as well as from the control panel.
- **Object designer:** configure a collection’s settings from the object workbench.
- **Development compatibility:** integrated processes and views recompiled at runtime can use C# 14.

### Integrations and artificial intelligence

- **Microsoft 365 email:** send application email without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **AI assistants:** they can query parameterized data views and validate values against their declared type. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP and screens:** MCP-connected assistants can work with Flexygo screens with the user’s approval. [More information](../../Help/AIAssistants/3Decisions.md)
- **Stored procedures:** accept empty parameters as NULL and handle parameter changes and connection details correctly. [More information](../../Help/Programming/CustomStored.md)
- **Brevo:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)

### Interface and navigation

- **Skin 2026:** adds shortcuts for searching, viewing favorites and recent pages, navigating and working with records. [More information](../../Help/Administration/Skin2026.md)
- **User and permissions search:** the search box works on the Users, Roles, Faculties and Profiles tabs. [More information](../../Help/Administration/Skin2026.md)
- **Skin 2026 menu:** edit and manage it using the right-click menu. [More information](../../Help/Administration/Skin2026.md)
- **Lists:** search distinguishes between filtering the current page and searching all results.

### Data, documents and maps

- **Offline synchronization:** receives documents and images, keeps their category and applies deletions made on the device. [More information](../../Help/Modules/DocAndImageManager.md)
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Project export:** when exporting a project as a product, choose whether to include its connection’s data model. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Table creation:** the assistant lets you choose the schema when creating a table in a new database.

### Security and monitoring

- **Safe content:** form, list and edit-field content is cleaned to remove dangerous code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Role permissions:** role visibility and editing restrictions apply when viewing and saving records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **System monitoring:** improves alerts when cleanup tasks are disabled or backups are old. [More information](../../Help/Administration/HealthPanel.md)
- **Connection and maintenance alerts:** notices show whether WebSocket is blocked and who enabled maintenance mode. [More information](../../MoreInformation/3DidYouKnow/MaintenanceMode.md)

## Fixes

??? note "See the fixes in this version"

    - **Updater:** styles load and the connection recovers after updates, and files remain available without restarting the application. [More information](../../1Deployment/3Updater/UpdateFlow.md)
    - **Configuration:** access to settings, saving, telemetry, placeholders and startup with read-only settings are fixed. [More information](../../Help/Administration/AppSettings.md)
    - **Installation and deployment:** issues detecting databases and packages, deploying over existing databases and starting in IIS are fixed. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Filters and views:** filters work again with dates, special or empty values, and view counts and parameters are corrected. [More information](../../Help/Modules/ObjectFilters.md)
    - **Forms and lists:** field resizing, print filters and permissions, safe exports and value display are fixed.
    - **Development tools:** issues starting projects, reopening pages with scripts and confirming changes from MCP clients are fixed. [More information](../../2ProductDevelopment/MCP/4Tools.md)
    - **Reports and scheduled tasks:** related reports, Crystal Reports connections, date calculations and scheduled task shutdowns are fixed.
    - **Sign-in:** offline sign-in with Microsoft, SMS codes and LDAP password validation are fixed.
    - **Integrations and AI:** offline searches, default values, webhooks and MCP are fixed; assistants respect user filters and permissions. [More information](../../Help/AIAssistants/2Reference.md)
    - **Security:** access, data protection and permission checks for records, WebAPI and MCP are fixed. [More information](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)

## Deprecated

- **Updater:** Install the .NET 10 Hosting Bundle on your IIS servers before updating to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **Deployment:** From 10.1 Flexygo uses jQuery 3 instead of jQuery 2.2.4: adapt your project's JavaScript and templates before you update, because some things break from day one. The way back to jQuery 2.2.4 goes away in 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **System requirements:** The configuration database requires SQL Server 2017 or later. [More information](../../1Deployment/SystemRequirements.md)
