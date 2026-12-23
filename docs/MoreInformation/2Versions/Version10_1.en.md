# Version 10.1

Flexygo 10.1 adds scheduled updates and a panel for checking your application’s health and resources. It also updates the platform to .NET 10 and brings improvements to deployment, development and everyday use.

## Highlights

### Schedule updates

Schedule an update to run in the background at a time you choose, or change or cancel one that is already scheduled. The version is prepared in advance; maintenance mode notifies users during installation, and the application becomes available again when it finishes.

[More information: version management](../../1Deployment/3Updater/VersionManagement.md)

### Health and resources

Check alerts, recommendations, connected users and metrics in one panel, alongside settings and suggestions for optimising the application. Changes are recorded, and you can undo suggested indexes. The panel is available to administrators and from the skin 2026 dashboard.

[More information: application health](../../Help/Administration/HealthPanel.md)

### Upgrade to .NET 10

Flexygo moves to .NET 10 and updates its server packages and browser plugins to reduce vulnerabilities. Install the .NET 10 Hosting Bundle on the server before updating. Products built with Flexygo must also be updated, and builds will stop if they detect packages with critical or high-severity vulnerabilities.

[More information: .NET 10 requirements](../../1Deployment/3Updater/Net10Runtime.md)

## Other new features

### Updates

