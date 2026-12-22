# Version 10.1

Flexygo 10.1 adds scheduled updates and a panel for checking your application’s health and resources. It also updates the platform to .NET 10 and expands the tools for configuring, deploying and integrating your applications.

## Highlights

### Scheduled updates

Schedule an update to run in the background at a time you choose, or change or cancel the schedule from the version information. The application turns on maintenance mode during the process and notifies administrators when it finishes.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources panel

Check your application’s alerts, recommendations, connected users and metrics in one panel, alongside its settings and optimization suggestions. Changes are recorded, and you can undo suggested indexes. The panel is available to administrators and from the skin 2026 dashboard.

![Health and resources panel](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: health panel](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before upgrading, install the .NET 10 Hosting Bundle on the server. Products built with Flexygo must also be updated using `flexygo-product update`.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: install .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates

- **Pre-update checks:** review database issues, permissions and the possible effects of features being removed before updating. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Update process:** the Updater can update itself, complete lengthy preparations and guide Docker updates through to a summary. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Automatic preparation:** you can prepare the next version overnight in the background and check the task result. [More information](../../1Deployment/3Updater/VersionManagement.md)

### Installation and deployment

- **Availability check:** the `/health` endpoint lets you check whether the application and its databases are available.
- **Deployment resources:** the advisor compares your configuration and available space with the calculator’s recommendations, and the calculator also estimates the required servers.
- **Product export:** when exporting a project, you can choose whether to include the data model for its connection. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Docker updates:** the guide explains how to update using images and keep customizations to the maintenance page. [More information](../../1Deployment/3Updater/DockerUpdate.md)

### Configuration and administration

- **Values and formats:** configuration lets you fill in page, list and menu values, and format data. [More information](../../Help/Templates/Formats.md)
- **Control panel:** separates items by source and organizes objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Application settings:** administrators can view and edit settings from the application settings screen. [More information](../../Help/Administration/AppSettings.md)
- **Development settings:** changes take effect on the next request without reloading the cache; you can also set how long frontend calls wait for the backend. [More information](../../1Deployment/2ConfigWizard/AppSettingsReference.md)

### Development tools

- **Object wizard:** create and configure filters with their properties and buttons, and select the schema when creating a table in a new database. [More information](../../Help/Modules/ObjectFilters.md)
- **Module layout:** place modules by right-clicking or dragging them, change their layout and use Ctrl+Shift+M if you have design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Development shortcuts:** generate scripts from quick access and configure a collection’s settings from the object workbench.
- **Code and scripts:** built-in processes and views recompiled at runtime can use C# 14; scripts respect the user’s culture and can wait for processes.
- **Project export:** check which .NET SDK will be used and get a warning if it is too old. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Integrations and artificial intelligence

- **Email with Microsoft 365:** send application emails without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedures and data:** stored procedures support empty parameters as NULL, and JSON procedures accept numeric keys and GUIDs when saving objects.
- **Brevo:** add or remove contacts from a list using only their email address. [More information](../../Help/Connectors/SendinBlue.md)
- **AI assistants:** they can query parameterized views and validate values against their declared type. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP and screens:** assistants connected through MCP can work with Flexygo screens, subject to user approval. [More information](../../Help/AIAssistants/3Decisions.md)

### Interface and navigation

- **Skin 2026:** adds shortcuts for searching, navigating, working with records and accessing design options; search also works in Users, Roles, Faculties and Profiles. [More information](../../Help/Administration/Skin2026.md)
- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Skin 2026 menu:** you can edit and manage it by right-clicking. [More information](../../Help/Administration/Skin2026.md)
- **List search:** distinguishes between filtering the current page and searching all results.
- **Navigation and dark mode:** skin 2026 makes it easier to keep your place when refreshing or returning to a page, and adapts the image cropper and skeleton views to dark mode. [More information](../../Help/Administration/Skin2026.md)

### Data, processes and reports

- **Process parameters:** hidden or locked parameters keep their values and warn you if they need a record that is unavailable.
- **Form validation:** errors show their translations instead of displaying only the required-field message. [More information](../../Help/Programming/FormValidators.md)
- **Reports:** export reports and lists to Excel at the same time without the files getting mixed up; the designer includes more translated text.
- **Process buttons:** generic buttons can be displayed without an icon.

### Performance and security

- **Faster loading:** pages, modules, processes, settings and several screens reuse definitions and load more quickly.
- **Database update:** shows progress through its stages and tables.
- **Content protection:** forms, records, lists and popovers protect content to prevent unwanted code from running.
- **Security and roles:** installers no longer include local test credentials; visibility and editing restrictions also apply when viewing and saving records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)

## Fixes

??? note "See the fixes in this version"

    - **Settings and Updater:** permissions, immediate settings saves, telemetry and object descriptions work correctly again.
    - **Installation and deployment:** database detection and reuse, package source selection, and startup in IIS and after updates are fixed.
    - **Sign-in:** Microsoft sign-in in the offline app, SMS verification and LDAP password validation work again.
    - **Integrations and WebAPI:** default values on new records, MySQL connections, webhooks, and enforcement of permissions, allowed origins and processes are fixed. [More information](../../Help/Programming/WebAPISecurity.md)
    - **Artificial intelligence:** assistants respect filters, permissions and language when querying data, and show warnings when the application is unavailable. [More information](../../Help/AIAssistants/2Reference.md)
    - **Interface:** reconnection behind an HTTPS proxy, navigation, notifications, menus and page loading are fixed, including on Linux and Docker installations.
    - **Forms, filters and lists:** field resizing, values with quotes or accents, date filters, and the application of conditions and permissions work correctly again.
    - **Reports, views and processes:** related reports, Crystal Reports with Windows authentication, empty parameters and schedules are fixed.
    - **Security:** vulnerabilities in dependencies, protection of sensitive data, access to Swagger without signing in, and MCP session renewal by locked accounts are addressed. [More information](../../MoreInformation/4Security/VulnerabilityManagement.md)

## Deprecated

- **Runtime:** install ASP.NET Core 10 before upgrading to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery 2.2.4:** adapt your projects to jQuery 3 before Flexygo removes jQuery 2.2.4 in version 10.2. [More information](../../1Deployment/3Updater/JQuery3.md)
- **GIPE designer:** is no longer available; manage workflows from the generic editing page.
