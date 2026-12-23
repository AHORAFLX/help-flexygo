# Mail Accounts Settings

Configure email account for users and profiles by overwriting the SMTP settings of the `MailSettings` section of the **Backend** `appsettings.json`. In case you configure mail setting account for an user it'll take it to send mails. In case you configure mail setting account for a profile it'll take it to send mail. If you related both it'll use the user configuration. If there aren't any configuration, the application will take the `MailSettings` SMTP settings (see [Reference: appsettings.json](../../1Deployment/2ConfigWizard/AppSettingsReference.md)).

## Automated mail <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

Flexygo marks security notices, password recovery messages, verification messages and mentions with `Auto-Submitted: auto-generated`. Mail and support systems that recognize this header can suppress automatic replies and avoid duplicate tickets. To mark your own notifications, pass `AutoSubmitted: true` to `SendTemplateMail`. The default is `false`. Messages written by a person are unchanged.

## Create Mail Account

You can manage the mail accounts settings from the control panel → **Security** area → *Mail Accounts* (in the flexy2022 skin: *Admin Work Area > Security > Mail Accounts*).

![Security area of the control panel](../../docs_assets/images/MailAccountsSettings/control-panel-security-2026.png "Image 1. Security area of the control panel (Spanish interface)")

Complete the mail server and account info to send mails from a specific configuration.

![](../../docs_assets/images/MailAccountsSettings/NewMailAccountSetting.PNG "Image 2. New Mail Account Setting")

## Link Mail Account

You can link email account settings to users in the control panel → **Security** area → *Users* (in the flexy2022 skin: *Admin Work Area > Security > Users*).

![](../../docs_assets/images/MailAccountsSettings/MailAccountUsers.PNG "Image 3. Mail Account Users")

You can link email accounts settings to profiles in the control panel → **Security** area → *Profiles* (in the flexy2022 skin: *Admin Work Area > Security > Profiles*).

![](../../docs_assets/images/MailAccountsSettings/MailAccountProfiles.PNG "Image 4. Mail Account Profiles")

## Testing Mail Account

You have two different options to test email account settings.

1\. You can test mail configuration from a specific mail account settings or completing the mail account configuration by yourself.

![](../../docs_assets/images/MailAccountsSettings/MailAccountSettingProcesses.PNG "Image 5. Mail Account Setting Processes")

2\. You can test a **specific user mail account** configuration by sending a test mail.

![](../../docs_assets/images/MailAccountsSettings/MailAccountMailTest.PNG "Image 6. Mail Account Mail Test")

Test any mail configuration from collection process by sending a test mail.

![](../../docs_assets/images/MailAccountsSettings/MailAccountsSettingsCollectionProcesses.PNG "Image 7. Mail Accounts Settings Collection Processes")

![](../../docs_assets/images/MailAccountsSettings/MailAccountsSettingsMailTest.PNG "Image 8. Mail Accounts Settings Mail Test")

## Change Mail Account Password

You can change the mail account password as Admin for every user.

![](../../docs_assets/images/MailAccountsSettings/MailAccountChangePassword.PNG "Image 9. Mail Account Change Password")

Any user who has an email account related can change the password from their control panel.

![](../../docs_assets/images/MailAccountsSettings/UserChangeMailPassword.PNG "Image 10. User Change Mail Password")