- **Pre-update checks:** review database issues, required permissions and features that may be removed before confirming an update. [More information](../../1Deployment/3Updater/UpgradeNotes.md)
- **Updater:** it can update itself and complete long preparations; it also speeds up some checks and adds more languages for the preloading description. [More information](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** updates use a guided process with a final summary; the guide explains image-based updates and preserves maintenance-page customisations. [More information](../../1Deployment/3Updater/DockerUpdate.md)
- **Nightly preparation:** prepares the next version in the background and records the task result.

### Configuration and administration

- **Configuration values:** supports dynamic values, formats and expressions when filling in page data. [More information](../../1Deployment/2ConfigWizard/Configuration.md)
- **Control panel:** filter items by source and objects and collections by project; configuration changes in development apply on the next request. [More information](../../Help/Administration/ControlPanel.md)
- **Application settings:** administrators can view and change settings on their settings screen; you can also configure how long calls to the backend can take. [More information](../../Help/Administration/AppSettings.md)
- **Email with Microsoft 365:** send application emails without using a user’s password. [More information](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Installation and deployment

- **Application status:** the `/health` endpoint lets you check whether the application and its databases are available.
- **Deployment resources:** the installation adviser compares your configuration and available space with the resource calculator’s recommendations. [More information](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Deployment sizing:** calculate the recommended servers based on usage characteristics. [More information](../../1Deployment/SystemRequirements.md)
- **Product export:** when exporting a project, choose whether to include the data model from its connection. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Development tools

- **Filters:** create and configure filters in the object wizard, with the required properties and buttons. [More information](../../Help/Modules/ObjectFilters.md)
- **Page layout:** place modules with the right mouse button or by dragging, and change the layout; the Ctrl+Shift+M shortcut requires design permission. [More information](../../Help/Modules/ModuleManagement.md)
- **Development shortcuts:** generate scripts from the quick access menu and configure collection settings from the object workbench.
- **C# 14:** built-in processes and views recompiled at runtime can use this version.
- **Project export:** check which .NET SDK will be used and get a warning if it is too old. [More information](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Integrations and artificial intelligence

- **Stored procedures:** support empty parameters as NULL and avoid errors when updating parameters or displaying sensitive connection data. [More information](../../Help/Programming/CustomStored.md)
- **JSON procedures:** objects support numeric keys and GUIDs when inserting or updating records. [More information](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** add or remove contacts from a list using only their email address.
- **AI assistants:** query parameterised data views and validate values against their declared type. [More information](../../Help/AIAssistants/2Reference.md)
- **MCP:** connected assistants can work with Flexygo screens with user approval; approvals and progress tracking for long-running processes are also improved. [More information](../../Help/AIAssistants/3Decisions.md)

### Interface and skins

- **Skin 2026:** adds shortcuts for searching, navigating, working with records and accessing design options. [More information](../../Help/Information/KeyboardShortcuts.md)
- **Administration search:** in skin 2026, the search box works in Users, Roles, Faculties and Profiles. [More information](../../Help/Administration/Skin2026.md)
- **Menus:** in skin 2026, edit and manage the menu with the right mouse button; the sidebar only shows Import when an import setting is active. [More information](../../Help/Administration/Skin2026.md)
- **jQuery 3:** Flexygo moves to this version and provides help to find older code before adapting your projects. [More information](../../1Deployment/3Updater/JQuery3.md)
- **Navigation:** skin 2026 provides smoother navigation and better preserves context when refreshing or returning to a page. [More information](../../Help/Administration/Skin2026.md)
- **Dark mode:** skin 2026 adapts the image cropper and skeleton views. [More information](../../Help/Administration/Skin2026.md)

### Maps, processes and reports

- **Maps:** choose Google, open maps or automatic selection to display maps without relying on a Google key. [More information](../../Help/Modules/Maps.md)
- **Processes:** hidden or locked parameters keep their values and warn you if they need a record that is not available.
- **Form validation:** errors show their translations, not just the required-field message. [More information](../../Help/Programming/FormValidators.md)
- **Reports and Excel:** the report designer offers more translated text, and you can export reports and lists to Excel at the same time without mixing files.
- **List search:** distinguish between filtering the current page and searching all results.
- **Kanban:** displays “No results” if the board record does not exist, instead of remaining in a loading state. [More information](../../Help/Modules/Kanban.md)

### Performance and security

- **Page loading:** pages, modules and processes open faster by reusing their definitions in memory.
- **Database updates:** settings and several screens load faster, and you can track progress by phase and table.
- **Data security:** content in forms, lists and editing fields is cleaned to remove dangerous code. [More information](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Role-based security:** visibility and editing restrictions apply when viewing and saving records. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Installers:** no longer include test settings with local credentials; PDF document signing is also protected against a security vulnerability. [More information](../../MoreInformation/4Security/SecureConfigurationGuide.md)

### Changes to prepare for

- **jQuery 2.2.4:** will be removed in version 10.2; adapt your projects to jQuery 3 before updating. [More information](../../1Deployment/3Updater/JQuery3.md)
- **GIPE designer:** is no longer available; manage workflows from the generic edit page.

## Fixes

??? note "See the fixes in this version"

    - **Security and access:** fixes address sign-in, permissions, sensitive data, MCP sessions and access to pages and services. [More information](../../Help/Administration/RolesAndPermissions/1Overview.md)
    - **Installation and deployment:** database detection and reuse, installation with an alternative package source and startup on IIS work again. [More information](../../1Deployment/1Installer/Introduction.md)
    - **Configuration:** fixes address saving settings, startup with read-only settings, connection protection and telemetry delivery. [More information](../../Help/Administration/AppSettings.md)
    - **Filters and views:** values with quotes, accents or braces, dates across time zones and views with empty parameters work correctly again. [More information](../../Help/Modules/ObjectFilters.md)
    - **Forms, lists and records:** fixes address field resizing, print filters and permissions, exports and value display.
    - **Development and processes:** projects from the 10.1 template, page scripts and processes with composite keys work again; MCP confirmations are also fixed. [More information](../../2ProductDevelopment/MCP/4Tools.md)
    - **Reports and interface:** fixes address related reports, Crystal Reports generation, home cards, reconnection and several interface elements.
    - **Sign-in:** Microsoft sign-in in the offline app, SMS verification codes and LDAP password validation work correctly again. [More information](../../Help/OfflineApp/AccessandDescription.md)
    - **Integrations and AI assistants:** fixes address default values, webhooks, MySQL connections and MCP queries, which once again respect filters and permissions. [More information](../../Help/AIAssistants/2Reference.md)
    - **Calendars and tasks:** fixes address date and end-time calculations, and scheduled tasks stopping when restarting or updating on IIS. [More information](../../Help/Modules/SchedulerCalendar.md)

## Deprecated

- **GIPE designer:** is no longer available; manage workflows from the generic edit page.
- **jQuery 2.2.4:** will be removed in version 10.2; adapt your projects to jQuery 3 before updating. [More information](../../1Deployment/3Updater/JQuery3.md)
