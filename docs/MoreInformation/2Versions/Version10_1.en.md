# Version 10.1

Flexygo 10.1 makes it easier to manage updates and gives you a clearer view of your applications’ health and settings. It also moves the platform to .NET 10 and brings improvements to deployment, development, security and everyday work.

## Highlights

### Scheduled updates

Schedule, change or cancel an update from the version information, and review the action before confirming it. The version is prepared in advance and installed at the scheduled time, even if you close the page. Maintenance mode is enabled during the update, and the application becomes available again when it finishes.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources

View application alerts, recommendations, connected users, metrics and settings in one panel. You can also review suggestions for improving the application, undo suggested indexes and see recorded changes. The panel is available to administrators and from the skin 2026 dashboard.

![Health and resources](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health panel](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before updating, install the .NET 10 Hosting Bundle on the server. Products built with Flexygo must also be updated using `flexygo-product update`.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: .NET requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and installation

- **Before updating:** check for database issues, required permissions, features being removed and possible warnings. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** it can update itself and complete preparation tasks even when they exceed the usual timeout. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** updates follow a wizard and finish with a summary; the guide explains image-based updates and how to keep maintenance customizations. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Background preparation:** gets the next version ready each night to speed up updates. [More information](../../1Deployment/3Updater/VersionManagement.md)
- **Installation and updates:** translations, static data and other content load faster.

### Administration and settings

- **Page-based settings:** fill in values, formats, icons and alternatives using data from the page itself.
- **Application settings:** administrators can view and change them from the settings page. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Settings changes:** in development, they take effect on the next request without reloading the cache; you can also set how long frontend-to-backend calls can run. [More information](../../1Deployment/2ConfigWizard/AppSettingsReference.md)
- **Encrypted connections:** connection strings remain encrypted during IIS preloading, and the settings explain the `encrypt` attribute. [More information](../../1Deployment/2ConfigWizard/EncryptedSettings.md)

### Deployment and email

- **Email with Microsoft 365:** send application emails without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Availability check:** the `/health` endpoint lets you check whether the application and its databases are available.
- **Installation advisor:** compares the settings and available space with the resource calculator’s recommendations.
- **Deployment resources:** calculates the recommended servers based on usage requirements.
- **Export a project:** when turning it into a product, you can choose whether to include the data model from its connection. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Development and design

- **Filters:** create and configure filters in the object wizard, with the required properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Create tables:** the wizard lets you choose the schema when creating a table in a new database.
- **Menus in skin 2026:** manage menu nodes with the right mouse button. [More information](../../Help/Administration/Skin2026.md)
- **Quick access:** generate scripts from quick access, just as you can from the control panel. [More information](../../Help/Administration/ControlPanel.md)
- **C# 14:** built-in processes and views recompiled at runtime can use this version.
- **Collections:** configure them from the object workbench.

### Integrations and offline applications

- **Stored procedures and JSON objects:** support empty parameters as `NULL` and numeric or GUID keys when saving records. [More information](../../Help/Programming/CustomStored.md)
- **Brevo:** add or remove contacts from a list using only their email address.
- **Offline sync:** downloads documents and images and keeps each application’s own resources. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Offline fields:** sync preserves fields that were not received and hidden fields when submitting changes. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **AI assistants:** query parameterized data views and validate their values; assistants connected through MCP can work with Flexygo screens when the user approves. [More information](../../Help/AIAssistants/2Reference.md)

### Interface and user experience

- **Search in skin 2026:** works in the Users, Roles, Faculties and Profiles tabs. [More information](../../Help/Administration/Skin2026.md)
- **Skin 2026 shortcuts:** speed up search, access to favorites and recent pages, navigation and work with records. [More information](../../Help/Information/KeyboardShortcuts.md)
- **Maps:** choose Google, open maps or automatic selection without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **System alerts:** monitoring flags disabled cleanup tasks and old backups.
- **Process parameters:** hidden or locked parameters accept configured values and check whether they can retrieve them.
- **Content protection:** form content, editing fields and records are protected against dangerous code.

### Developer experience

- **.NET SDK:** when exporting a project, you can check which SDK will be used and get a warning if it is too old. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Designer and MCP changes:** take effect on the next request without clearing the cache when data is saved. [More information](../../2ProductDevelopment/MCP/4Tools.md)
- **Scripts:** respect the user’s culture and let you wait for processes to finish.
- **Tour editor:** markers follow the selected item as you scroll through the page.
- **Module placement:** use the right mouse button or drag modules, and change the layout from a clearer toolbar. [More information](../../Help/Modules/ModuleManagement.md)

### Performance, reports and compatibility

- **Report designer:** adds more translated text in Spanish, Catalan, French, Italian, Portuguese and German.
- **Excel exports:** export reports and lists at the same time without the files getting mixed up.
- **Pages, modules and processes:** open faster by reusing their definitions in memory.
- **Loading and updates:** settings and several screens load faster; database updates show progress through their stages and tables.
- **Automated email:** messages are identified to prevent automatic replies and duplicate tickets.
- **Lists and kanban:** search distinguishes between the current page and all results, and kanban shows when the board has no records. [More information](../../Help/Modules/Kanban.md)

## Fixes

??? note "See the fixes in this version"

    - **Updater:** offers only later versions, waits for both web and server steps to finish, and handles reconnection and access to its settings correctly. [More information](../../1Deployment/3Updater/UpdateFlow.md)
    - **Settings:** fixes cover access to settings, saving, telemetry, startup with read-only settings, and the use of connections and placeholders. [More information](../../Help/Administration/AppSettings.md)
    - **Installation and deployment:** wizards recognize existing or missing databases and let you continue with another package source; Flexygo starts again after updates in IIS. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Sign-in and security:** fixes cover offline sign-in with Microsoft, SMS codes and LDAP; permissions are enforced, data is protected and known vulnerabilities are addressed. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
    - **WebAPI, MCP and integrations:** allowed origins and permissions are enforced, processes run only on their defined objects, and searches, connections and webhooks are fixed. [More information](../../Help/Programming/WebAPISecurity.md)
    - **Artificial intelligence:** filters, schemas, totals and calculations respect permissions and language, and assistants report when the application restarts or becomes unavailable. [More information](../../Help/AIAssistants/2Reference.md)
    - **Filters and views:** values with quotes, accents or braces, dates across time zones and empty parameters work again; counts and sorting are also fixed. [More information](../../Help/Modules/ObjectFilters.md)
    - **Forms, lists and records:** fixes cover resizing, dependent values, print filters and permissions, exports, and various display and editing issues. [More information](../../Help/Modules/Modules.md)
    - **Interface and processes:** reconnection behind an HTTPS proxy, navigation after busy sign-ins, script execution and scheduled task handling work correctly again.
    - **Reports, home screen and skins:** fixes cover related reports and Crystal Reports, home screen card content, and the display of images and notifications across skins.

## Deprecated

- **jQuery:** Flexygo 10.1 uses jQuery 3 instead of jQuery 2.2.4. Update your project’s JavaScript and templates; the option to switch back to jQuery 2.2.4 is removed in version 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** the configuration database requires SQL Server 2017 or later; upgrade earlier versions. [More information](../../1Deployment/SystemRequirements.md)
- **Updater:** Install the .NET 10 Hosting Bundle on your IIS servers before updating to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
