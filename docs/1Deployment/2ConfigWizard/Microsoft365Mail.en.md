# OAuth with Microsoft for system mail <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

!!! info "New in version 10.1"

    You can restrict sending to a single mailbox. Administrators are also notified when the application secret is about to expire or when Microsoft rejects it.

    ![New in version 10.1](../../docs_assets/images/Microsoft365Mail/microsoft365-mail.png)

**System mail** is the mail the application itself sends: password recovery, administrator notices, the mail queue and the templates that do not use a user's account. You set it up once, in the `MailSettings` section of the Backend `appsettings`.

Up to 10.0 it only supported an SMTP server with a user and password. From 10.1 it also supports **OAuth**, for now **only with Microsoft**: you register an application in Microsoft Entra and Flexygo sends from a single Microsoft 365 mailbox through **Microsoft Graph**. If you do not turn it on, mail keeps going out through SMTP as before.

!!! info "These are not the users' mail accounts"
    Accounts that belong to a user or a profile are set up separately: see [Mail Accounts Settings](../../Help/Information/MailAccountsSettings.md) and, for web mail accounts, [Mail accounts with OAuth](../../MoreInformation/3DidYouKnow/OAuthMailAccounts.md).

On the Flexygo screens this option is called **Microsoft 365 (OAuth2)**. Choose it in the [configuration wizard](#wizard-oauth) when installing or, if the application is already installed, in [Environment > Application configuration](#settings-oauth).

This page goes from start to finish. Someone who has never opened the Microsoft portal can follow it: each step says where to click and what to copy, and each decision links to the official Microsoft page that backs it.

!!! note "Menu names"
    Microsoft menu names are given as they appear in the official documentation, checked on **16 Dec 2026** (sources and their dates are at the end).

---

## 1. Choose how to grant the send permission

There are two ways to give the application permission to send. Everything else is the same for both.

!!! danger "Before you choose: option 1 gives access to every mailbox in the organization"
    With option 1, whoever has the application ID and the secret can **send on behalf of anyone in the company**. If you also grant the permission for large attachments, they can **read, change and delete everyone's mail** too. Option 2 limits it to **one mailbox**, in return for a few PowerShell commands that you run once.

| | [**Option 1: all through screens**](#option-1) | [**Option 2: one mailbox only**](#option-2) |
|---|---|---|
| Where the permission is granted | In Entra: Microsoft Graph permissions (section 6) | In Exchange Online: RBAC for Applications (section 7) |
| Which mailboxes the application can use | **Every mailbox in the organization** | **Only the Flexygo mailbox** |
| Who does it and how | A **Privileged Role Administrator**, through screens | An **Exchange administrator**, with PowerShell, once |
| Tested with Flexygo | Yes | Yes |

**The drawback of option 1.** Microsoft Graph permissions granted in Entra apply to the whole organization:

- **`Mail.Send`** lets the application **send as any mailbox in the organization**, not only as the Flexygo one. Flexygo only uses the mailbox you enter, but whoever has the application ID and the secret can send on behalf of anyone, also outside Flexygo. Microsoft describes it like this: *Allows the app to send mail as any user without a signed-in user* ([Mail.Send](https://learn.microsoft.com/en-us/graph/permissions-reference#mailsend)).
- **`Mail.ReadWrite`**, which is only needed for large attachments, also lets it **read, change and delete the mail in every mailbox**: *Allows the app to create, read, update, and delete mail in all mailboxes without a signed-in user* ([Mail.ReadWrite](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite)).

**The drawback of option 2.** It needs an Exchange administrator who runs a few PowerShell commands once. Microsoft has no screens for this. In return, Microsoft says that with RBAC for Applications the permission is limited to the mailboxes you choose, and that it replaces the old Application Access Policies ([RBAC for Applications in Exchange Online](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#overview)).

!!! warning "Do not mix the two"
    Entra permissions and Exchange permissions **add up**. If you grant `Mail.Send` in Entra and also limit it in Exchange, the application can still use every mailbox: the limit is useless. Microsoft explains it in its [FAQ](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#why-does-my-application-still-have-access-to-mailboxes-that-arent-granted-by-the-scope-i-used-in-exchange-online-application-rbac): *the assigned permissions are a union operation on the permissions from Microsoft Entra ID and the permissions assigned in Exchange Online RBAC*.

Sections 2 to 5 are the same for both options. Then do **only** section 6 or **only** section 7.

---

## 2. What you need and who does it

| What | Who does it (least role Microsoft asks for) | Where |
|---|---|---|
| An **Exchange Online mailbox** that will be the sender, and its sign-in name (UPN) | Microsoft 365 administrator | **Entra ID** > **Users** |
| Register the application and create the secret (sections 3 and 4) | **Application Developer** ([Register an app](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app)) | [Microsoft Entra admin center](https://entra.microsoft.com) |
| Option 1: grant the Microsoft Graph permissions (section 6) | **Privileged Role Administrator**. *Cloud Application Administrator* and *Application Administrator* **cannot** grant Microsoft Graph application permissions ([Grant tenant-wide admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent#prerequisites)) | Microsoft Entra admin center |
| Option 2: limit the application to one mailbox (section 7) | Member of the Exchange **Organization Management** role group, or **Exchange Administrator** in Entra ([Requirements](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#requirements)) | Exchange Online PowerShell |
| Raise the mailbox maximum size, if there are large attachments (section 8) | An Exchange administrator | Exchange admin center or PowerShell |
| Enter the values in Flexygo and test (section 5) | A Flexygo administrator | **Application configuration** or the configuration wizard |

Also:

- The Flexygo **Backend** needs outbound HTTPS to `login.microsoftonline.com` and `graph.microsoft.com`. For large attachments, also to `outlook.office.com`, where Microsoft uploads files in parts ([Attach large files](https://learn.microsoft.com/en-us/graph/outlook-large-attachments#step-1-create-an-upload-session)).
- The permissions Flexygo uses, both **application** permissions (no signed-in user):

| Permission | Needed? | What for |
|---|---|---|
| `Mail.Send` | **Always** | Send any mail |
| `Mail.ReadWrite` | **Only for large attachments** (more than about 2.2 MB in total; see section 8) | Create a draft in the mailbox, upload the attachments in parts and send it. Microsoft requires this permission to upload attachments in parts ([Attach large files · Permissions](https://learn.microsoft.com/en-us/graph/outlook-large-attachments#permissions)) |
| `Application.Read.All` | No. Optional, in both options | Let Flexygo read the secret's expiry date by itself (section 4). It can read **all** applications registered in the organization. It is granted in Entra, by a **Privileged Role Administrator** |

**Without `Mail.ReadWrite`**, normal mail still goes out. A message with large attachments fails at the first step, without creating anything in the mailbox, and Flexygo asks for that permission in the error message. Health does not treat it as a broken account.

Note the values down as you get them. You need them in section 5:

| Value | You get it in | Flexygo field |
|---|---|---|
| Tenant ID | Step 3.9 | **Tenant ID** |
| Application (client) ID | Step 3.8 | **Application ID** |
| Secret value | Step 4.6 | **Client secret** |
| Secret expiry date | Step 4.7 | **Secret expiry (optional)** |
| Mailbox UPN | Step 3.10 | **Mailbox (UPN)** |

---

## 3. Registering the application in Microsoft Entra

1. Open the [Microsoft Entra admin center](https://entra.microsoft.com) and sign in as **Application Developer** or higher.
2. If you can reach more than one tenant (a Microsoft 365 organization), use the **Settings** icon in the top menu to switch to the tenant that holds the mailbox.
3. Browse to **Entra ID** > **App registrations** and select **New registration**.
4. In **Name**, type a meaningful name, for example `Flexygo Mail - <installation name>`. You can change it later.
5. Under **Supported account types**, choose **Single tenant only - <your tenant>**.
6. If **Redirect URI (optional)** is shown, leave it empty: Flexygo does not use it.
7. Select **Register**.

8. The application **Overview** page opens. Copy **Application (client) ID**: it is the **Application ID**.

9. Browse to **Entra ID** > **Overview** > **Properties**. Scroll down to **Tenant ID** and copy it: it is the **Tenant ID** ([How to find your tenant ID](https://learn.microsoft.com/en-us/entra/fundamentals/how-to-find-tenant)). Flexygo also accepts a verified domain of the tenant (for example `company.com`) instead of the identifier.
10. Find the mailbox that will send: **Entra ID** > **Users**, and open that user. Copy its **User principal name** (UPN): it is the **Mailbox (UPN)**. Use the UPN and not an alias, because Microsoft Graph finds the mailbox by its identifier or by its UPN ([user: sendMail](https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0)).

---

## 4. The secret and its expiry

1. In **Entra ID** > **App registrations**, open your application.
2. Select **Certificates & secrets** > **Client secrets** > **New client secret**.
3. In the description, say what it is for, for example `Flexygo <installation> 2026-12`.
4. Choose the expiry. The maximum is **24 months** and Microsoft recommends **less than 12** ([Add and manage app credentials](https://learn.microsoft.com/en-us/entra/identity-platform/how-to-add-credentials)).
5. Select **Add**.
6. Copy the **Value** column right away: it is the **Client secret**. **It is never shown again** once you leave the page. Do not copy **Secret ID**, which cannot be used to sign in.
7. Note the date in the **Expires** column: it is the **Secret expiry**.

!!! note "Secret or certificate"
    Microsoft recommends a certificate instead of a secret for production. Flexygo 10.1 only supports the client secret.

**How Flexygo warns about the expiry.** **Health** warns administrators, in the bell and by email, when **30, 7 and 1 days** are left. The date comes from one of these places:

1. If the application has **Application.Read.All** (section 6, step 7, in both options), Flexygo reads it from Microsoft once a day. This date wins.
2. Otherwise, the date you enter in **Secret expiry (optional)**.
3. If there is neither, it only warns when Microsoft rejects the secret or the permission. By then mail no longer goes out, and the warning only arrives through the bell.

**How to renew it without stopping mail:**

1. Create a new secret before the current one expires (steps 1 to 7).
2. In Flexygo, change **Client secret** and **Secret expiry** (section 5, route B) and select **Check** and **Save**.
3. Send a test.
4. When everything works with the new one, delete the old secret in **Certificates & secrets**.

**Where it is stored.** In the `MailSettings:ClientSecret` key of the Backend `appsettings`. In IIS and in a production container it is stored encrypted, like `MailSettings:Password` (see [Encrypted appsettings](EncryptedSettings.md)). The Flexygo screen never shows it: it only says whether it is **Configured**.

---

## 5. What goes in each Flexygo field and how to test

You can fill in the fields and select **Check** now: it checks the tenant, the application and the secret. **Send test email** only works after you grant the permission with the option you chose (section 6 or 7).

| Field | What to enter | Backend `appsettings` key |
|---|---|---|
| **Authentication** | **Microsoft 365 (OAuth2)** | `MailSettings:AuthMode` = `Microsoft365` |
| **Tenant ID** | Tenant ID (step 3.9) or a verified domain | `MailSettings:TenantId` |
| **Application ID** | Application (client) ID (step 3.8) | `MailSettings:ClientId` |
| **Client secret** | The secret's **Value** (step 4.6) | `MailSettings:ClientSecret` |
| **Secret expiry (optional)** | The **Expires** date (step 4.7) | `MailSettings:ClientSecretExpiry` |
| **Mailbox (UPN)** | The mailbox UPN (step 3.10) | `MailSettings:UserName` |

**Sender**, **Server**, **Port**, **SSL** and **Password** are not used in this mode, and the screen hides them. Everything leaves from the mailbox: if a template names another sender, its display name is kept, but the address is the mailbox's. Exchange keeps a copy in the mailbox **Sent Items** folder.

### Route A: when installing, in the configuration wizard { #wizard-oauth }

1. In the **Outgoing mail** step, choose the **Microsoft 365 (OAuth2)** tab.
2. Fill in **Tenant ID**, **Application ID**, **Client secret**, **Secret expiry (optional)** and **Mailbox (UPN)**. The mailbox is also set as the email of the admin and guest users.
3. In **Test recipient**, enter your address and select **Send test email**. It tests the values you typed, before saving them.
4. If the test works, select **Save and finish**.

    ![The Outgoing mail step of the wizard, with the Microsoft 365 (OAuth2) tab](../../docs_assets/images/Microsoft365Mail/wizard-oauth-en.png)

### Route B: in an application already installed { #settings-oauth }

1. Sign in to Flexygo as an administrator and open **Application configuration**: in the **control panel**, area **Environment**. In the flexy2022 skin: *Admin Work Area > Environment > Application configuration*. It is also in **Health and resources**, tab **Configuration**. More in [Application configuration](../../Help/Administration/AppSettings.md).

    ![Control panel, Environment area, with Application configuration highlighted](../../docs_assets/images/AppSettings/environment-en.png)

2. In the **Backend** tab, find the **Mail** card and select **Edit**.
3. In **Authentication**, choose **Microsoft 365 (OAuth2)**. The Microsoft 365 fields appear, with the collapsible help **Microsoft 365 setup and expiry alerts**.

    ![Application configuration, Backend tab: the Mail card being edited, with Microsoft 365 (OAuth2) chosen and its fields](../../docs_assets/images/Microsoft365Mail/settings-card-en.png)

4. Fill in the fields from the table above.
5. Select **Check**. Flexygo asks Entra for a token **without sending anything**. This checks the tenant, the application and the secret, but **not** the send permission or the mailbox. If everything is right, it says **The values work. You can save them now.** and the button changes to **Save**.
6. Select **Save**. Mail is marked as configured.
7. With the card saved, **Test recipient** shows your email. Change it if you like and select **Send test email**. This test uses the saved values and really sends through Microsoft Graph, so it does check the permission and the mailbox.

### What must happen

- Below the button: **The server accepted the test email. Delivery is still pending.** It is followed by one of these:
    - **The account can also send large attachments (Mail.ReadWrite).**
    - **Messages up to 4 MB leave with Mail.Send. For larger attachments, also grant the Microsoft Graph Mail.ReadWrite application permission.**
- **Flexygo mail test** arrives in your inbox, with the text *This message tests outgoing mail from Flexygo.*
- The copy stays in **Sent Items** of the Flexygo mailbox.

"Accepted" means that Microsoft has taken the message. Exchange then processes and delivers it, and it can still return a non-delivery report to the mailbox.

With option 2, the second sentence may say that `Mail.ReadWrite` is missing even if you granted it in Exchange. That text only looks at the permissions granted in Entra and is for information only: sending large attachments works anyway.

### By file (Docker or no screen)

The same keys, in the **Backend** `appsettings`:

```json
"MailSettings": {
  "Configured": true,
  "AuthMode": "Microsoft365",
  "TenantId": "<Tenant ID>",
  "ClientId": "<Application (client) ID>",
  "ClientSecret": "<secret Value>",
  "ClientSecretExpiry": "2027-06-30",
  "UserName": "<mailbox UPN>"
}
```

In a container, the secret can go in the `MailSettings__ClientSecret` environment variable. Without `AuthMode`, or with `Basic`, Flexygo keeps using SMTP with user and password, as before.

---

## 6. Option 1: Microsoft Graph permissions in Entra { #option-1 }

Everything is done in the Microsoft Entra admin center screens ([Configure app access to web APIs](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-configure-app-access-web-apis)). Step 6 must be done by a **Privileged Role Administrator**.

1. In the Microsoft Entra admin center, browse to **Entra ID** > **App registrations** and open your application.
2. Select **API permissions** > **Add a permission** > **Microsoft Graph** > **Application permissions**. Choose **Application permissions**, not *Delegated permissions*.
3. In **Select permissions**, expand **Mail** and tick **Mail.Send**.

    !!! danger "Mail.Send works for every mailbox"
        With this permission, the application can **send as any mailbox in the organization**, not only as the Flexygo one. Whoever has the application ID and the secret can send mail on behalf of anyone in the company. Microsoft: *Send mail as any user* ([Mail.Send](https://learn.microsoft.com/en-us/graph/permissions-reference#mailsend)). If you do not want this, use option 2.

4. Only if you will send large attachments (section 8), also tick **Mail.ReadWrite** in the same list.

    !!! danger "Mail.ReadWrite lets it read, change and delete the mail in every mailbox"
        With this permission, the application can **read, change and delete the mail in every mailbox in the organization**. Flexygo only uses it to upload large attachments to the Flexygo mailbox, but the permission covers all of them. Microsoft: *Read and write mail in all mailboxes* ([Mail.ReadWrite](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite)). If you do not send attachments larger than about 2 MB, do not tick it.

5. Select **Add permissions**.
6. Back in **API permissions**, select **Grant admin consent for <your tenant>** and confirm with **Yes**. It needs the **Privileged Role Administrator** role ([Grant tenant-wide admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent#prerequisites)). If the button is disabled, your account lacks that role or no permissions are configured.
7. Optional, in both options, so that Flexygo reads the secret's expiry by itself: select **Add a permission** > **Microsoft Graph** > **Application permissions** again, find **Application.Read.All**, tick it, select **Add permissions** and select **Grant admin consent** again. With option 2, do only step 1 and this one from this section.
8. Select **Refresh**. In the **Status** column, each permission must say **Granted for <your tenant>**.

`User.Read` (delegated) is added on its own when you register the application. Flexygo does not use it. You can leave it.

If you change the permissions later, you must select **Grant admin consent** again: without it, the change does not apply.

Now send the test from section 5.

---

## 7. Option 2: one mailbox only, with Exchange Online { #option-2 }

!!! success "Tested with Flexygo"
    Tested with real sends: with the authorized mailbox the mail goes out, attachments included; with another mailbox of the organization Microsoft answers **403** and nothing is sent.

With this option, **neither** `Mail.Send` **nor** `Mail.ReadWrite` is granted in Entra. The permission is granted in Exchange Online, limited to the Flexygo mailbox ([RBAC for Applications in Exchange Online](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac)).

`User.Read` (delegated), which Entra adds when you register the application, can stay: Flexygo does not use it.

### How the mailbox gets linked

There are three pieces, and each one is a PowerShell command:

1. **The application is registered in Exchange.** Exchange does not see Entra applications on its own. The `New-ServicePrincipal` command creates in Exchange a reference to your Entra application; it does not create another application ([Service Principals](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#service-principals)).
2. **A scope that contains only that mailbox is created.** A scope is a filter over mailboxes. Here the filter is "the mailbox whose sign-in name is this one", so only one gets in ([Management Scopes](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#management-scopes)).
3. **The application gets the permission inside that scope.** It is the `Application Mail.Send` role and, if there are large attachments, also `Application Mail.ReadWrite` ([Role Assignments](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#role-assignments)). Outside the scope, the application can do nothing.

With `Application Mail.ReadWrite`, the application can read, change and delete the mail **of that mailbox**, not of the others. So do not use a person's mailbox as the Flexygo mailbox: use one dedicated to sending.

### Who, and from where

- **Who:** a member of **Organization Management** in Exchange, or an Entra **Exchange Administrator** ([Requirements](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#requirements)).
- **From where:** from any computer with internet access, signed in with the account of the Exchange administrator. Windows PowerShell 5.1, which comes with Windows, works, and so does PowerShell 7 on Windows, macOS or Linux ([Supported operating systems](https://learn.microsoft.com/en-us/powershell/exchange/exchange-online-powershell-v2#supported-operating-systems-for-the-exchange-online-powershell-module)).
- It does **not** have to be done on the Flexygo server or in Azure: what you configure is stored in Exchange Online, not on the computer you run it from.

### Steps

1. **Only if you granted the permissions with option 1 before:** in **Entra ID** > **App registrations** > your application > **API permissions**, select the three dots next to **Mail.Send** > **Revoke admin consent** > **Yes, remove**. Do the same with **Mail.ReadWrite** if you granted it. Without this step, the application can still use every mailbox ([Grant tenant-wide admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent)).
2. Browse to **Entra ID** > **Enterprise apps** > **All applications**, find your application and open it. Copy **Application ID** and **Object ID** from that page. **Do not use the ones from App registrations**: the Object ID is different. Microsoft warns about it: *Don't use the IDs from the App Registrations page* ([New Service Principal](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#new-service-principal)).

3. Open PowerShell **without** "Run as administrator" and install the Exchange Online module for your user only. `-Scope CurrentUser` does not need administrator rights on the computer ([Install and update the module](https://learn.microsoft.com/en-us/powershell/exchange/exchange-online-powershell-v2#install-and-update-the-exchange-online-powershell-module)):

    ```powershell
    Install-Module -Name ExchangeOnlineManagement -Scope CurrentUser
    ```

    If it asks whether you trust the **PSGallery** repository, answer `Y`. If you already have it installed, skip this step.

    - If you get a **PowerShellGet** error, update it as Microsoft explains in [Installing PowerShellGet](https://learn.microsoft.com/en-us/powershell/gallery/powershellget/install-powershellget), close PowerShell, open it again and repeat.
    - If connecting says *running scripts is disabled on this system*, allow signed scripts for your user only and repeat ([Set the execution policy](https://learn.microsoft.com/en-us/powershell/exchange/exchange-online-powershell-v2#set-the-powershell-execution-policy-to-remotesigned) and [Set-ExecutionPolicy · CurrentUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy#example-4-set-the-scope-for-an-execution-policy)):

        ```powershell
        Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
        ```

4. Connect with your Exchange administrator account. A window or the browser opens to sign in ([Connect to Exchange Online PowerShell](https://learn.microsoft.com/en-us/powershell/exchange/connect-to-exchange-online-powershell)):

    ```powershell
    Import-Module ExchangeOnlineManagement
    Connect-ExchangeOnline -UserPrincipalName <your-admin-account>
    ```

5. Check whether your organization needs a one-time step that Microsoft asks for in some tenants:

    ```powershell
    (Get-OrganizationConfig).IsDehydrated
    ```

    - `False`: do nothing and carry on.
    - `True`: run `Enable-OrganizationCustomization` once. Microsoft says it may be needed before creating a role assignment (the `New-ManagementRoleAssignment` command in step 6), that once per organization is enough and that running it again gives an error ([Enable-OrganizationCustomization](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/enable-organizationcustomization)). For `New-ManagementScope`, the documentation does **not** mention it. If any command in step 6 asks you for `Enable-OrganizationCustomization`, run it and repeat that command.

6. Run the following, replacing the three values at the top with yours:

    ```powershell
    $appId    = '<Application ID from Enterprise apps>'
    $objectId = '<Object ID from Enterprise apps>'
    $mailbox  = '<Flexygo mailbox UPN>'

    New-ServicePrincipal -AppId $appId -ObjectId $objectId -DisplayName 'Flexygo Mail'
    New-ManagementScope -Name 'Flexygo Mailbox' -RecipientRestrictionFilter "UserPrincipalName -eq '$mailbox'"
    New-ManagementRoleAssignment -Name 'Flexygo Mail.Send' -App $objectId -Role 'Application Mail.Send' -CustomResourceScope 'Flexygo Mailbox'
    ```

    The commands and the `UserPrincipalName` filter are in [New-ServicePrincipal](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/new-serviceprincipal), [New-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/new-managementscope), [Filterable properties](https://learn.microsoft.com/en-us/powershell/exchange/recipientfilter-properties#userprincipalname) and [New-ManagementRoleAssignment](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/new-managementroleassignment). If your organization already has a scope or an assignment with that name, use another name in every command.

7. Only if you will send large attachments:

    ```powershell
    New-ManagementRoleAssignment -Name 'Flexygo Mail.ReadWrite' -App $objectId -Role 'Application Mail.ReadWrite' -CustomResourceScope 'Flexygo Mailbox'
    ```

8. Check the result with the Flexygo mailbox and with any other mailbox in the organization ([Test-ServicePrincipalAuthorization](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/test-serviceprincipalauthorization)):

    ```powershell
    Test-ServicePrincipalAuthorization -Identity $objectId -Resource $mailbox | Format-Table
    Test-ServicePrincipalAuthorization -Identity $objectId -Resource '<another mailbox>' | Format-Table
    ```

    The **InScope** column must say `True` for each role with the Flexygo mailbox, and `False` with the other one.

    !!! warning "If it also says `False` with the Flexygo mailbox"
        Most likely the scope filter was left empty: for example, if the `$mailbox` variable had no value when the scope was created (another PowerShell window). Check it:

        ```powershell
        Get-ManagementScope -Identity 'Flexygo Mailbox' | Format-List Name,RecipientFilter
        ```

        If `RecipientFilter` does not hold the Flexygo mailbox, fix it and run the check again ([Set-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-managementscope)):

        ```powershell
        Set-ManagementScope -Identity 'Flexygo Mailbox' -RecipientRestrictionFilter "UserPrincipalName -eq '<Flexygo mailbox UPN>'"
        ```

9. Close the session:

    ```powershell
    Disconnect-ExchangeOnline
    ```

10. If you want Flexygo to read the secret's expiry by itself, do step 7 of section 6 (only `Application.Read.All`). Then send the test from section 5.

!!! warning "Two things the test does not tell you"
    - `Test-ServicePrincipalAuthorization` **does not take Entra permissions into account** ([Testing Authorization](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#testing-authorization)). Also check in **API permissions** that `Mail.Send` and `Mail.ReadWrite` are not shown as granted.
    - Changes take **between 30 minutes and 2 hours** to apply: Exchange caches the application's permissions. The test command skips that cache, so it can say `True` before Flexygo is able to send ([Limitations](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#limitations)).

### If you change the mailbox

You change the scope filter. The change applies to every assignment that uses that scope ([Set-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-managementscope)):

```powershell
Set-ManagementScope -Identity 'Flexygo Mailbox' -RecipientRestrictionFilter "UserPrincipalName -eq '<new mailbox UPN>'"
```

Then repeat the check in step 8 with the new and the old mailbox, wait up to 2 hours, change **Mailbox (UPN)** in Flexygo (section 5) and send a test.

### How to remove it

Connected as in steps 3 and 4. Each `Remove-` command asks for confirmation: answer `Y` ([Remove-ManagementRoleAssignment](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/remove-managementroleassignment), [Remove-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/remove-managementscope), [Remove Service Principal](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#remove-service-principal)):

```powershell
Remove-ManagementRoleAssignment -Identity 'Flexygo Mail.Send'
Remove-ManagementRoleAssignment -Identity 'Flexygo Mail.ReadWrite'   # only if you created it
Remove-ManagementScope -Identity 'Flexygo Mailbox'
Remove-ServicePrincipal -Identity '<Object ID from Enterprise apps>'
```

If you also delete the application in Entra, Exchange removes its assignments by itself, but **not** the scope: delete it with `Remove-ManagementScope` ([FAQ](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#if-i-delete-a-service-principal-in-microsoft-entra-what-happens-in-exchange)).

---

## 8. Large attachments

!!! info "How large can a message be?"
    Normally, up to **35 MB** per message. That is the usual limit of Microsoft 365 mailboxes, and it is the same with both permission options. Your company's Exchange administrator can change it, up to a maximum of **150 MB**. The limit of the mailbox that receives the message also counts.

Two things are needed: the `Mail.ReadWrite` permission (section 6, step 4, or section 7, step 7) and a mailbox that accepts messages of that size. Without `Mail.ReadWrite`, Flexygo sends about **2.2 MB of attachments** in total (see *What Flexygo's sending accepts today*, in section 10).

### Example: a 100 MB PDF

1. **What Microsoft Graph requires.** An attachment can be up to **150 MB** and, from 3 MB, it is uploaded in parts ([Attach large files](https://learn.microsoft.com/en-us/graph/outlook-large-attachments)). The PDF fits.
2. **How much it grows when sent.** The maximum size counts the whole message: headers, body, attachments and their encoding. Base64 encoding makes the attachment **about 33% larger** ([Message size limits](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online#understand-the-effective-maximum-message-size-limit)). The 100 MB PDF takes about **134 MB** in the message (100 × 1.33, plus body and headers).
3. **What size to set on the Flexygo mailbox.** The maximum send size (*MaxSendSize*) must be above those 134 MB. The default is **35 MB** and the maximum is **150 MB**, so it must be set to **150 MB** ([Customizable maximum message size](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online#customizable-maximum-message-size)). Measured with Flexygo and the default limits (35 MB): a **34 MB attachment arrives**; a **36 MB** one is accepted by Microsoft but **not delivered**; a **40 MB** one is rejected and Flexygo shows the error. Leave some margin below the maximum size.

    !!! warning "Sent means accepted, not delivered"
        In **Outbox Mails**, "Sent" means Microsoft accepted the mail. If it is not delivered afterwards (for example, because of its size), Flexygo does not find out: check **Sent Items** and any non-delivery report in the mailbox.

4. **Who changes it.** An Exchange administrator, on the sending mailbox (the Flexygo one). See *Changing the mailbox maximum size* below.
5. **What happens at the destination.**
    - If the recipient is on Microsoft 365, their mailbox must accept receiving that size (*MaxReceiveSize*, 36 MB by default). The administrator of **their** organization changes it.
    - If it leaves Microsoft (Gmail, another provider, an on-premises Exchange), Microsoft documents a maximum of **112 MB**, because of another 33% encoding ([Exchange Online limits, note 2](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#message-limits-1)). A 100 MB PDF **will not reach** a recipient outside Microsoft.
    - The recipient's server may have a lower limit and **reject it**. A non-delivery report then arrives in the Flexygo mailbox ([What should you check if a large message still fails?](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online#what-should-you-check-if-a-large-message-still-fails)).
6. **Speed.** Microsoft Graph accepts **150 MB of uploads every 5 minutes** per application and mailbox ([Graph throttling limits](https://learn.microsoft.com/en-us/graph/throttling-limits#outlook-service-limits)). Two mails in a row with a 100 MB PDF go over that figure: Microsoft answers 429, Flexygo waits as long as Microsoft asks and retries.
7. **Flexygo.** If the **MaxSizeAttachment** or **MaxSizeMail** settings exist, they must allow 100 MB.

For very large files, Microsoft recommends sending a link (OneDrive or SharePoint) instead of the attachment ([A better option for very large files](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online#a-better-option-for-very-large-files)).

### Changing the mailbox maximum size

An Exchange administrator does it. The value goes from 1 to 150 MB and is changed on the sending mailbox (the Flexygo one).

**In the Exchange admin center** ([admin.cloud.microsoft/exchange](https://admin.cloud.microsoft/exchange#/)):

1. Browse to **Recipients** > **Mailboxes** and choose the Flexygo mailbox.
2. Open **Message size restrictions** and change the maximum send and receive sizes. The official documentation gives no more clicks than these.

**Or with PowerShell**, connected as in section 7, steps 3 and 4 ([Set-Mailbox](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-mailbox)):

```powershell
Set-Mailbox -Identity '<mailbox UPN>' -MaxSendSize 150MB -MaxReceiveSize 150MB
```

Microsoft asks you to wait **up to 30 minutes** before testing the new value.

---

## 9. Common errors

The messages appear in the **Check** or **Send test email** result, in the mail queue row or in Health. They may end with the HTTP status in brackets.

| Flexygo message | Most likely cause | What to do |
|---|---|---|
| **Check the Entra tenant ID or domain.** | The Tenant ID does not exist or was miscopied | Copy it again (step 3.9) |
| **Check the application ID and its tenant.** | The application does not exist in that tenant | Check that the Application (client) ID and the Tenant ID belong to the same tenant |
| **Check the client secret. Use its value, not its ID.** | **Secret ID** was copied instead of **Value**, or the value is incomplete | Create a new secret and copy **Value** (section 4) |
| **The Microsoft 365 client secret has expired. Create a new secret in Entra and update it in Flexygo.** | The secret is past its **Expires** date | Section 4, renewal |
| **Microsoft 365 denied sending. Check Mail.Send, admin consent and access to the mailbox.** | `Mail.Send` or consent is missing, or the mailbox is outside the scope | Option 1: section 6, steps 6 and 8. Option 2: section 7, step 8, and wait up to 2 hours |
| **Mailbox not found. Check the sign-in address and tenant.** | An alias was entered instead of the UPN, or the user has no Exchange Online mailbox | Enter the UPN (step 3.10) |
| **Microsoft 365 refused the large attachments. Grant the Microsoft Graph Mail.ReadWrite application permission…** | Mail with large attachments without `Mail.ReadWrite` | Section 6, step 4, or section 7, step 7. Nothing is left in the mailbox |
| **The message exceeds the maximum size of the Microsoft 365 mailbox (35 MB by default, up to 150 MB…)** | The message is larger than the mailbox's maximum send size | Reduce the attachments, send a link, or raise the size (section 8) |
| *The message body and its inline images exceed the Microsoft Graph 4 MB request limit…* | The body and inline images do not fit in one request. `Mail.ReadWrite` does not fix this | Make the body images smaller or use a link |
| *Microsoft Graph did not answer the send of the draft. Acceptance is unknown…* | The connection dropped while sending a mail with large attachments | Check **Sent Items** before sending it again, and delete the draft if it is still in **Drafts** |
| **No confirmation from the server. Check the connection.** | The Backend cannot reach Microsoft | Check outbound HTTPS to the domains in section 2 |

Other cases without a message of their own:

- **The Grant admin consent button is disabled.** Your account lacks the role to grant Microsoft Graph application permissions. It needs **Privileged Role Administrator**.
- **With option 2, the application can still use other mailboxes.** `Mail.Send` is still granted in Entra (section 7, step 1).
- **The permission was changed and it still fails.** With option 1, **Grant admin consent** has to be selected again. With option 2, the cache takes between 30 minutes and 2 hours.
- **A command in section 7 asks for `Enable-OrganizationCustomization`.** Run it once and repeat the command (section 7, step 5).
- **The test says "accepted" and nothing arrives.** Check **Sent Items** and any non-delivery report in the mailbox. Also check the limits in section 10: with an `onmicrosoft.com` domain, Microsoft returns error `550 5.7.236` after 100 external recipients a day.
- **Microsoft answers 429 (too many requests).** Flexygo waits as long as Microsoft asks and sends the same message again. The queue is delayed, but nothing is lost or duplicated.

---

## 10. Limits

Each figure says where it comes from. What Microsoft does not publish is marked **not documented**.

### Mailbox limits (Exchange Online): they apply with any route

They count the same whether mail leaves through Graph, through SMTP or from Outlook. The Graph `sendMail` page says delivery is subject to the Exchange Online limits, and the SMTP page points to the same mailbox limits.

| Limit | Figure | Source |
|---|---|---|
| Messages per minute | **30**. The excess is delayed to the following minutes. Over SMTP it is rejected and the client must retry | [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-1) |
| Recipients per day | **10,000** in 24 hours. Once reached, the mailbox cannot send until it drops below that figure | Same |
| Recipients per message (To + Cc + Bcc) | Customizable **up to 1,000**. Default value: **not documented** on that page | Same |
| Tenant external recipients (TERRL) | Depends on the number of licenses. Trial tenant: **5,000 a day** | Same |
| Sending from an `onmicrosoft.com` domain | **100** external recipients a day per organization | Same |
| Message size | Default **35 MB** to send and **36 MB** to receive. Configurable from **1 to 150 MB**. Outside Microsoft datacenters, at most **112 MB** | [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#message-limits-1) and [Message size limits](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online) |
| Attachments per message | **250** | [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#message-limits-1) |
| Headers / subject | **256 KB** in total (32 KB each) / **255** characters | Same |

Size counts the whole message: headers, body, attachments and their encoding. The sender's send limit and each recipient's receive limit both apply. The example in section 8 applies this to a 100 MB PDF.

### Microsoft Graph only (per application and mailbox)

| Limit | Figure | Source |
|---|---|---|
| Requests | **10,000** in 10 minutes | [Graph throttling limits · Outlook](https://learn.microsoft.com/en-us/graph/throttling-limits#outlook-service-limits) |
| Concurrent requests | **4** | Same |
| Upload (POST, PUT, PATCH) | **150 MB** in 5 minutes | Same |
| Size of one write request | **4 MB**. Above it, Microsoft answers 413 | [Use the Microsoft Graph API](https://learn.microsoft.com/en-us/graph/use-the-api) |
| Attachment in a single request | Under **3 MB** | [Attach large files](https://learn.microsoft.com/en-us/graph/outlook-large-attachments) |
| Attachment through an upload session | **3 to 150 MB**, with `Mail.ReadWrite` | Same |

These limits count per application-mailbox pair: going over with one mailbox does not affect another.

### SMTP only (authenticated submission to `smtp.office365.com`)

This is what **Username and password** authentication uses against Microsoft 365.

| Limit | Figure | Source |
|---|---|---|
| Recipients / messages | **10,000** recipients a day and **30** messages a minute. These are the same figures as the mailbox's. Whether they are a separate counter: **not documented** | [Set up an application to send email](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365) |
| Message size over SMTP | No figure of its own: **not documented** beyond the mailbox limit | — |
| Requirements | Port **587** (or 25), TLS 1.2 or 1.3, and SMTP AUTH enabled on the mailbox. Organizations created after January 2020 have it disabled | Same |
| Username and password (Basic) | **Disabled by default** in existing tenants **at the end of December 2026**, though the administrator can turn it back on. New tenants no longer have it. The final removal date will be announced in the **second half of 2027** | [Exchange Team, 27 Jan 2026](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835) |

### What Flexygo's sending accepts today

Read from the version 10.1 code:

| Case | What fits |
|---|---|
| **Microsoft 365 without `Mail.ReadWrite`** | The whole message goes in one 4 MB request, encoded twice (MIME and request). In practice, **about 2.2 MB of attachments in total**: in the test, 2,250,000 bytes fitted and 2,400,000 did not. If it does not fit, Flexygo asks for `Mail.ReadWrite` |
| **Microsoft 365 with `Mail.ReadWrite`** | The body and inline images must still fit in one request (about 2.2 MB). Attachments go separately: those under 3 MB in one request each, those of 3 MB or more in 3 MB parts. Each attachment can be up to **150 MB** (Graph limit). The total is limited by the mailbox maximum send size: **35 MB** by default and up to **150 MB** |
| **Username and password (SMTP)** | Flexygo sets no limit of its own. The mail server's mailbox size applies |
| **In every case** | If the Flexygo settings **MaxSizeAttachment** (size of each attachment) and **MaxSizeMail** (sum of attachments), in MB, exist, they are checked before sending |

Flexygo sets no quota of its own for messages per minute or recipients. If Graph answers 429, it waits as long as Microsoft asks and retries the same message.

---

## Sources

Checked on **16 Dec 2026**. In brackets, the update date each page shows.

**Entra and Microsoft Graph**

- [Register an app in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app) (5 Dec 2026)
- [Configure app access to web APIs](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-configure-app-access-web-apis) (5 Dec 2026)
- [Grant tenant-wide admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent) (7 Dec 2026)
- [Add and manage app credentials](https://learn.microsoft.com/en-us/entra/identity-platform/how-to-add-credentials) (5 Dec 2026)
- [How to find your tenant ID](https://learn.microsoft.com/en-us/entra/fundamentals/how-to-find-tenant) (9 Apr 2026)
- [Microsoft Graph permissions reference](https://learn.microsoft.com/en-us/graph/permissions-reference) (2 Dec 2026)
- [user: sendMail](https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0) (19 Jun 2026)
- [Attach large files to Outlook messages](https://learn.microsoft.com/en-us/graph/outlook-large-attachments) (6 Aug 2025)
- [Use the Microsoft Graph API](https://learn.microsoft.com/en-us/graph/use-the-api) (6 Aug 2025)
- [Microsoft Graph throttling limits](https://learn.microsoft.com/en-us/graph/throttling-limits#outlook-service-limits) (19 Nov 2026)

**Exchange Online and PowerShell**

- [RBAC for Applications in Exchange Online](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac) (27 Oct 2026)
- [About the Exchange Online PowerShell module](https://learn.microsoft.com/en-us/powershell/exchange/exchange-online-powershell-v2) (1 Aug 2026) and [Connect to Exchange Online PowerShell](https://learn.microsoft.com/en-us/powershell/exchange/connect-to-exchange-online-powershell) (18 Jun 2026)
- [Set-ExecutionPolicy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy) (31 Aug 2026)
- [Enable-OrganizationCustomization](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/enable-organizationcustomization), [New-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/new-managementscope), [Set-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-managementscope), [Remove-ManagementRoleAssignment](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/remove-managementroleassignment) (16 May 2026)
- [Filterable properties for the RecipientFilter parameter](https://learn.microsoft.com/en-us/powershell/exchange/recipientfilter-properties)
- [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits) (23 Nov 2026)
- [Message size limits in Exchange Online](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online) (3 Nov 2026)
- [Set up a device or application to send email](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365) (5 Oct 2026)
- [Updated SMTP AUTH Basic Authentication deprecation timeline](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835) (27 Jan 2026, version 3.0 of 29 Jan 2026)
