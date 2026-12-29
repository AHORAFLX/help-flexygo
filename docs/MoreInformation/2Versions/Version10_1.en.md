# Version 10.1

Flexygo 10.1 updates the platform to .NET 10 and strengthens monitoring, security and version management. It also brings improvements for developing, deploying and working with the application, including faster navigation.

## What to check in your product when moving to 10.1

If your product or project has its own code, templates, processes or integrations, check this before you update:

- **jQuery 3:** adapt your JavaScript and close the tags in your templates. [Adapt your code to jQuery 3](../../1Deployment/3Updater/JQuery3.md)
- **.NET 10:** install the Hosting Bundle on the servers and update your solution. [Install .NET 10](../../1Deployment/3Updater/Net10Runtime.md)
- **SQL Server 2017 or later** for the configuration database. [System requirements](../../1Deployment/SystemRequirements.md#sql-server)
- **Security improvements:** some processes, permissions, integrations and screens may need a change, starting with the hidden or locked parameters of processes. [What changes and how to adapt it](../../1Deployment/3Updater/SecurityChanges.md)
- **Libraries no longer included:** if your code uses SheetJS, pdfmake, lodash or another one on the list, include it in your product. [Which libraries they are and what to do](../../1Deployment/3Updater/UpgradeNotes.md#removed-libraries)
- **Configuration changed with SQL:** do not write directly to the configuration database. If something of yours does, the server's cache has to be reloaded to see the change. [Why and how](../../1Deployment/3Updater/UpgradeNotes.md#configuration-by-sql)

With Docker you do not have to install .NET 10: the images already include it. If you build your own product, also install the [.NET 10 SDK](../../1Deployment/3Updater/Net10Runtime.md#sdk-10) where you build.

With that ready, update from [Version management](../../1Deployment/3Updater/VersionManagement.md). The updater makes the backups and, if something fails, goes back to the previous version. Before it starts you will see a warning with the [features that 10.1 removes](../../1Deployment/3Updater/VersionManagement.md#removed-items). With Docker you update [as usual](../../1Deployment/3Updater/DockerUpdate.md).

## Problems you may find on the server { #server-101 }

For whoever administers the server. **These are not steps to do beforehand**: if your 10.0 already works well on that server, you normally do not have to touch anything. They are the two most common problems and how to solve them from the start.

!!! warning "There is a proxy in front and it does not let WebSockets through"
    **What you notice:** the application opens from outside, but real-time notices do not arrive or the connection is lost, while inside the server it works well.

    **What to do:** allow WebSockets on the proxy (Apache, nginx, IIS with ARR or a WAF). The guide has [how to check it and the settings for each proxy](../../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md), also if IIS is on `https`.

!!! warning "IIS does not let PUT and DELETE through, or blocks the application"
    **What you notice:** the application does not open and returns **500.19** with code **0x80070021**, or it opens but editing and deleting through the WebAPI returns **405**.

    **What to do:** allow the `modules` and `handlers` sections in IIS, and remove WebDAV from the application. The guide explains [how to do it for your site or for the whole server](../../1Deployment/IisWebDav.md).

## Highlights

### Flexygo on .NET 10

Flexygo moves to .NET 10 and updates server and browser components to reduce known vulnerabilities. Before upgrading, install the .NET 10 Hosting Bundle on the server; if you build products with Flexygo, update them too using `flexygo-product update`.

![Flexygo on .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: .NET requirements](../../1Deployment/3Updater/Net10Runtime.md)

### Health and resources

A new panel brings together the application's status, metrics and settings to help you monitor and optimise it. Check alerts, recommendations and connected users; changes are recorded, and suggested indexes can be undone. Find it under Administration > Environment > Health and resources, or on the skin 2026 dashboard.

![Health and resources](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health and resources](../../Help/Administration/HealthPanel.md)

### Two-factor authentication

Protect sign-in with an authenticator app and a second code. Enable it from your profile menu using a QR code and save the ten recovery codes; administrators can reset the settings from the user record if needed.

![Two-factor authentication](../../docs_assets/images/Versions/Version10_1/two-factor-app.png)

[More information: multi-factor authentication](../../Help/Information/MFA.md)

### Email with Microsoft 365

Send application email through Microsoft 365 without using a user's password. Set it up with a Microsoft Entra application in the installation wizard or application settings; you can restrict it to one mailbox and receive alerts about secrets that are expiring or rejected.

![Email with Microsoft 365](../../docs_assets/images/Versions/Version10_1/microsoft365-mail.png)

[More information: email with OAuth](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Keyboard shortcuts

Press Ctrl+K to open favourites and recent pages, then use the arrow keys and Enter to choose. In skin 2026, / searches the visible list and ? shows the shortcuts; they work without disrupting typing, even when a dialog or side panel is open.

![Keyboard shortcuts](../../docs_assets/images/Versions/Version10_1/search-shortcuts.png)

[More information: keyboard shortcuts](../../Help/Information/KeyboardShortcuts.md)

### Scheduled updates

Schedule, change or cancel updates to run in the background at a time you choose. Flexygo prepares the version in advance and enables maintenance mode when the update starts; it turns it off when the update finishes. You’ll be notified when it’s done or if a problem prevents completion.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

## Other new features

### Installation and deployment

- **Installation advisor:** checks SQL Server compatibility and adjusts resource recommendations to the available capacity. [More information](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Resource calculator:** recommends the servers needed for the application's intended workload.
- **Docker deployment:** updates follow the wizard, show a summary and let administrators review pending custom differences. [More information](../../1Deployment/4Docker/index.md)
- **Project export:** choose whether to include a connection's data model and check which .NET SDK will be used. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Availability check:** the `/health` endpoint lets you check the application and its databases.

### Updates

- **Pre-update checks:** review database issues, required permissions and features that will be removed before updating. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** can update itself and complete preparation steps that exceed the usual timeout. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** updates follow the wizard's flow and finish with a summary of the result. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Overnight preparation:** a task prepares the next version in the background and records the result. [More information](../../1Deployment/3Updater/VersionManagement.md)

### Configuration and performance

- **Application settings:** administrators can view and change them from the application settings screen. [More information](../../Help/Administration/AppSettings.md)
- **Page values:** menus, lists and other configured data can be filled with the page's values and formats.
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Development settings:** changes take effect on the next request without reloading the cache.
- **Faster loading:** pages, modules, processes, API calls and lists reuse settings to open sooner.

### Development and customisation

- **Object filters:** create and configure them in the object wizard with their properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Object wizard:** select the schema when creating a table in a new database.
- **Page design:** place modules using the right mouse button or by dragging them, and change their layout from a clearer toolbar. [More information](../../Help/Modules/ModuleManagement.md)
- **Menus in skin 2026:** manage nodes with the right mouse button and access their editing and configuration options. [More information](../../Help/Administration/Skin2026.md)
- **Development code:** integrated processes and views recompiled at runtime can use C# 14.
- **Collections:** configure their settings from the object workbench.

### Interface and navigation

- **Skin 2026 shortcuts:** navigate, work with records and access design options using the keyboard. [More information](../../Help/Administration/Skin2026.md)
- **Administration search:** skin 2026 adds a search box to Users, Roles, Faculties and Profiles. [More information](../../Help/Administration/Skin2026.md)
- **Skin 2026 navigation:** better preserves your context when refreshing or returning to a page. [More information](../../Help/Administration/Skin2026.md)
- **List search:** distinguishes between filtering the current page and searching all results.
- **HTTPS proxy:** page refresh is available again after restarting the application. [More information](../../1Deployment/6ReverseProxy/index.md)
- **Dark mode:** the image cropper and skeleton views in skin 2026 adapt to this mode. [More information](../../Help/Administration/Skin2026.md)

### Security and access

- **SMS verification:** users can receive and request new codes during sign-in.
- **Protected content:** forms, templates and editing fields prevent their content from running code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Role restrictions:** editing rules also apply to saved values, and visibility filters apply when reading records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **PDF signing:** document signing is protected against a security vulnerability.
- **WebAPI token:** you can request it using an email address as well as a username. [More information](../../Help/Programming/WebAPI.md)

### Integrations and artificial intelligence

- **MCP:** totals, counts and sums respect each user's permissions, and you can also follow long-running processes. [More information](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
- **AI assistants:** query data views with parameters and validate values against the expected type. [More information](../../Help/AIAssistants/2Reference.md)
- **Screens with MCP:** connected assistants can work with Flexygo screens when you approve. [More information](../../Help/AIAssistants/2Reference.md)
- **Webhooks:** return process results and preserve signed requests. [More information](../../Help/Programming/ApprovalsAndWebhooks.md)
- **Brevo:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)

### Applications and data

- **Offline sync:** downloads documents and images, respects categories and filters, and reflects deletions made on the device. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Data sync:** preserves fields that were not received from an offline application. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Maps:** choose Google, open maps or automatic selection without depending on a Google key. [More information](../../Help/Modules/Maps.md)
- **Kanban boards:** show “No results” if the board record does not exist instead of remaining stuck loading. [More information](../../Help/Modules/Kanban.md)

## Fixes

??? note "See the fixes in this version"

    - **Updater:** updates wait for both web and server work to finish, offer later versions and no longer get stuck on unsupported compressed backups. [More information](../../1Deployment/3Updater/UpdateFlow.md)
    - **Configuration and databases:** saving, telemetry and status checks work again; recovery, database checks and connections are also corrected. [More information](../../Help/Administration/AppSettings.md)
    - **Installation and deployment:** installation progress is preserved when resuming, and startup in IIS, Docker updates and deployment to existing databases are corrected. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Forms, filters and views:** validation, searches with special characters, empty parameters, resizable fields, and filtered and sorted lists work again. [More information](../../Help/Modules/ObjectFilters.md)
    - **Development:** scripts, projects from the 10.1 template, widget saving and page management on SQL Server 2017 and 2019 are corrected. [More information](../../2ProductDevelopment/2Template.md)
    - **Reports and processes:** related reports use the correct record and filters; Windows authentication and several process parameters are also corrected. [More information](../../Help/Programming/Events.md)
    - **Sign-in and offline applications:** Microsoft and LDAP sign-in, and the handling of credential and connection errors, are corrected. [More information](../../Help/OfflineApp/AccessandDescription.md)
    - **Integrations and AI:** permissions, filters and processes in WebAPI and MCP, MySQL connections and AI assistant queries are corrected. [More information](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Interface and lists:** page and list loading, record titles, notifications, dropdown searches and module display are corrected. [More information](../../Help/Administration/Skin2026.md)
    - **Security:** vulnerabilities, Swagger and WebAPI access, connection protection and origin restrictions are corrected; locked accounts still cannot sign in. [More information](../../Help/Programming/WebAPISecurity.md)
