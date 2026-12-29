# Move documents out of the custom folder

!!! tip "This is a recommendation"
    It applies to any version. Every update copies the whole **custom** folder, file by file: the more documents you keep there, the longer it takes. Move them out once and every later update will be faster.

The application's **custom** folder is for customization: logos, avatars, interface images, your own JavaScript and CSS, and the DLLs of your processes. It is not a good place for the files of the **document manager** or the **image manager**, which grow every day. This page explains why, and how to move them out without changing a single record in the database.

!!! warning "Every update copies the whole custom folder"
    When you update, the new version is installed in a new folder and the **custom** folder is copied into it **file by file**. The previous version is kept so you can go back to it, with its own copy. With thousands of documents that step gets longer: in a real installation, over 6,000 files and 4.4 GB added more than a minute to the update.

## The updater warning

Before updating, the [Version management](VersionManagement.md) wizard measures the Frontend's custom folder (`<Frontend folder>\wwwroot\custom`) and the Backend's (`<Backend folder>\custom`). If either has more than **100 files** or more than **2 GB**, the requirements show the warning **Custom folder file count and size**, with the folder, the files and the size it measured.

It is only a warning: you can **Continue** with the update, but the deployment takes longer. To make it go away, follow the steps on this page.

## Why two settings are enough

Each document and image is stored in the configuration database with a path that starts with `~`, for example `~/custom/documents/Customers/15/contract.pdf`. Flexygo does not store the physical path: it works it out every time it reads the file, replacing `~` with a folder:

- If the **DocumentPath** (documents) or **ImagePath** (images) setting is empty, `~` is the Frontend's `wwwroot` folder. That is the default.
- If it has a value, `~` is that folder.

So, to move the files out, you only need to **copy them to a new folder keeping everything after `wwwroot`** and fill in both settings. The documents and images you already had are still shown, and new ones are saved in the new folder.

Example, with `DocumentPath` = `E:\FlexygoData\MyProject`:

| Stored path | Physical file |
|---|---|
| `~/custom/documents/Customers/15/contract.pdf` | `E:\FlexygoData\MyProject\custom\documents\Customers\15\contract.pdf` |

Note that `custom` stays in the physical path, because it is part of the stored path.

Both settings survive updates: an update keeps the values you changed in the settings.

## Steps

In the example, the new folder is `E:\FlexygoData\MyProject`. Do this at a quiet time: between the copy and the change of settings, whatever is uploaded only lands in the old folder (step 6 picks it up).

### 1. See which folders the managers use

Run this query on the configuration database:

```sql
SELECT 'Documents' AS Manager, ObjectName, TypeId, [Path] AS Folder FROM Documents_Objects_Config
UNION ALL
SELECT 'Images', ObjectName, TypeId, RootPath FROM Objects_Images_Settings
ORDER BY Manager, Folder;
```

