# Version 10.1

Flexygo 10.1 improves update management, application monitoring, and the tools for developing and deploying applications. It also moves to .NET 10 and strengthens security and performance.

## Highlights

### Scheduled updates

Schedule an update to run in the background at the date and time you choose. You can review the action, change it, or cancel it. During the process, the application enables maintenance mode and notifies administrators when it is complete.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources panel

Use a single panel to check application alerts, recommendations, connected users, and metrics, along with settings and optimization suggestions. Changes are recorded, and you can undo suggested indexes. The panel is available to administrators and from the skin 2026 dashboard.

![Health and resources panel](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health panel](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Install the .NET 10 Hosting Bundle on the server before updating. Products built with Flexygo must also be updated using `flexygo-product update`.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: .NET requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates

- **Pre-update checks:** review database issues, permissions, changes being removed, and their possible effects before updating. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Update process:** the Updater can update itself, complete lengthy preparations, and guide Docker updates through to a summary. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Overnight preparation:** prepare the next version in the background each night and check the task result. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Faster checks:** updates check tables without user changes and the configuration backup more quickly. [More information](../../1Deployment/3Updater/UpdateFlow.md)

### Configuration and administration

- **Configuration wizard:** fill in values, formats, icons, and options using data from the page. [More information](../../1Deployment/2ConfigWizard/Configuration.md)
- **Encrypted connections:** connection strings remain encrypted while IIS preloads the application. [More information](../../1Deployment/2ConfigWizard/EncryptedSettings.md)
- **Control panel:** filter items by source and objects or collections by project; in development, configuration changes take effect on the next request. [More information](../../Help/Administration/ControlPanel.md)
- **Application settings:** view and edit settings from their screen, configure request timeouts, and find an explanation of the “encrypt” attribute. [More information](../../Help/Administration/AppSettings.md)
- **Skin 2022:** configuration and health panels use a clear design adapted to its colors. [More information](../../Help/Administration/HealthPanel.md)

### Installation and deployment

- **Availability check:** the `/health` endpoint lets you check whether the application and its databases are available.
- **Recommended resources:** compare the installation and available space with recommendations, and calculate suitable servers based on expected usage.
- **Product export:** when exporting a project, choose whether to include the data model for its connection. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Docker:** the update guide explains how to use images, and the maintenance page preserves customizations. [More information](../../1Deployment/3Updater/DockerUpdate.md)

### Development tools

- **Object filters:** create and configure filters from the wizard, with the required properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Module layout:** place modules with the right-click menu or by dragging, change their layout, and use the keyboard shortcut if you have design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Development shortcuts:** generate scripts from quick access and configure collection settings from the object workbench.
- **Table creation:** select the schema when creating a table in a new database.
- **C# 14:** built-in processes and views recompiled at runtime can use this version.
- **Project export:** check which .NET SDK will be used and get a warning if it is too old. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Integrations and artificial intelligence

- **Email with Microsoft 365:** send application emails without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Stored procedures and JSON:** support empty parameters as NULL and numeric or GUID keys when inserting or updating objects. [More information](../../Help/Programming/CustomStored.md)
- **Brevo:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)
- **AI assistants:** query data views with parameters and validate their values against the declared type. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP and screens:** assistants connected through MCP can work with Flexygo screens, with user approval. [More information](../../Help/AIAssistants/3Decisions.md)
- **MCP:** tool approvals are improved, and you can follow the progress of long-running processes. [More information](../../Help/AIAssistants/3Decisions.md)

### Interface and reports

