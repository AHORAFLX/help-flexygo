# Control panel <span class="fh-version-tag" title="Available since version 10">10.0+</span>

In skin2026 the control panel is a single screen with everything an administrator needs to maintain the application: which origin they are working in, how much there is of each thing, the configuration tools grouped by area, the maintenance actions and the latest things they have touched.

<figure markdown="span">
  ![The control panel in skin2026](../../docs_assets/images/ControlPanel/panel.png)
  <figcaption>The control panel: status and shortcuts at the top, actions, areas with their tools and, on the right, recent work</figcaption>
</figure>

---

## 1. Where it is

In the left rail, under **Administration** → **Control panel**. The entry is visible with **development mode** turned on (**Develop Mode**, at the bottom of the same rail).

---

## 2. What you see

### Status

- **Active origin**: the origin you are working in (whatever is created gets this origin, and it is what *Generate scripts* and *Export as project* export).
- **Licence** → **View status**: opens the licence status.

### Shortcuts

A row of shortcuts to the most used lists, each with its figure:

| Shortcut | Figure |
|---|---|
| **Objects** (with **+** to create one with the wizard), **Pages**, **Modules**, **Processes** | Those of the active origin / the total. `555/578` in Modules: 555 belong to the active origin out of 578 in total |
| **No list template** | Objects of the active origin without a list template / objects of the active origin |
| **Users**, **Roles**, **Templates**, **App offline** | How many there are |
| **AI agents** | No figure: takes you to the configured AI agents |
| **WebAPI** | **on** (in green) if the installation's WebAPI is enabled, **off** (neutral) if not. Takes you to its configuration |

### Actions

<figure markdown="span">
  ![The control panel actions](../../docs_assets/images/ControlPanel/acciones.png)
  <figcaption>The maintenance actions</figcaption>
</figure>

| Action | What it does |
|---|---|
| **Reload cache** | Reads the system configuration again |
| **Convert to dev database** | Converts the database into a development one: deletes the licence and locks users. It carries the warning triangle |
| **Preview** | Shows the page as a phone or tablet would see it, and rotates it |
| **Minify JS/CSS** | Toggle: serves compressed files |
| **Diagnostics** | Environment check |
| **Table changes** | What has changed in the data model |
| **Generate scripts** | The `MERGE` scripts of the active origin |
| **Export as project** | Converts the application into a project of the product template ([Export the application as a project](../../2ProductDevelopment/8ExportProject/2Reference.md)) |
| **Translate** | Translates the database texts into another language |

!!! note "The dollar sign in the scripts"
    After updating Flexygo, the first time you generate the scripts of a project again, the dollar sign (`$`) appears in the data scripts as `\u0024`. It is normal: the stored value is the same, and the scripts generated before keep working.

### Areas

On the left, the configuration areas —**Pages and modules**, **Objects**, **Security**, **Logic and rules**, **Reports**, **Environment**, **Other tools**, **Offline app**, **Connectors**—, each with the number of tools it contains. The number counts **what the user can see**: with different security, a different number. When you choose an area, its tools appear to its right; **Environment** contains, for example, the [health panel](HealthPanel.md). Under **Environment → Application configuration**, administrators can [view and edit Backend and Frontend settings](AppSettings.md).

### Your recent work

On the right, the latest records the user has touched: which one, of what type (user, view, page…), what they did (creation, change, deletion, process) and when.

### Designer changes <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #live-101 }

Check the active origin before generating scripts. The panel separates items in the current origin from the project’s objects and collections. **Generate scripts** opens the same form from the panel and Quick Access. When creating an object, enter a readable description. Unresolved field placeholders prevent saving in both the wizard and the object form.

In **Development**, to see designer or SQL changes, including procedures, on the next request, enable this setting in the backend development configuration.

```json
{
  "FlexygoDev": {
    "LiveConfig": { "Enabled": true }
  }
}
```

The option is off by default. You can also use `FlexygoDev__LiveConfig__Enabled=true`. `FlexygoDev:LiveConfig:Tables` replaces the list of watched configuration tables. Saving data does not flush the cache. Other environments retain their usual behaviour.

## 3. Create a table in a new database <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

1. Under **Shortcuts**, click **+** next to **Objects**. In **Identity**, enter the names and titles for the record and collection.
2. In **Source**, choose **A new table** and select the **Connection**. On SQL Server, **Schema** defaults to `dbo`. You can choose another schema in that database even if it has no tables yet. Check the schema again if you change the connection.
3. Fill in **New table name** and **Key fields**. For example, to create `dbo.Warehouses`, leave **Schema** set to `dbo`, enter `Warehouses` as the name and add `WarehouseId` as the key.
4. Click **Continue**. Check the details in **Review** and click **Create object**.

## 4. Change list settings from the object <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

In skin2026, open **Objects** in the control panel, find the object and open it. In the object workbench, go to **Structure → Collection**. You can change the list title and icon, default page size, filter and sort order. Save your changes and open the list to check them.

If the object has no collection, the section tells you so. Offline objects do not show this section.
