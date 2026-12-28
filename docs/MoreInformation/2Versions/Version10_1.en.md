# Version 10.1

Flexygo 10.1 improves update management and adds a panel for checking application health and resources. It also updates the platform and expands configuration, development and integration options.

## Highlights

### Scheduled updates

Schedule, change or cancel an update from the version information, and review the action before confirming it. Installation runs at the planned time without keeping the screen open; during the process, maintenance mode displays a single notice and turns off when the update is complete.

![Scheduled updates](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources

Check application alerts, recommendations, connected users, metrics and settings in one panel. You can review suggestions for improving the application, undo suggested indexes and check recorded changes. The panel is available to administrators and from the skin 2026 dashboard.

![Health and resources](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[More information: application panel](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Before upgrading, install the .NET 10 Hosting Bundle on the server. Products built with Flexygo must also be updated.

![Upgrade to .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[More information: install .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates and deployment

- **Pre-update checks:** review database issues, required permissions and features being removed before upgrading. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** it can update itself, and preparation tasks can finish even if they exceed the usual timeout. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** updates follow a guided process and end with a summary; nightly preparation gets the next version ready. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Availability check:** the `/health` endpoint lets you check whether the application and its databases are responding.
- **Deployment resources:** the advisor compares available configuration and space with the resource calculator's recommendations.
- **Project export:** when exporting as a product, you can choose whether to include the connection's data model. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Configuration and administration

- **Dynamic settings:** fill in values, formats, icons and alternatives with data from the page.
- **Application settings:** administrators can view and change them from the application settings screen. [More information](../../Help/Administration/AppSettings.md)
- **Control panel:** filter items by source, and objects and collections by project. [More information](../../Help/Administration/ControlPanel.md)
- **Development changes:** configuration changes take effect on the next request without reloading the cache.
- **Connection settings:** connection strings remain encrypted during IIS preloading, and the settings explain the `encrypt` attribute. [More information](../../1Deployment/2ConfigWizard/EncryptedSettings.md)

### Development tools

- **Object filters:** create and configure them from the object wizard, including their properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Table creation:** the wizard lets you choose the schema when creating a table in a new database.
- **Skin 2026 menus:** manage nodes with a right-click and generate scripts from quick access. [More information](../../Help/Administration/Skin2026.md)
- **Processes and views:** built-in processes and views recompiled at runtime can use C# 14.
- **Collections:** configure them from the object workbench.
- **Module placement:** use right-click or drag modules, and change their layout from a clearer toolbar. [More information](../../Help/Modules/ModuleManagement.md)

### Security and access

- **Two-step verification:** protect sign-in with an authenticator app. [More information](../../Help/Information/MFA.md)
- **Content protection:** forms, tooltips, popovers, records and editing fields prevent code in content from running.
- **Visibility permissions:** they are enforced when viewing and saving records, including through forms and calls. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Installers:** no longer include test settings with local credentials; PDF document signing is also protected.

### Integrations and artificial intelligence

- **Email with Microsoft 365:** send application emails without using a user's password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **AI assistants:** they can work with Flexygo screens through MCP, with user approval, and query parameterised views. [More information](../../Help/AIAssistants/2Reference.md)
- **JSON procedures:** they support numeric keys and GUIDs when inserting or updating objects; empty parameters can be received as NULL. [More information](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** add or remove contacts from a list by providing only their email address.
- **MCP:** tool approvals improve, and you can track the progress of long-running processes. [More information](../../Help/AIAssistants/3Decisions.md)

### Interface and offline applications

- **Skin 2026 shortcuts:** new shortcuts for searching, viewing favourites and recent pages, navigating and working with records. [More information](../../Help/Information/KeyboardShortcuts.md)
- **User and permission search:** the skin 2026 search box also works in Users, Roles, Faculties and Profiles. [More information](../../Help/Administration/Skin2026.md)
- **Maps:** choose Google, open maps or automatic selection to show maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Offline sync:** download documents and images, preserve each application's own resources and keep fields that were not received. [More information](../../Help/OfflineApp/ReturnDataProcess.md)
- **Sign-in:** configuration changes apply their values to hidden or locked process parameters.

### Performance and reports

- **Application loading:** pages, modules and processes open faster by reusing their definitions in memory.
- **Installation and updates:** translations, static data and other content load faster; database updates show progress by phase and table.
- **Report exports:** export reports and lists to Excel at the same time without mixing up the files.
- **Report designer:** offers more translated text in Spanish, Catalan, French, Italian, Portuguese and German.

## Fixes

??? note "See the fixes in this version"

    - **Updates:** the page offers versions later than the installed one, and the process waits for both the web and server parts to finish. [More information](../../1Deployment/3Updater/VersionManagement.md)
    - **Configuration:** immediate saving, startup with read-only settings and diagnostic data reporting work again. [More information](../../Help/Administration/AppSettings.md)
    - **Installation and deployment:** the wizards recognise existing and missing databases; Flexygo starts correctly in IIS and Docker. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Filters and views:** empty values, dates across different time zones and text with quotes, accents or braces are handled correctly again. [More information](../../Help/Modules/ObjectFilters.md)
    - **Forms and lists:** field resizing, print filters and permissions, dependent values and the display of some content are corrected.
    - **Development and processes:** async and generator scripts run again, and projects made with the 10.1 template start correctly.
    - **Reports and scheduled tasks:** related reports and Crystal Reports with Windows authentication are fixed; schedules and scheduled tasks work correctly.
    - **Sign-in:** offline sign-in with Microsoft, SMS verification and LDAP password checks are fixed.
    - **Integrations and AI assistants:** permissions, filters and default values in MCP, WebAPI and webhooks are fixed, along with external connections. [More information](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Security and navigation:** issues with permissions, sessions, allowed origins, sensitive content and reconnection through an HTTPS proxy are fixed. [More information](../../Help/Programming/WebAPISecurity.md)

## Deprecated

- **IIS:** install the .NET 10 Hosting Bundle on the server before upgrading to Flexygo 10.1. [More information](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** Flexygo 10.1 uses jQuery 3 instead of jQuery 2.2.4; adapt your project's JavaScript and templates to jQuery 3 before upgrading. [More information](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** the configuration database requires SQL Server 2017 or later; upgrade the server if you use an earlier version. [More information](../../1Deployment/SystemRequirements.md)