- **Skin 2026:** search works in Users, Roles, Faculties, and Profiles; it also adds shortcuts for searching, opening favorites and recent pages, navigating, and working with records. [More information](../../Help/Administration/Skin2026.md)
- **Menu:** in skin 2026, edit and manage it with the right-click menu; dragging selects more accurately, and “Import” appears only when an import configuration is active. [More information](../../Help/Administration/Skin2026.md)
- **Forms and lists:** validation errors show their translations, and search distinguishes between the current page and all results.
- **Reports:** the designer includes more translated text, and you can export several reports or lists to Excel at once without mixing up the files.
- **Home and notices:** notices appear in order, and version updates include patches and beta releases. [More information](../../Help/Administration/AdminDashboard.md)
- **Connection and sidebar:** notices show whether WebSocket is blocked and who enabled maintenance mode. [More information](../../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md)
- **Kanban:** shows “No results” if the board record does not exist, instead of continuing to load. [More information](../../Help/Modules/Kanban.md)
- **Skin 2026:** the image cropper and skeleton views adapt to dark mode, and navigation better preserves context. [More information](../../Help/Administration/Skin2026.md)
- **Calendar:** legend fields that are not needed are no longer required. [More information](../../Help/Modules/SchedulerCalendar.md)

### Application features

- **Offline synchronization:** receives documents and images, preserves their category, and applies deletions made on the device. [More information](../../Help/Modules/DocAndImageManager.md)
- **Maps:** choose Google, open maps, or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Monitoring:** improves alerts about disabled cleanup tasks and old backups. [More information](../../Help/Administration/HealthPanel.md)
- **Process parameters:** hidden or locked parameters keep their values and warn you if they need a record that is unavailable.
- **Process buttons:** generic buttons can be left without an icon.
- **Automated emails:** they are identified to prevent automatic replies and duplicate tickets. [More information](../../Help/Information/MailAccountsSettings.md)

### Performance

- **Page loading:** pages, modules, and processes open faster by reusing their definitions in memory.
- **Settings and screens:** several parts of the application load faster, and database updates show progress by phase and table.
- **Installations and updates:** translations, static data, and other content load faster. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Designers:** switch to development mode automatically when you sign in.

### Security

- **Application content:** forms, lists, and editing fields display content safely and remove dangerous code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Installers:** no longer include test settings with local credentials. [More information](../../MoreInformation/4Security/SecureConfigurationGuide.md)
- **PDF signing:** is protected against a security vulnerability.
- **Role permissions:** visibility and editing restrictions apply when viewing and saving records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)

## Fixes

??? note "See the fixes in this version"

    - **Settings and Updater:** settings are respected again when signing in, updating, and using AI assistants; saving, access to settings, and diagnostic reporting are corrected.
    - **Installation and deployment:** fixes restore startup in IIS, file discovery after updates, database detection and reuse, and the use of alternative package sources. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Sign-in and security:** Microsoft sign-in in offline apps, SMS codes, and LDAP validation work again; records are protected and access checks are strengthened. [More information](../../Help/Information/Security.md)
    - **Filters, forms, and views:** fixes cover time zones, values with quotes or accents, field resizing, empty parameters, and view counts.
    - **Development and integrations:** project templates, page scripts, offline apps, MySQL connections, and record handling in WebAPI, MCP, and webhooks work again. [More information](../../Help/Programming/WebAPI.md)
    - **AI assistants:** respect filters, permissions, language, and schema when querying data, and give notice when the server is unavailable. [More information](../../Help/AIAssistants/2Reference.md)
    - **Interface and lists:** fixes cover notices, reconnections, pages, and menus after busy sign-ins, as well as filters, permissions, content, focus, and list and view exports.
    - **Reports, home, and notifications:** related reports use the right filters, Crystal Reports works with Windows authentication, and cards and notices retain their content and appearance.
    - **Processes and scheduled tasks:** fixes cover process parameters, composite keys, calendar calculations, and stopping tasks when restarting or updating in IIS. [More information](../../Help/Programming/DatabaseScriptJobs.md)
    - **WebAPI and MCP:** apply allowed origins, run processes only for the relevant object, and show the actual errors in logs. [More information](../../Help/Programming/WebAPISecurity.md)

## Deprecated

- **IIS:** install the .NET 10 Hosting Bundle on IIS servers before updating to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** Flexygo 10.1 uses jQuery 3 instead of jQuery 2.2.4; adapt your project’s JavaScript and templates. The option to switch back to jQuery 2.2.4 will be removed in version 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** the configuration database requires SQL Server 2017 or later. [More information](../../1Deployment/SystemRequirements.md)
