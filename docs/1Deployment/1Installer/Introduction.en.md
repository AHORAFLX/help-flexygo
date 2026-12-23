# Flexygo Installer

The Flexygo installer is the main tool for managing the complete lifecycle of an installation: from the initial deployment to migration from previous versions or uninstallation.

<figure markdown="span">
  ![Installer main screen, with the menu on the left](../../docs_assets/images/CoreDeployment/installer/home-en.png)
  <figcaption>The main screen, with <b>Deployment</b> open</figcaption>
</figure>

First you choose [the product](Deployment.md#1-product-selection) and then what you want to do with it. The sun or moon at the top switches between light and dark mode.

## Available modes

The installer covers the following scenarios:

- **[Deployment](Deployment.md)** — Installation for a production or pre-production environment. Available in three variants: basic IIS (single shared site), advanced IIS (independent sites per component), and Docker, on this computer or on another server.

- **[Development](Development.md)** — Installation aimed at local development environments, with specific options for working with the source code.

- **[Migration](Migration.md)** — Migration of existing projects or applications from .NET Framework to Flexygo (modern .NET).

- **[Prepare machine](PrepareEnvironment.md)** — Review of the computer before developing or deploying: which programs and tools are missing or have a newer version, and installing them from the same screen.

- **[Uninstall](Uninstall.md)** — Clean removal of an existing installation, including its IIS sites and the configuration database.
