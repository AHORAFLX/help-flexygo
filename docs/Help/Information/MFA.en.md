# Flexygo MFA

!!! info "New in version 10.1"

    From the profile menu, you can turn on **Two-factor authentication** with an authenticator app or a password manager that generates codes. Scan the QR code or enter the key manually, then type the six-digit code. Keep the ten recovery codes in a safe place: each can be used once to sign in without the phone.

    It also applies to domain users, single sign-on and AI assistant connections. Administrators can reset a user's settings from their record.

    ![New in version 10.1](../../docs_assets/images/MFA/two-factor-app.png)

Implementation of **Multi-Factor Authentication (MFA)** system.

What is MFA and why is it important? MFA adds an additional layer of security by requiring users to verify their identity using two or more different methods before accessing their accounts. This measure significantly reduces the risk of unauthorized access, thus protecting your data and the integrity of your information.

## Verification options

With flexygo MFA, **administrators** choose how each sign-in is verified:

* **Email**: a code is sent to the user's email address.
* **SMS**: a code is sent to the user's mobile.
* **Authenticator app** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>: the user reads the code in an app on their mobile, such as Microsoft Authenticator or Google Authenticator. Nothing has to be sent.

Remember that to use **MFA by SMS** you must have [Abh SMS integration](../AhoraBusinessHub/AbhSms.md).
{: .flx-warning-card }

### If the SMS does not arrive <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

Check that the mobile number is confirmed. If delivery fails, verification remains pending. Request another code from the same screen. Resending does not restart the countdown.

## Use the authenticator app <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

### Set it up

If your administrator requires it, the setup appears when you sign in. Otherwise, open it yourself: in your profile menu, **Two-factor authentication** and **Enable two-factor authentication**.

1. Scan the QR code with the app. If you cannot, copy the key and enter it in the app.
2. Enter the six-digit code shown by the app and select **Confirm and activate**.
3. Save the recovery codes.

![App setup, with the QR code and the key hidden](../../docs_assets/images/MFA/app-setup-en.png)

### Save the recovery codes

There are ten, and they let you sign in without your mobile. Each one works only once. Select **Copy codes** and keep them in a safe place, not on the mobile: they are not shown again.

![Recovery codes, hidden, with the button that copies them](../../docs_assets/images/MFA/app-recovery-codes-en.png)

To get new ones, use **Generate new recovery codes** in **Two-factor authentication**. The previous codes stop working. When you use the last one, flexygo asks you to generate more.

### Sign in

After your password, enter the code from the app. If you select **Remember device**, it will not ask you again in that browser for the number of days set by the administrator. Do not select it on a shared computer.

![Screen that asks for the code from the app](../../docs_assets/images/MFA/app-code-en.png)

### If you lose your mobile

Enter a recovery code instead of the code from the app. If you have none left, ask an administrator to reset your app: the next time you sign in you can set it up on your new mobile.

## Granular control

Furthermore, at flexygo we understand that not all users require the same level of security. Therefore, we have incorporated the ability to define which **roles or users** will have two-step verification enabled. This allows for accurate and efficient management of application security.

## How to configure it?

First of all, review these settings. They are in **Control panel**, **Environment**, **Settings**, in the **Security** group:

![MFA settings](../../docs_assets/images/MFA/mfa-settings-en.png)

* **MFA_Type**: the type of MFA that will be used: email, SMS or authenticator app.
* **MFA_cookie_duration**: the number of days a remembered browser is not asked for the code again. With 0, the box is not shown.
* **MFA_AllowAuthenticator** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>: lets any user turn on the app from their profile, even when **MFA_Type** is a different one. It is on by default.

Then set who must use MFA, on the user or on their role.

![Two-factor authentication on a user](../../docs_assets/images/MFA/mfa-user-en.png)

![Two-factor authentication on a role](../../docs_assets/images/MFA/mfa-role-en.png)

With the email type, users are asked for the code they receive when they sign in:

![Screen that asks for the code received by email](../../docs_assets/images/MFA/mfa-email-code-en.png)

### Manage the authenticator app <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

| I want to | How |
|---|---|
| Require it | Choose the app in **MFA_Type** and turn on two-factor authentication on the user or their role. Anyone without it sets it up when they sign in. |
| Leave it optional | Leave **MFA_AllowAuthenticator** on. Anyone who turns it on uses it instead of email or SMS. |
| Not allow it | Turn off **MFA_AllowAuthenticator** and choose another type in **MFA_Type**. Users who already had it are no longer asked for it. |
| Remove it from someone | On the user's page, select **Reset authenticator app**. If it is required, they set it up again when they sign in. |

![User page with the option that resets the app](../../docs_assets/images/MFA/app-reset-en.png)

Users who are required to use it cannot turn it off. Users who turned it on themselves can.

### Domain, single sign-on and Cl@ve

The app is also requested from **domain users**, whether they enter their password or sign in automatically with their Windows session.

With **single sign-on** or [Cl@ve](../Connectors/ClaveAuthentication.md), flexygo is ready to ask for the code on return from the provider. Before requiring it, check it in your environment with a test user.
{: .flx-warning-card }
