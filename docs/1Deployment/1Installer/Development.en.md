# Installer: Development Mode

The installer's **Development** mode is aimed at developers working with Flexygo projects in Visual Studio or VS Code. It offers three operations: creating a new product from the official template, creating an addon (in the products that support them, such as Flexygo), or managing existing products in the workspace.

!!! warning "Prerequisite for VS Code: Node.js in the global PATH"
    If you're going to work with the project from **VS Code**, you need **Node.js** installed and available in the system's **global PATH**. If it isn't in the PATH, the Frontend build will fail. See the [development requirements](../../2ProductDevelopment/1Requirements.md).

<figure markdown="span">
  ![Installer main screen — Development section](../../docs_assets/images/CoreDeployment/installer/develop-en.png)
  <figcaption>Main screen of Development mode</figcaption>
</figure>

---

=== "Create product"

    ## Create a new product

    This option generates the complete structure of a Flexygo product from the official template: Frontend, Backend, and database projects, ready to open in Visual Studio or VS Code.

    <figure markdown="span">
      ![Product creation screen](../../docs_assets/images/CoreDeployment/installer/develop-create-product-en.png)
      <figcaption>Form for creating a new product</figcaption>
    </figure>

    Enter the product name and the path where the project will be generated. The installer installs the template (or updates it if already installed) and also installs or updates the development tools:

    - **Flexygo Product Tools** — lets you generate NuGets and update the project from the command line or from the Visual Studio and VS Code extensions
    - **Flexygo MCP** — MCP server for building the application with Claude Code and other AI clients

    It then creates the solution. When it finishes, you can open it in VS Code from the installer itself.

    !!! tip "Command-line alternative"
        You can also create a product using the template directly with `dotnet new`. See the [Product Template](../../2ProductDevelopment/2Template.md) guide.

=== "Create addon"

    ## Create an addon

    The **Create addon** option only appears for the products that support addons, such as Flexygo. It generates an addon solution with the product's addon template: it asks for the product folder and the addon name, which must be different from the product's. If the folder is empty, it creates the product first and then the addon.

    <figure markdown="span">
      ![Create addon: product folder and addon name](../../docs_assets/images/CoreDeployment/installer/develop-create-addon-en.png)
      <figcaption>The addon details</figcaption>
    </figure>

    The whole process, from creation to packaging as a NuGet, is in [Create an addon](../../2ProductDevelopment/7Addons.md).

=== "Manage"

    ## Manage existing products

    This option scans the workspace for Flexygo projects and lets you **update** the Core version or **generate the NuGets** for the product.

    ### Finding the products

    Enter the **Workspace folder** and click **Scan projects**.

    ### Product list

    The products are shown with the currently installed version and the latest stable Flexygo version available. You can switch between list and grid view, and filter by name.

    <figure markdown="span">
      ![List of products found](../../docs_assets/images/CoreDeployment/installer/develop-manage-list-en.png)
      <figcaption>List view: current version → latest stable version available, with per-product actions</figcaption>
    </figure>

    ### Updating the Core version

    Click **Update** on the desired product to update the Core NuGet packages to the available version. The installer performs the process and confirms the result.

    !!! warning "Don't update the NuGet packages manually"
        The updater performs additional steps (resource synchronization, replacing the `appsettings` while keeping your `ConnectionStrings`, `DatabaseNuget` and `MailSettings`…; see [Product management](../../2ProductDevelopment/3ProductManagement.md)) that do not happen with a manual NuGet update from Visual Studio or VS Code.

    ### Generating the product's NuGets

    Click **Generate NuGets** to package the product. The installer asks for the version to tag the generated packages with.

    When it completes, the file explorer automatically opens with the folder where the packages were generated. The resulting packages (Frontend, Backend, Conf.Database, Data.Database) are then available to publish to a NuGet feed or distribute to the installer.
