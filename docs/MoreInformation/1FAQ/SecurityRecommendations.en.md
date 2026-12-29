# Security recommendations

Security in Flexygo is based on three fundamental steps.

## Step 1: HTTPS and SSL certificates

The key to most of this is having a secure address for the application (`https://`), by installing a paid certificate for the domain. This allows you to:

* Disable HTTP and use only HTTPS
* Encrypt communications between client and server
* Protect passwords and shared documents

## Step 2: password management

Flexygo implements automatic protection mechanisms, including locking after five failed attempts and configuring complexity parameters.

### Clear the old records in the Event Viewer { #clear-event-viewer }

The records left by updates done in IIS may contain database passwords. Clear them on the backend server, and do it **after** updating, because each update can leave new records:

1. Open the **Event Viewer** as administrator and go to **Windows Logs → Application**.
2. Click **Filter Current Log** and, in **Event sources**, tick the ones starting with `FlexygoUpdater`. If none appears, there is nothing to clear.
3. Click **Clear Log**. Windows does not let you delete single events: the whole log is emptied, including what other programs wrote. If you have to keep it, choose **Save and Clear** and leave the file where only administrators can reach it.
4. Also delete any copies you have exported or sent to another logging system.
5. If anyone else may have read them, change the SQL Server user's password and [set it in the backend `appsettings`](../../1Deployment/2ConfigWizard/EncryptedSettings.md#changing-an-encrypted-value-by-hand).

## Step 3: security audit

For customers with special requirements, a full audit is recommended covering: firewalls, communications, operating system versions and antivirus.

## Security measures built into Flexygo

* Static code analysis
* Security testing (ethical hacking)
* Heuristic blocking using white/grey lists
* Sentinel Agent for forensic auditing
* Continuous deployment
* Audit log of user actions

!!! warning "Important"
    You should never guarantee to your customer that your system is 100% secure, since it isn't — not with Flexygo, nor with anything else.

## See also

* [Secure Configuration Guide](../4Security/SecureConfigurationGuide.md)
* [Minimum requirements](MinimumRequirements.md)
