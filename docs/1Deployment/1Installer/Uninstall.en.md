# Installer: Uninstall Mode

The uninstaller removes a Flexygo application deployed in IIS. It is accessed from the **Uninstall** button in the bottom-left corner of the installer's main screen.

---

## Available applications

The uninstaller automatically detects all Flexygo applications installed in IIS and shows them in a list. Each application has its own **Uninstall** button.

---

## Confirmation

When you click **Uninstall** on an application, a confirmation dialog is shown detailing what will be removed:

- The Frontend and Backend applications
- The IIS sites/applications
- The Application Pools
- The configuration database (`ConfConnectionString`)
- The physical files on disk

!!! warning "Data databases"
    Data databases (`DataConnectionString` and others) are **NOT removed automatically**. If you want to delete them, do so manually from SQL Server once the uninstallation is complete.

!!! danger "This action cannot be undone"
    Back up the data database before continuing if you need to keep the application's records.

---

## Uninstallation completed

When finished, the installer shows a summary of the removed items.

!!! tip "Reinstalling after uninstalling"
    To reinstall Flexygo on the same server, run the installer again in [Deployment](Deployment.md) mode.
