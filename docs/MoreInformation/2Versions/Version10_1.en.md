# Version 10.1

Flexygo 10.1 moves the platform to .NET 10 and makes it easier to manage updates, monitor your application and work in the 2026 skin. It also brings improvements for deploying, developing and integrating your applications with greater security and speed.

## Highlights

### Scheduled updates

Schedule an update for the day and time you choose, preview maintenance mode beforehand, and change or cancel a pending update. Flexygo prepares the version in advance and installs it in the background; administrators are notified when it finishes or if it cannot be completed.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources

Use a single panel to check application alerts, recommendations, connected users, metrics and settings. You can also review suggestions to optimize the application, undo suggested indexes and view recorded changes. The panel is available to administrators and from the 2026 skin dashboard.

![Health and resources](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health and resources](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo, its server packages and browser plugins move to .NET 10 to help reduce vulnerabilities. Before updating, install the .NET 10 Hosting Bundle on the server. Products built with Flexygo must also be updated, and their builds stop if packages with critical or high vulnerabilities are detected.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: install .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates

- **Pre-update checks:** review database issues and required permissions before starting an update. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Removal notices:** the wizard and scheduled updates flag features that will be removed and could affect the update. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Preparation and operation:** the Updater can update itself, complete longer preparations and prepare the next version overnight; in Docker, it follows the wizard steps and displays a summary. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Faster checks:** updates check tables without user changes and the configuration copy sooner; the version-change window also closes when the connection is restored. [More information](../../1Deployment/3Updater/UpdateFlow.md)

### Configuration and administration

- **Configuration values:** fill in values, formats, icons and alternatives using page data. [More information](../../1Deployment/2ConfigWizard/Configuration.md)
- **Application settings:** administrators can view and edit settings from their settings screen; you can also set how long calls between the frontend and backend can run. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source and objects and collections by project. In development, configuration changes take effect on the next request without reloading the cache. [More information](../../Help/Administration/ControlPanel.md)
- **Secure configuration:** connection strings remain encrypted during IIS preloading, and connection settings explain what the “encrypt” attribute means. [More information](../../1Deployment/2ConfigWizard/EncryptedSettings.md)
- **System alerts:** monitoring improves alerts about disabled cleanup tasks and old backups.

### Installation and deployment

- **Application status:** the `/health` endpoint lets you check whether the application and its databases are available.
- **Deployment resources:** the installation advisor compares configuration and available space with the calculator’s recommendations, which help you choose servers based on expected usage.
- **Product export:** when exporting a project as a product, you can choose whether to include its connection’s data model. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Docker:** the documentation explains how to update using images and keep customizations on the maintenance page. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Installations and updates:** translations, static data and other content load faster.

### Development and object setup

- **Object filters:** create and configure them from the object wizard, with the required properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Tables:** the wizard lets you choose the schema when creating a table in a new database.
- **Menus and collections:** manage 2026 skin menu nodes with the right mouse button and configure collections from the object workbench. [More information](../../Help/Administration/Skin2026.md)
- **Scripts and processes:** generate scripts from quick access, use C# 14 in built-in processes and recompiled views, and have scripts follow the user’s culture and wait for processes to finish.
- **Page design:** place modules with the right mouse button or by dragging them, and change the layout from a clearer toolbar. The Ctrl+Shift+M shortcut no longer opens this option without design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Project export:** check which .NET SDK will be used and get a warning if it is too old. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Interface and navigation

- **2026 skin:** search works in the Users, Roles, Faculties and Profiles tabs; it also adds shortcuts for searching, viewing favourites and recent pages, navigating and working with records. [More information](../../Help/Administration/Skin2026.md)
- **Designers:** markers in the tour editor follow the selected item as you scroll, and designers automatically enter development mode when they sign in.
- **Lists and kanban:** search distinguishes between filtering the current page and searching all results; kanban boards show “No results” if the board record does not exist. [More information](../../Help/Modules/Kanban.md)
- **Side menu:** Import appears only when an import configuration is active; dragging selects a menu item only when the drag starts on that same item.
- **Notices and versions:** startup notices appear in order, and update information includes patches and beta versions. Notices also show whether WebSocket is blocked and who enabled maintenance.
- **jQuery:** Flexygo moves to jQuery 3 and identifies legacy code you need to adapt. [More information](../../1Deployment/3Updater/JQuery3.md)

### Integrations and artificial intelligence

- **Email with Microsoft 365:** send application email without using a user’s password; automated messages are also identified to prevent automatic replies and duplicate tickets. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedures and data:** stored procedures accept empty parameters as NULL, and objects saved with JSON procedures support numeric and GUID keys when inserting or updating records. [More information](../../Help/Programming/CustomStored.md)
- **Brevo:** add or remove contacts from a list using only their email address.
- **AI assistants:** query parameterized data views and validate values against their declared type. With MCP, they can also work with Flexygo screens, subject to user approval. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP:** improves tool approvals and lets you track the progress of long-running processes. [More information](../../Help/AIAssistants/3Decisions.md)

### Security and performance

- **Content protection:** form, editing field and record content is protected against the execution of dangerous code.
- **Installers:** no longer include test settings with local credentials.
- **PDF documents:** signing is protected against a security vulnerability.
- **Role permissions:** are enforced when viewing records and saving changes. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Page loading:** pages, modules and processes open faster by reusing their definitions in memory. Configuration and several screens also load sooner, and database updates show progress by phase and table.

### Data, reports and offline apps

- **Offline sync:** offline synchronization receives documents and images, preserves their category and applies deletions made on the device. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Reports:** the designer offers more translated text, and you can export reports and lists to Excel at the same time without mixing up the files.
- **Processes:** hidden or locked parameters support configured values and check whether those values can be retrieved; generic buttons can also be left without an icon.
- **Form validation:** errors display their translations instead of showing only the required-field message. [More information](../../Help/Programming/FormValidators.md)

## Fixes

??? note "See the fixes in this version"

    - **Updater and installation:** updates wait for both the web and server parts to finish; reconnection, file loading after updates and several wizard steps are fixed, including detecting and reusing databases.
    - **Configuration:** access to settings, saving with the cache disabled, startup with read-only settings, telemetry and database connection handling are fixed. [More information](../../Help/Administration/AppSettings.md)
    - **Sign-in and security:** LDAP validation, SMS codes and Microsoft sign-in in the offline app work again. Permissions, data protection, blocked sessions and vulnerabilities are addressed; WebAPI and MCP enforce allowed origins and run processes only on their defined objects. [More information](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Integrations and AI:** offline searches and validation, default values when creating records and signed webhook requests are fixed. Assistants respect filters, permissions and language, and notify users when the server becomes unavailable. [More information](../../Help/AIAssistants/2Reference.md)
    - **Filters, views and forms:** filters with dates, quotation marks, accents or braces, empty parameters and view counts work correctly again. Field resizing and conditions in lists, charts, kanban, planners and records are also fixed. [More information](../../Help/Modules/ObjectFilters.md)
    - **Interface and lists:** reconnection behind an HTTPS proxy, busy startup, unread notices, duplicate columns and several list and view issues are fixed. Images for page layouts also display again on Linux and Docker.
    - **Development and processes:** async and generator functions in scripts run again, and projects created from the 10.1 template start correctly. Processes on objects with composite keys and confirmations when overwriting data through MCP are also fixed. [More information](../../2ProductDevelopment/MCP/4Tools.md)
    - **Reports and scheduled tasks:** related reports use the correct record and filters, Crystal Reports works with Windows authentication, and schedules and tasks calculate dates and stop correctly when IIS restarts or updates.
    - **Records and other items:** dependent list values, exports, the timeline, notifications in the 2022 skin and several security, filter, form and view issues are fixed.

## Deprecated

- **Updater:** Install the .NET 10 Hosting Bundle on your IIS servers before updating to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **Deployment:** From 10.1 Flexygo uses jQuery 3 instead of jQuery 2.2.4: adapt your project's JavaScript and templates before you update, because some things break from day one. The way back to jQuery 2.2.4 goes away in 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **System requirements:** The configuration database requires SQL Server 2017 or later. [More information](../../1Deployment/SystemRequirements.md)
