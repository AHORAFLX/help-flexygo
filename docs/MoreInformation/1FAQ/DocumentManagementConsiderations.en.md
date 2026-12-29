# What should I take into account for document management?

For document management to work correctly, there are several aspects to keep in mind.

## 1. Where documents and images are stored

Out of the box, the document and image managers save their files inside the application folder, in the Frontend's `wwwroot` folder (usually in `custom\documents` and `custom\images`). For an application in use, store them **outside the application**: configure `DocumentPath`, `ImagePath` and, if another user is needed to reach the folder, the `Impersonate` settings:

![](../../docs_assets/images/FAQ/DocumentManagementConsiderations/1.png)

To modify these values, go to the control panel → **Environment** area → *Settings*, group *Paths* → **Edit** (in the flexy2022 skin: *Admin Work Area > Environment > Settings*).

![](../../docs_assets/images/FAQ/DocumentManagementConsiderations/2.png)

!!! warning "Do not use the custom folder for documents"
    Every update copies the **custom** folder file by file, and the updater warns when it goes over 100 files or 2 GB. To move the documents and images you already have out of it, without changing any record, follow [Move documents and images out of the custom folder](../../1Deployment/3Updater/DocumentsOutsideCustom.md).

## 2. Permissions of the application account

The account the application runs as needs read and write permissions on the folders document management uses: in IIS, the identity of the Frontend and Backend application pools; if `ImpersonateEnabled` is on, the `ImpersonateUsername` user; with Kestrel or as a service, the service account.

![](../../docs_assets/images/FAQ/DocumentManagementConsiderations/3.png)

## 3. Available configuration types

In the document management configuration we can choose between two types of setup:

![](../../docs_assets/images/FAQ/DocumentManagementConsiderations/4.png)

* If we choose **Ahora Freeware ERP**, our document management will link to the ERP's document management; to do this we'll need to specify the ERP object it links to and that object's key.
* If we choose **Flexygo standard**, our document management will be stored at the path set in its configuration, which starts with `~` (e.g. `~/custom/documents`). `~` is the `DocumentPath` folder (or `ImagePath` for images) and, when it is empty, the Frontend's `wwwroot` folder: with the settings empty, the files end up inside the application. See [Move documents and images out of the custom folder](../../1Deployment/3Updater/DocumentsOutsideCustom.md).

## 4. Filtering limitations

If two levels of filtering are needed to display it, keep in mind that document management can't filter by the same field twice. To achieve this, you need to create a new field that concatenates both values — this becomes the field that document and image management relate on — or add an `identity` field to the main table.
