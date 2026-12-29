# IIS: WebDAV and locked sections

Flexygo receives **PUT** and **DELETE** requests: the WebAPI and several internal features use them. Two things in IIS prevent it:

| What you see | What happens | What to do |
|---|---|---|
| The application does not open: **HTTP 500.19**, code **0x80070021**, "This configuration section cannot be used at this path" | IIS has the `modules` or `handlers` sections **locked**, and Flexygo's `web.config` needs them | [Allow both sections](#unlock) |
| The application opens, but editing or deleting through the WebAPI returns **HTTP 405** (*Method Not Allowed*) | **WebDAV** is installed in IIS and takes the PUT and DELETE requests | [Remove WebDAV from the application](#webdav) |

**Since which version.** The 500.19 can appear since the first stable version of 10.0 (10.0.0.1): since then Flexygo's `web.config` removes WebDAV from the application, and it needs both sections to do so. It happens **even if WebDAV is not installed**. If your 10.0 already runs on that server, it already has the permission and there is nothing to do before updating. If the 500.19 appears when updating, the permission was given only to the application's path: give it to the site with the commands below.

---

## Allow the `modules` and `handlers` sections { #unlock }

You must be an administrator of the server. Choose one of the two ways. The change restarts the affected applications for a few seconds.

=== "Only your site"

    This is the recommended way: the other sites on the server stay as they are. Open the **Command Prompt** (`cmd`, not PowerShell) **as administrator** and replace `Site` with the name of the IIS site that holds the application:

    ```bat
    %windir%\system32\inetsrv\appcmd.exe unlock config "Site" /section:system.webServer/modules /commit:apphost
    %windir%\system32\inetsrv\appcmd.exe unlock config "Site" /section:system.webServer/handlers /commit:apphost
    ```

    - It covers every application on that site: the Frontend, the Backend and the copy the updater prepares, which goes on another path of the same site.
    - If the Backend is on another site, repeat both commands with its own.
    - To allow it for one application only, add its path: `"Site/myapp"`. Then, when updating, the copy of the new version may return the 500.19.

=== "The whole server"

    Any application on the server will be able to change those two sections in its `web.config`. Use it if the server is only for your applications.

    **With screens**

    1. Open **Internet Information Services (IIS) Manager** and select the **server**, the first node of the tree.
    2. Open **Feature Delegation**.
    3. Select **Modules** and, on the right, click **Read/Write**.
    4. Do the same with **Handler Mappings**.

    **With commands**, in the **Command Prompt** (`cmd`, not PowerShell) as administrator:

    ```bat
    %windir%\system32\inetsrv\appcmd.exe unlock config /section:system.webServer/modules
    %windir%\system32\inetsrv\appcmd.exe unlock config /section:system.webServer/handlers
    ```

**Check** that the application opens. If the 500.19 is still there, look at **Config File** and **Config Source** on the error page: they say which file and which section are still locked.

The [installer](1Installer/Deployment.md) does this by itself for the applications it installs or migrates. If it cannot, it shows the command to run.

---

## Remove WebDAV from the application { #webdav }

The `web.config` that comes with Flexygo already does it. The 405 appears when the application keeps its own or an old `web.config`: the updater [respects the existing one](3Updater/UpdateFlow.md#what-happens-to-webconfig-in-iis).

**How to tell.** Send a DELETE to an address that does not exist, so no data is touched:

```powershell
curl.exe -k -i -X DELETE https://server/myapp/webdav-test
```

- **404**: the request reaches Flexygo. WebDAV is not in the way.
- **405**: IIS keeps it.

Repeat the test with the Backend address.

**How to fix it.** In the `web.config` of the **Frontend** and of the **Backend**, inside `<system.webServer>`, add whatever is missing. If `<modules>` or `<handlers>` already exist, put the line inside them without repeating them:

```xml
<system.webServer>
  <modules>
    <remove name="WebDAVModule" />
  </modules>
  <handlers>
    <remove name="WebDAV" />
    <!-- Keep here the add name="aspNetCore" line you already have -->
  </handlers>
</system.webServer>
```

**Both** `remove` lines are needed. Removing only the handler, or turning WebDAV publishing off, is not enough: PUT and DELETE still return 405. If saving brings up the 500.19, [allow the sections first](#unlock).

If nobody uses WebDAV on the server, you can also uninstall it: it is the **WebDAV Publishing** feature of IIS.
