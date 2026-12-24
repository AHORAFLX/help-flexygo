# Version 10.1

Flexygo 10.1 updates the platform to .NET 10 and refreshes the update process, with more ways to schedule and check each change. It also brings new administration tools, improvements for building and integrating applications, and a more responsive interface.

## Highlights

### Scheduled updates

Schedule, change, or cancel an update so it runs in the background at a time you choose. You can review the action and preview it before it starts; maintenance mode is enabled during the update, and administrators are notified when it begins and finishes.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources panel

Use a single panel to check application alerts, recommendations, connected users, and metrics, along with settings and optimization suggestions. Changes are recorded, and you can undo suggested indexes. The panel is available to administrators and from the skin 2026 dashboard.

![Health and resources panel](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health panel](../../Help/Administration/HealthPanel.md)

### Flexygo on .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before updating, install the .NET 10 Hosting Bundle on the IIS server. Products must also be updated, and builds will stop if they contain packages with critical or high vulnerabilities.

![Flexygo on .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: .NET requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and deployment

- **Pre-update checks:** review database issues, permissions, features being removed, and possible effects before confirming an update. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** it can update itself, complete long preparation tasks, and prepare the next version overnight, recording the task result. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** a wizard guides the update and shows a final summary; the help explains image-based updates and how to preserve maintenance page customizations. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Availability check:** the `/health` endpoint lets you check whether the application and its databases are available.
- **Deployment resources:** the advisor compares the installation with the calculator’s recommendations, which estimate the servers needed for the expected usage.
- **Product export:** when exporting a project, you can choose whether to include its connection’s data model. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Update requirements:** adapt JavaScript and templates to jQuery 3 before updating; the configuration database requires SQL Server 2017 or later. [More information](../../1Deployment/3Updater/JQuery3.md)

### Configuration and administration

- **Configuration values:** fill in values, formats, icons, and alternatives using page data. [More information](../../Help/Administration/AppSettings.md)
- **Application settings:** administrators can view and edit them from the application settings screen. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Configuration changes:** in development, they take effect on the next request without reloading the cache; you can also set how long frontend-to-backend calls can run. [More information](../../Help/Administration/AppSettings.md)
- **Email with Microsoft 365:** send application email without using a person’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Development tools

- **Object filters:** create and configure them in the object wizard, including their properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Module layout:** place modules with a right-click or by dragging, change the layout, and use Ctrl+Shift+M if you have design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Table creation:** when creating a table in a new database, the wizard lets you choose the schema.
- **Scripts:** generate them from the quick access menu, respect the user’s culture, and allow processes to finish before continuing.
- **Object design:** configure collection settings from the object workbench; integrated processes and views recompiled at runtime can use C# 14.
- **Project export:** check which .NET SDK will be used and get a warning if it is too old. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Integrations and artificial intelligence

- **AI assistants:** query parameterized data views and validate values against their declared types. [More information](../../Help/AIAssistants/2Reference.md)
- **Flexygo screens and MCP:** connected assistants can work with them, with user approval. [More information](../../Help/AIAssistants/3Decisions.md)
- **Stored procedures:** accept empty parameters as NULL and avoid errors when updating parameters or displaying connection passwords. [More information](../../Help/Programming/CustomStored.md)
- **JSON procedures:** saved objects support numeric keys and GUIDs when inserted or updated. [More information](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** add or remove contacts from a list using only their email address.

### Interface and navigation

- **Skin 2026 search:** the search box works in the Users, Roles, Faculties, and Profiles tabs. [More information](../../Help/Administration/Skin2026.md)
- **Skin 2026 shortcuts:** get quicker access to search, favorites, recent pages, navigation, and records. [More information](../../Help/Information/KeyboardShortcuts.md)
- **Menu:** in skin 2026, edit and manage it with a right-click; when dragging, an item is selected only if you start on that same item. [More information](../../Help/Administration/Skin2026.md)
- **Maps:** choose Google, open maps, or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **jQuery 3:** Flexygo moves on from jQuery 2.2.4; adapt your project’s legacy code. [More information](../../1Deployment/3Updater/JQuery3.md)

### Data, forms, and offline work

- **Offline documents and images:** synchronization receives them, preserves their category, and applies deletions made on the device. [More information](../../Help/Modules/DocAndImageManager.md)
- **Process parameters:** hidden or locked parameters keep their values and warn you if they need a record that is unavailable.
- **Form validation:** errors show their translations, not just the required-field message. [More information](../../Help/Programming/FormValidators.md)
- **Views:** fields that are not needed in the scheduler legend are no longer required. [More information](../../Help/Modules/SchedulerCalendar.md)

### Security and maintenance

- **Form content:** content in forms, lists, and edit fields is cleaned to remove dangerous code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Role permissions:** visibility and editing restrictions apply when viewing and saving records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Monitoring alerts:** notifications for disabled cleanup tasks and old backups are improved.
- **Automated email:** messages are identified to prevent automatic replies and duplicate tickets.

### Performance and reporting

- **Pages and processes:** their definitions are reused in memory so they open faster.
- **Installation and updates:** translations, static data, and other content load faster; database updates show progress by phase and table. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Excel exports:** export reports and lists at the same time without the files getting mixed up.
- **List search:** distinguish between filtering the current page and searching all results.

## Fixes

??? note "See the fixes in this version"

    - **Configuration:** access, settings, updates, and AI assistants respect the defined configuration; saving is immediate again when the cache is disabled. [More information](../../Help/Administration/AppSettings.md)
    - **Deployment and installation:** the application finds its files after an update and starts on IIS with inherited ASP.NET settings; wizards recognize existing databases and distinguish missing ones from credential errors. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Sign-in:** Microsoft sign-in in the offline app, SMS verification, and LDAP password validation work again.
    - **Interface:** reconnection through an HTTPS proxy and pages, menus, and views after busy sign-ins work again; alerts, titles, and duplicate items are also corrected. [More information](../../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md)
    - **Forms and filters:** field resizing, searches with quotes, accents, or braces, and date filters using the correct time zone work again. [More information](../../Help/Modules/ObjectFilters.md)
    - **Lists and views:** filters and print permissions, values containing dollar signs, additional conditions, and skin 2026 content are corrected; exports display values as text.
    - **Integrations and WebAPI:** default values and signed requests work again; WebAPI and MCP respect allowed origins and run each process only on its object. [More information](../../Help/Programming/WebAPISecurity.md)
    - **Artificial intelligence:** assistants respect filters, sorting, permissions, and language when querying data, and can notify you when the server becomes unavailable. [More information](../../Help/AIAssistants/2Reference.md)
    - **Security:** issues with sign-in, sensitive data in logs, MCP sessions for locked accounts, unauthenticated Swagger content, and vulnerabilities in dependencies are fixed. [More information](../../MoreInformation/4Security/VulnerabilityManagement.md)
    - **Reports, processes, and tasks:** related and Crystal Reports, processes with composite keys, empty parameters, and scheduler calculations are corrected; tasks stop properly when restarting or updating on IIS.

## Deprecated

- **IIS:** install the .NET 10 Hosting Bundle before upgrading to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md) [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** adapt your project’s JavaScript and templates to jQuery 3 before upgrading; the option to return to jQuery 2.2.4 will be removed in version 10.2. [More information](../../1Deployment/3Updater/JQuery3.md) [More information](../../1Deployment/3Updater/JQuery3.md)
- **Configuration database:** SQL Server 2017 or later is required. [More information](../../1Deployment/SystemRequirements.md) [More information](../../1Deployment/SystemRequirements.md)
