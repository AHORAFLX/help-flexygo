# Version 10.1

Flexygo 10.1 updates the platform to .NET 10 and makes it easier to manage application updates, deployment and monitoring. It also adds tools to help you work more securely and efficiently, both as an administrator and as a developer.

## Highlights

### Scheduled updates

Schedule an update to run in the background at a time you choose, or change or cancel it from the version information. The application enters maintenance mode during the update and becomes available again when it finishes; administrators receive notifications by email and in the notification bell.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources

View application alerts, recommendations, connected users and metrics in one panel, alongside settings and optimization suggestions. You can review recorded changes and undo suggested indexes. The panel is available to administrators and from the skin 2026 dashboard.

![Health and resources](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: application health](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before updating, install the .NET 10 Hosting Bundle on the server. Products built with Flexygo must also be updated; builds stop if they detect packages with critical or high vulnerabilities.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: .NET 10 requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and installation

- **Pre-update checks:** review database issues, required permissions and the effects of features being removed before confirming an update. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** it can update itself and complete long preparation tasks; it also checks unchanged tables and the configuration copy faster. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Overnight preparation:** prepares the next version in the background and records the task result.
- **Docker:** updates follow a wizard and end with a summary; the guide explains image-based updates and how to keep maintenance customizations. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Faster installations:** installations and updates load translations, static data and other content sooner.

### Deployment and resources

- **Service status:** the `/health` endpoint lets you check whether the application and its databases are available.
- **Installation advisor:** compares configuration and available space with the resource calculator’s recommendations. [More information](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Sizing:** calculates the recommended servers based on how the deployment will be used.
- **Product export:** when exporting a project, you can choose whether to include its connection’s data model. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Configuration and administration

- **Dynamic values:** configuration can fill in page data using values, formats and expressions.
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Configuration changes:** in development, changes take effect on the next request without reloading the cache. [More information](../../Help/Administration/AppSettings.md)
- **Application settings:** administrators can view and change settings on their settings screen; they can also configure how long frontend-to-backend calls can take. [More information](../../Help/Administration/AppSettings.md)

### Development tools

- **Filters:** create and configure filters in the object wizard, with the required properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Tables:** the wizard lets you select a schema when creating a table in a new database.
- **Page design:** place modules by right-clicking or dragging them, change the layout and use Ctrl+Shift+M if you have design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Scripts:** generate them from quick access and make them follow the user’s culture or wait for processes to finish.
- **Collections:** configure their settings from the object workbench.

### Integrations and artificial intelligence

- **Microsoft 365:** send application email without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Stored procedures:** support empty parameters as NULL and avoid errors when updating parameters or displaying sensitive connection data. [More information](../../Help/Programming/CustomStored.md)
- **JSON procedures:** objects support numeric keys and GUIDs when inserted or updated. [More information](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)
- **AI assistants:** query parameterized data views and validate values against their declared types; through MCP, they can work with Flexygo screens with the user’s approval. [More information](../../Help/AIAssistants/2Reference.md)

### Interface and user experience

- **Skin 2026:** adds shortcuts for searching, navigating, working with records and accessing design options. [More information](../../Help/Information/KeyboardShortcuts.md)
- **Administration search:** in skin 2026, the search box works in the Users, Roles, Faculties and Profiles tabs. [More information](../../Help/Administration/Skin2026.md)
- **Menu:** in skin 2026, edit and manage it with the right mouse button; dragging selects it only when you start on the same item. [More information](../../Help/Administration/Skin2026.md)
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **List search:** distinguishes between filtering the current page and searching all results.

### Security and control

- **Safe content:** form, list and editing-field content is cleaned to remove dangerous code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Role permissions:** visibility and editing restrictions apply when viewing and saving records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Installers:** no longer include the test configuration with local credentials.
- **Monitoring:** improves alerts about disabled cleanup tasks and old backups.

### Performance and compatibility

- **Screen loading:** pages, modules and processes open faster by reusing their definitions in memory.
- **Database updates:** configuration and several screens load faster, and progress shows the update phases and tables.
- **jQuery 3:** Flexygo moves to this version and provides help to find older code before adapting projects. [More information](../../1Deployment/3Updater/JQuery3.md)
- **.NET:** exported projects show which SDK will be used and warn if it is too old; built-in processes and recompiled views can use C# 14. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

## Fixes

??? note "See the fixes in this version"

    - **Configuration:** access to and saving of settings, startup with read-only settings, connection protection and diagnostic data reporting are fixed.
    - **Installation and deployment:** database detection, package selection, deployment to an existing database, and startup on IIS, Linux and Docker are fixed.
    - **Filters and views:** values containing quotes, accents or braces, dates across time zones and empty parameters work correctly again.
    - **Forms and lists:** fixes cover the designer, print filters and permissions, dependent values, exports and the display of special characters.
    - **Development:** projects from the 10.1 template, page scripts and tools for creating and updating records work correctly again.
    - **Reports and processes:** related reports and Crystal Reports are fixed, along with processes using composite keys and hidden parameters.
    - **Sign-in:** Microsoft sign-in in the offline app, SMS codes and LDAP password validation work correctly again.
    - **Integrations and AI:** fixes cover default values, signed requests, MCP sessions, assistant permissions and filters, and MySQL connections.
    - **Interface:** fixes cover reconnection behind an HTTPS proxy, loading after a busy startup, notifications, modules and several views.
    - **Security and scheduled tasks:** fixes cover vulnerabilities, WebAPI and MCP origin and process controls, access restrictions, and scheduled task timing and shutdown.

## Deprecated

- **jQuery:** jQuery 2.2.4 will be removed in Flexygo 10.2; adapt your projects to jQuery 3. [More information](../../1Deployment/3Updater/JQuery3.md)
- **GIPE designer:** is no longer available; manage workflows from the generic editing page.