- Rows with `TypeId` = `flexygo` are the ones this guide moves. They usually hang from `~/custom/documents` and `~/custom/images`.
- Rows of another type (the ERP's document management) do not use these settings: see [What these settings do not move](#what-these-settings-do-not-move).

Also check that no path was stored without `~`:

```sql
SELECT COUNT(*) AS DocumentsWithFullPath FROM Documents_Versions WHERE FilePath NOT LIKE '~%';
SELECT COUNT(*) AS ImagesWithFullPath FROM Objects_Images WHERE [Path] NOT LIKE '~%';
```

If any show up, read [Frontend and Backend on different servers](#frontend-and-backend-on-different-servers) first.

### 2. Create the new folder

It can be a folder on a local disk or a network folder (`\\server\share\MyProject`). It must be **outside the application's folders**, including the folder where previous versions are kept.

Use **the same folder for DocumentPath and ImagePath**. The stored paths already keep documents and images apart (`custom/documents`, `custom/images`), and some files are uploaded with one setting and shown with the other.

### 3. Grant read and write permissions

The account the application runs as needs **Modify** permission on the folder:

- **IIS**: the identity of the **Backend** application pool, which saves the files, and of the **Frontend** one, which serves them on download. You can see it in *Application Pools → Advanced Settings → Identity*.
- **Impersonation**: if the **ImpersonateEnabled** setting is `true`, files are read and written as the **ImpersonateUsername** user (with **ImpersonateDomain** and **ImpersonatePassword**). Grant the permission to that user.
- **Kestrel or Windows service**: the account the service runs as. On Linux, the user of the process.

With the IIS default identity (*ApplicationPoolIdentity*):

```shell
icacls "E:\FlexygoData\MyProject" /grant "IIS AppPool\<Frontend pool>:(OI)(CI)M" /grant "IIS AppPool\<Backend pool>:(OI)(CI)M"
```

On a network folder, grant it on both the share and the folder. The built-in identities (*ApplicationPoolIdentity*, *LocalSystem*, *NetworkService*) reach the network as the computer account (`DOMAIN\SERVER$`).

### 4. Copy the files keeping their path

Copy each folder from step 1 keeping what comes after `wwwroot`. For `~/custom/documents` and `~/custom/images`:

```shell
robocopy "<Frontend folder>\wwwroot\custom\documents" "E:\FlexygoData\MyProject\custom\documents" /E /COPY:DAT /R:1 /W:1
robocopy "<Frontend folder>\wwwroot\custom\images" "E:\FlexygoData\MyProject\custom\images" /E /COPY:DAT /R:1 /W:1
```

To check the copy, run the same commands with `/L` added: robocopy then only lists. In the summary, the files row must show **0** in the **Copied** column.

### 5. Fill in the settings

In the control panel → **Environment** area → *Settings*, group *Paths* (in the flexy2022 skin: *Admin Work Area > Environment > Settings*), set:

- **DocumentPath** = `E:\FlexygoData\MyProject`
- **ImagePath** = `E:\FlexygoData\MyProject`

Without `\custom` at the end. Then recycle the Backend application pool (or restart the service) so it surely picks them up.

### 6. Copy whatever was uploaded in the meantime

Run the commands from step 4 again. Robocopy only copies what is missing.

### 7. Check that it works

1. **An old document**: open a record with documents from before the change and download one. Do the same with an image.
2. **A new one**: upload a document and check that it shows up in `E:\FlexygoData\MyProject\custom\documents\...` and not in `wwwroot\custom`.
3. **The stored path** still starts with `~` (except with Frontend and Backend on different servers, see below):

    ```sql
    SELECT TOP 5 FilePath, flxInsertedDate FROM Documents_Versions ORDER BY flxInsertedDate DESC;
    ```

### 8. Remove the old copies

When the application has been running with the new folder for a few days, delete from `wwwroot\custom` the folders you moved (in the example, `custom\documents` and `custom\images`). On the next update the warning no longer shows up, or shows much less.

### 9. Add the folder to the backups

If the server backups included the application folder, they now have to include the new folder too.

## What stays in custom

Only the application's customization: logos, avatars, interface images, your own JavaScript and CSS, and the DLLs of processes and add-ons. All of it together should not go over **100-150 MB**. If it is still much more after moving the documents, look for the heaviest folder: it is usually data files someone saved there.

## What these settings do not move

- **File or image properties with a relative path.** A file or image property with *Root Path Type* = *Relative path (Default)* saves in the Frontend folder, and the browser requests it directly under `/custom/...`. Those files must stay in `wwwroot` while the property is set that way. To move them, change its *Root Path Type* to *Root folder from settings path* and move them with the same steps: the stored path does not change, but try it with one property first (upload, view and download a file) and then move the rest. To find them:

    ```sql
    SELECT ObjectName, PropertyName, RootPath FROM Objects_Properties
    WHERE ISNULL(RootPathType, 'RelativePath') = 'RelativePath' AND RootPath LIKE '~%custom%';
    ```

- **The ERP's document management.** If the manager is set up as *Ahora Freeware ERP*, documents and images go to the folders the ERP says (its `PATHFICHEROS` and `PATHIMAGENES` parameters), with their full path. **DocumentPath** and **ImagePath** are not used, and those files are not usually in custom.
- **Mail.** Messages and attachments saved by the mail module use their own setting, **MailPath**, which works like the other two.
- **The application's temporary files**, such as zip downloads (`custom\downloads`) or the packages in `custom\Scripting`. The application generates them and they do not need moving.
- **Hand-written links** to `/custom/documents/...` in templates or HTML modules. They stop working when you delete the old copies: change them to the document manager's links before step 8.

## Frontend and Backend on different servers

When the Frontend is on another server and **DocumentPath** or **ImagePath** have a value, the Backend asks it to save each file with the path already resolved, and the database keeps the **full physical path** instead of `~`. Those files are read fine, but they do not follow a later change of **DocumentPath** or **ImagePath**. That is why:

- The folder must exist **with the same path** for both servers. A network folder (`\\server\share\MyProject`) is the simplest way. See [what else must match](../Architecture.md#two-servers-paths).
- If the queries in step 1 find full paths pointing into `wwwroot\custom`, those records do not move on their own: copy their files and change their path in `Documents_Versions` (`FilePath` and `DownloadLink`) and `Objects_Images` (`Path`), with a database backup first.

## Going back

As long as you have not removed the old copies (step 8):

1. Copy back to `wwwroot\custom` whatever was uploaded to the new folder, with the commands from step 4 reversed (source and destination swapped).
2. Empty **DocumentPath** and **ImagePath** and recycle the Backend application pool.
3. Open a document and an image to check.

Records saved with a full path (Frontend on another server) still point to the new folder: do not delete it until you change their path.

See also: [What should I take into account for document management?](../../MoreInformation/1FAQ/DocumentManagementConsiderations.md) and [Flexygo Updater](UpdateFlow.md).
