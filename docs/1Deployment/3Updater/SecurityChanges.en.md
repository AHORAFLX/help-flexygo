# Security improvements: what to adapt when moving to 10.1 <span class="fh-version-tag" title="Available from version 10.1">10.1+</span>

!!! warning "You must check it"
    These changes may require you to adapt your product or project. Only what you use affects you.

Look in each table for what you will notice and what to do.

The **Since** column says which version each change arrived in. If your application is already on that version or a later one, you already have it. If you come from a version earlier than 10.0, see also [what to keep in mind when updating](UpgradeNotes.md).

Try it first in a test environment and **with a regular user**: permissions rarely apply to an administrator, who also sees more detail in errors.

## Processes

| What you will notice | What you have to do | Since |
|---|---|---|
| A **hidden or locked** parameter takes the value of the record, the signed-in user or its own configuration, even if a button or your code sends another one | Review the buttons and JavaScript that send values to those parameters. [Cases and how to adapt them](../../MoreInformation/1FAQ/ProcessParamFromRecord.md) | 10.0.0.38 |
| A process run without a record stops and says which parameter needs one | Pass it the record, or do not pass the object if it does not work on one. [How to do it](../../MoreInformation/1FAQ/ProcessParamFromRecord.md#1-it-runs-with-an-object-but-no-record) | 10.0.0.42 |
| In the `SQLEnabled` of a process, what comes from the page counts as **a single value**, even a list such as `1,2,3` | Split the list in the query: `IN (SELECT value FROM STRING_SPLIT({{ids}}, ','))` | 10.0.0.38 |

## WebAPI and integrations

| What you will notice | What you have to do | Since |
|---|---|---|
| A process requested on an object it is not defined on answers `400`. The server sets the user and role that run it | Call each process with its object, or without one if it has none. [Processes in the WebAPI](../../Help/Programming/WebAPISecurity.md#3-processes-always-through-their-object) | 10.0.0.40 |
| If **Allowed Origins** is not `*`, anything missing from the list gets a `403`, the offline app included | Add the address or origin of each integration. For the offline app, `http://localhost` (Android) and `capacitor://localhost` (iOS). [Allowed origins](../../Help/Programming/WebAPISecurity.md#origins-101) | 10.0.0.60 |
| An insert or an edit through the WebAPI that writes a field hidden or read-only for the role answers `403` and saves nothing | Remove the field from the call or give the role permission. [Fields the role cannot write](../../Help/Programming/WebAPISecurity.md#fields-not-allowed) | 10.1 |
| The callback of a decision (`CallbackUrl`) is not sent to a server on the internal network | Add its host to `DecisionCallbackAllowedHosts`. [Public and internal addresses](../../Help/Programming/ApprovalsAndWebhooks.md#public-addresses-only) | 10.0.0.7 |
| The WebAPI log does not keep the data sent in successful calls | If you read or reprocess it from there, store it in your product. [Call log](../../Help/Programming/WebAPISecurity.md#origins-101) | 10.1 |

## Permissions

| What you will notice | What you have to do | Since |
|---|---|---|
| `getView`, `getViewCount` and templates that read a view of an object return only the records the role can list. Without that permission, they come back empty | Give the role **View collection** on that object if it has to see the data. [Object permissions](../../Help/Administration/RolesAndPermissions/3Rules.md#objects-view-list-create-edit-delete-print) | 10.0.0.7 |
| The edit form does not open if the role cannot view the record | Review the **View** condition of the roles that edit. [Conditions](../../Help/Administration/RolesAndPermissions/3Rules.md#conditions-a-permission-only-for-some-records) | 10.1 |
| An object with **Can Print** cleared in its definition offers no printing or reports to anyone, administrators included. Exporting stays the same | Select it on the objects that are printed. For a list, the setting of its records' object counts too | 10.1 |

## Screens, templates and HTML

| What you will notice | What you have to do | Since |
|---|---|---|
| A function in braces, such as `{{myFunction()}}`, stored **inside a data value** is shown as text | Write it in the template, not in the data | 10.0.0.35 |
| The conditions your code sends to lists, charts, kanbans or planners must be a single condition. With `;`, `--` or unclosed parentheses or quotes, a message appears | Send only the condition, with no leading `AND` and no trailing `ORDER BY` | 10.0.0.38 |
| A view parameter with a value of another type gives an error that names it and the type it expects | Send a number, a date or a text according to the parameter's type. [View parameters](../../Help/Programming/WebAPI.md#values-101) | 10.0.0.37 |
| Anyone who is not an administrator or designer sees a short message when the database fails | If they need to read a reason, write it yourself in the procedure with `RAISERROR` or `THROW`. [Example](../../Help/Programming/CustomStored.md) | 10.0.0.38 |
| HTML editor fields do not keep scripts, events such as `onclick`, forms, `svg` or frames other than video, such as a map or a dashboard | Move that content to a module on the page. [HTML cleaning](../../Help/Programming/Controls.md#html-101) | 10.1 |
| In validation messages, `<b>` or `<br>` are shown as typed. Your own popovers lose their buttons and events | Remove the tags from the messages and check your popovers. [What changes](JQuery3.md#2-what-changes-and-how-to-fix-it) | 10.1 |

## Access and configuration

| What you will notice | What you have to do | Since |
|---|---|---|
| The passwords and keys in `appsettings` are stored encrypted with each server's key. Copied as they are to another server, the application stops on startup and says which value it cannot read | Take the key too, or decrypt before copying. [Moving the application to another server](../2ConfigWizard/EncryptedSettings.md#6-moving-the-application-to-another-server) | 10.0.0.7; the stop on startup, 10.0.0.78 |
| Creating an account from your own sign-up form answers `403` if registration is off | Turn on `UserRegistrationEnabled` if your product accepts sign-ups | 10.0.0.35 |
| The database connections do not appear in **Application configuration** | Change them in the Backend `appsettings`. [Changing an encrypted value](../2ConfigWizard/EncryptedSettings.md#changing-an-encrypted-value-by-hand) | 10.1 |

After updating, [clear the old records in the Event Viewer](../../MoreInformation/1FAQ/SecurityRecommendations.md#clear-event-viewer): they may contain passwords.

If your product has its own screen for setting a user's first password, also send the key (token) from the link in the email.
