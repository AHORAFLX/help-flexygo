# Version 10.1

Flexygo 10.1 makes updates easier and brings application health and resources together in one panel. It also updates the underlying technology and improves configuration, development and everyday use.

## Highlights

### Scheduled updates

Schedule, change or cancel an update so it runs automatically. Choose the day and time and preview maintenance mode. Preparation runs in the background, and administrators receive a notification when the update finishes or if it cannot be completed.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources panel

View alerts, recommendations, connected users, metrics and application settings in one panel. You can also review optimization suggestions, undo suggested indexes and check recorded changes. The panel is available to administrators and from the skin 2026 dashboard.

![Health and resources panel](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health panel](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Install the .NET 10 Hosting Bundle on the server before upgrading. Products built with Flexygo must also be updated using `flexygo-product update`.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: .NET requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Installation and deployment

- **Pre-update checks:** the updater checks database issues, permissions and features due to be removed before starting. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Docker:** updates follow the wizard steps and finish with a summary; the version guide explains the image-based process. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Version preparation:** the updater can update itself and prepare the next version in the background. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Availability:** the `/health` endpoint lets you check whether the application and its databases are responding.
- **Deployment planning:** compare the environment with resource recommendations and estimate suitable servers for the expected workload.
- **Project export:** when exporting as a product, choose whether to include the connection's data model. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Compatibility:** before upgrading to 10.1, install the .NET 10 Hosting Bundle, adapt code for jQuery 3 and use SQL Server 2017 or later for the configuration database. [More information](../../1Deployment/3Updater/Net10Runtime.md)

### Configuration and administration

- **Page values:** fill in configuration values, formats, icons and alternatives using data from the page.
- **Application settings:** administrators can view and edit settings from the application settings screen. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Configuration changes:** during development, changes apply on the next request; you can also set how long frontend-to-backend calls may run. [More information](../../Help/Administration/AppSettings.md)
- **Encrypted connections:** connection strings remain encrypted during IIS preloading, and the settings explain the `encrypt` attribute. [More information](../../1Deployment/2ConfigWizard/EncryptedSettings.md)
- **Skin 2022:** the configuration and health panels use a light design adapted to its colours. [More information](../../Help/Administration/HealthPanel.md)

### Development tools

- **Object filters:** create and configure them from the wizard, including their properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Wizards and quick access:** choose a schema when creating a table and generate scripts from quick access.
- **Skin 2026 menus:** manage menu nodes with a right-click; the module-placement shortcut requires design permission. [More information](../../Help/Administration/Skin2026.md)
- **Collections:** configure them from the object workbench.
- **C# 14:** built-in processes and views recompiled at runtime can use this version.
- **Designer:** place modules with a right-click or by dragging them, and change the layout from a clearer toolbar. [More information](../../Help/Modules/ModuleManagement.md)
- **Project export:** check which .NET SDK will be used and get a warning if it is too old. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Scripts and tours:** scripts respect the user's culture and can wait for processes to finish; editor markers follow the selected element.

### Integrations and artificial intelligence

- **Microsoft 365 mail:** send application emails without using a user's password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Stored procedures:** empty parameters are received as NULL, and errors when updating parameters or displaying connection passwords are avoided. [More information](../../Help/Programming/CustomStored.md)
- **JSON procedures:** numeric and GUID keys work when inserting or updating objects saved with these procedures. [More information](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)
- **AI assistants:** query parameterized data views and validate values against the declared type. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP:** connected assistants can work with Flexygo screens with user approval; approvals and long-running processes show their progress more clearly. [More information](../../Help/AIAssistants/3Decisions.md)

### Interface and navigation

- **Administration search:** the search box works in the Users, Roles, Faculties and Profiles tabs in skin 2026. [More information](../../Help/Administration/Skin2026.md)
- **Skin 2026 shortcuts:** new shortcuts help you search, view favourites and recent pages, navigate and work with records. [More information](../../Help/Information/KeyboardShortcuts.md)
- **Notifications:** show whether WebSocket is blocked and who enabled maintenance mode.
- **Navigation:** the menu selects an item only when dragging starts on it; Import appears only when an active import configuration exists.
- **jQuery 3:** Flexygo now uses this version and indicates which older code you need to adapt. [More information](../../1Deployment/3Updater/JQuery3.md)
- **Skin 2026:** navigation is smoother and better preserves context when refreshing or returning to a page; the image cropper and skeleton views support dark mode. [More information](../../Help/Administration/Skin2026.md)

### Data, forms and reports

- **Offline sync:** receives documents and images, preserves their category and applies deletions made on the device. [More information](../../Help/Modules/DocAndImageManager.md)
- **Offline forms:** retain hidden fields when sending changes, and validation errors display their translations. [More information](../../Help/OfflineApp/DesigningApp.md)
- **List search:** distinguishes between filtering the current page and searching all results; kanban shows when there are no results. [More information](../../Help/Modules/Kanban.md)
- **Excel export:** export reports and lists at the same time without their files getting mixed up.
- **Reports:** the designer includes more translated text in Spanish, Catalan, French, Italian, Portuguese and German.
- **Calendar:** optional legend fields are no longer required. [More information](../../Help/Modules/SchedulerCalendar.md)

### Security and performance

- **Content protection:** forms, edit fields and records prevent dangerous code from running. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Installers:** no longer include test settings with local credentials.
- **Role permissions:** are enforced when viewing records and saving changes. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Loading and response:** pages, modules and processes open faster by reusing their definitions in memory.
- **Database updates:** progress is shown for phases and tables, alongside faster loading in configuration and other screens. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Monitoring:** notifications about disabled cleanup tasks and old backups are improved. [More information](../../Help/Administration/HealthPanel.md)

### Maps and processes

- **Maps:** choose Google, open maps or automatic selection without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Process parameters:** hidden or locked parameters accept configured values and check whether they can retrieve them.
- **Process buttons:** generic buttons can be left without an icon.
- **Automatic email:** messages are identified to prevent automatic replies and duplicate tickets.

## Fixes

??? note "See the fixes in this version"

    - **Updates:** the application waits for both web and server parts to finish, avoids connection warnings after updating and restricts access to shared settings. [More information](../../1Deployment/3Updater/UpdateFlow.md)
    - **Configuration:** access to settings, saving with caching disabled, startup with read-only settings, and connection and diagnostic handling are corrected. [More information](../../Help/Administration/AppSettings.md)
    - **Installation and deployment:** wizards recognize existing or missing databases and allow another package source; Flexygo can find its files again and start in IIS. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Sign-in and security:** LDAP validation, SMS codes and offline Microsoft sign-in work again; permissions are enforced and vulnerabilities and unauthorized access are addressed. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
    - **Filters, forms and views:** time zones, special values, field resizing, empty parameters and result calculations are corrected. [More information](../../Help/Modules/ObjectFilters.md)
    - **Development and MCP:** async and generator scripts, projects from the 10.1 template and confirmations before overwriting records work again. [More information](../../2ProductDevelopment/MCP/2Usage.md)
    - **Integrations and AI:** permissions, filters, default values, external connections, signed requests and notifications when the server is unavailable are corrected. [More information](../../Help/AIAssistants/2Reference.md)
    - **Interface, lists and charts:** reconnection behind a proxy, duplicate columns, images on Linux and Docker, print filters, dollar signs and dependent controls are corrected. [More information](../../Help/Administration/Skin2026.md)
    - **Reports, processes and jobs:** related reports and Crystal Reports, processes on filtered lists, and scheduled job dates and stopping behaviour are corrected. [More information](../../Help/Reporting/Newsandversionnotes.md)
    - **WebAPI and views:** allowed origins are enforced and processes run only on their defined objects; logged errors and queries with subqueries, sorting and filters are corrected. [More information](../../Help/Programming/WebAPISecurity.md)

## Deprecated

- **Updater:** Install the .NET 10 Hosting Bundle on your IIS servers before updating to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **Deployment:** From 10.1 Flexygo uses jQuery 3 instead of jQuery 2.2.4: adapt your project's JavaScript and templates before you update, because some things break from day one. The way back to jQuery 2.2.4 goes away in 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **System requirements:** The configuration database requires SQL Server 2017 or later. [More information](../../1Deployment/SystemRequirements.md)
