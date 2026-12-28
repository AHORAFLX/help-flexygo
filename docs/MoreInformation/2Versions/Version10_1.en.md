# Version 10.1

Flexygo 10.1 renews application updates and deployment, and adds more tools to manage, develop and integrate your applications. It also strengthens security and improves the experience in the 2026 skin and offline apps.

## Highlights

### Scheduled updates

Schedule, change or cancel an update from the version information, and review the action before confirming it. Flexygo prepares the version and installs it in the background at the scheduled time; maintenance mode is enabled during the process, and administrators are notified when it finishes.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources

View application alerts, recommendations, connected users, metrics and settings in one panel. You can also review suggestions to optimize the application, undo recommended indexes and see a record of changes. The panel is available to administrators and from the 2026 skin dashboard.

![Health and resources](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health panel](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before upgrading, install the .NET 10 Hosting Bundle on the server; products built with Flexygo must also be updated, and builds will stop if they use packages with critical or high vulnerabilities.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: .NET requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and deployment

- **Pre-update checks:** review database issues, required permissions, features being removed and warnings before updating. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** it can update itself, and preparation tasks can continue even if they exceed the usual timeout. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** an update wizard ends with a summary; the version guide explains how to use images, and the maintenance page preserves your customizations. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Availability check:** the `/health` endpoint lets you check whether the application and its databases are available.
- **Deployment planning:** the installation advisor compares your environment with resource recommendations, and the calculator estimates the servers needed for the expected usage.
- **Product export:** when exporting a project, you can choose whether to include its connection’s data model and check which .NET SDK will be used. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Administration and settings

- **Application settings:** administrators can view and edit them from their settings screen; in development, changes take effect on the next request. [More information](../../Help/Administration/AppSettings.md)
- **Settings:** fill in values, formats, icons and alternatives using page data, and set how long frontend-to-backend calls can run. [More information](../../1Deployment/2ConfigWizard/Configuration.md)
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **System email:** send email through Microsoft 365 without using a user’s password; automated emails are identified to prevent auto-replies and duplicate tickets. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Development tools

- **Object filters:** create and configure them in the object wizard, with the required properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Tables:** when creating a table in a new database, the wizard lets you select the schema.
- **Scripts:** generate them from quick access; they respect the user’s culture and can wait for processes to finish.
- **C# 14:** integrated processes and views recompiled at runtime can use it.
- **Collections:** configure them from the object workbench.
- **2026 skin menus:** manage their nodes with the right mouse button and use the new shortcuts to search, navigate, and view favorites and recent pages. [More information](../../Help/Information/KeyboardShortcuts.md)

### Integrations and artificial intelligence

- **Microsoft 365:** configure application email without relying on a user account password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **AI assistants:** they can query data views with parameters and validate values against their declared type. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP and screens:** assistants can work with Flexygo screens when the user approves the action. [More information](../../Help/AIAssistants/3Decisions.md)
- **Brevo:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)
- **Procedures and JSON data:** support empty parameters as NULL and numeric or GUID keys when inserting and updating objects. [More information](../../Help/Programming/CustomStored.md)

### Interface and user experience

- **Search in the 2026 skin:** works in the Users, Roles, Faculties and Profiles tabs. [More information](../../Help/Administration/Skin2026.md)
- **Navigation:** the 2026 skin adds shortcuts to search, view favorites and recent pages, navigate and work with records. [More information](../../Help/Information/KeyboardShortcuts.md)
- **Module placement:** use the right mouse button or drag, and change the layout from a clearer toolbar. [More information](../../Help/Modules/ModuleManagement.md)
- **Development:** designers automatically enter development mode when they sign in; designer and MCP changes take effect on the next request. [More information](../../Help/Administration/Skin2026.md)
- **Lists and kanban:** search distinguishes between filtering the current page and searching all results; kanban boards show “No results” if the board record is missing. [More information](../../Help/Modules/Kanban.md)

### Offline apps and maps

- **Offline sync:** downloads documents and images, preserves each application’s own resources and keeps fields that were not received. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Processes:** hidden or locked parameters can use configured values and check whether those values can be retrieved.

### Security

- **Two-factor authentication:** protect sign-in with an authenticator app. [More information](../../Help/Information/MFA.md)
- **Content protection:** forms, tooltips, popovers, records and editing fields protect their content from executing code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Visibility permissions:** are enforced when viewing and saving records, including through forms and calls. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Installers:** no longer include test settings with local credentials; PDF document signing is also protected against a vulnerability. [More information](../../MoreInformation/4Security/VulnerabilityManagement.md)

### Performance and reports

- **Page loading:** pages, modules and processes open faster by reusing their definitions in memory.
- **Database updates:** settings and several screens load faster, and progress is shown for each phase and table. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Reports:** designing requires the appropriate permission and the Report Designer license; you can export reports and lists to Excel at the same time without mixing up the files.

## Fixes

??? note "See the fixes in this version"

    - **Updater:** offers only later versions again, waits for both the web and server parts to finish, and preserves access and connection during the process. [More information](../../1Deployment/3Updater/UpdateFlow.md)
    - **Settings and deployment:** fixes restore settings saves, file loading after updates, startup in IIS with inherited settings, and database detection during installation. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Sign-in and security:** LDAP and Microsoft sign-in in the offline app, SMS codes and session renewal work again; permissions and protections are also corrected. [More information](../../Help/Information/MFA.md)
    - **WebAPI, MCP and integrations:** allowed origins and user permissions are enforced, process execution is limited to the relevant object, and connections and webhooks are corrected. [More information](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **AI assistants:** they again respect filters, sorting, permissions, language and schemas; they also say when you can retry after a restart or outage. [More information](../../Help/AIAssistants/2Reference.md)
    - **Interface:** fixes restore reconnection behind an HTTPS proxy, loading after a busy startup, images on Linux and Docker, and several notices, menus and views.
    - **Forms, lists and filters:** resizing, dependent values and exports work again; conditions are validated and values with quotes, accents or braces are supported. [More information](../../Help/Modules/ObjectFilters.md)
    - **Processes, views and schedules:** fixes restore empty parameters, composite keys, view counts and filters, and correct date and time calculations. [More information](../../Help/Modules/SchedulerCalendar.md)
    - **Reports:** related reports use the correct record and filters again, and Crystal Reports can be generated with Windows authentication.
    - **Installation and products:** fixes restore selection of an alternative package source, reuse of existing databases and frontend startup for projects created with the 10.1 template. [More information](../../1Deployment/1Installer/Introduction.md)

## Deprecated

- **IIS:** install the .NET 10 Hosting Bundle on your servers before upgrading to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** Flexygo 10.1 uses jQuery 3 instead of jQuery 2.2.4. Adapt your project’s JavaScript and templates; the option to return to jQuery 2.2.4 is removed in version 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** the configuration database requires SQL Server 2017 or later. [More information](../../1Deployment/SystemRequirements.md)
