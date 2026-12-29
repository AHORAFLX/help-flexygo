# Installer: Deployment Mode

The **Deployment** mode of the Flexygo installer lets you configure the environment for production or pre-production.

!!! tip "Docker in production"
    For production environments with Docker, we recommend using the [Docker](../4Docker/index.md) guide with a manual `docker-compose`, which offers greater control over the configuration.

---

## 1. Product selection

When you open the installer you choose the product: Flexygo, CRM, SAT… The ones tagged **Coming soon** cannot be installed yet. With **Custom** (*Personalizado* on this first window) you install your own product.

<figure markdown="span">
  ![First window of the installer, with the available products](../../docs_assets/images/CoreDeployment/installer/product-selection-en.png)
  <figcaption>The first window: the product you are going to work with</figcaption>
</figure>

In **Custom**, enter the **Package namespace** and where the packages are: the address of a NuGet repository or a folder. If the repository asks for a user and password, tick the box. The names must follow the [Flexygo naming convention](../../2ProductDevelopment/2Template.md#nuget-naming-convention). Click **Search versions** to go on.

<figure markdown="span">
  ![Package namespace, NuGet repository and Search versions](../../docs_assets/images/CoreDeployment/installer/product-custom-en.png)
  <figcaption>The details of a custom product</figcaption>
</figure>

This video walks through the **Custom** mode step by step (in Spanish):

<div class="video-wrapper">
  <iframe src="https://www.youtube.com/embed/oiaUIqf9PLc" title="Instala tu propio producto Flexygo desde sus paquetes NuGet" frameborder="0" allowfullscreen></iframe>
</div>

---

## 2. Installation mode

In **Deployment**, choose the **version** in the list at the top right (the latest one is selected) and then how to install it:

<figure markdown="span">
  ![Deployment with the version and the three ways to install](../../docs_assets/images/CoreDeployment/installer/deploy-en.png)
  <figcaption>The version, at the top right, and the three ways to install</figcaption>
</figure>

!!! info "Before installing on IIS"
    IIS, the ASP.NET Core Hosting Bundle and SQL Server are installed from [Prepare machine](PrepareEnvironment.md), with the **IIS deploy** use.

=== "Basic"

    ## Basic installation

    Installs Frontend and Backend on the **same server and IIS site**. It is the option for almost every case.

    Type the **Project name**, choose a **Website** (or create one with **+**), the **Virtual directory** if you want one, and the **Physical directory** the application will be copied to. Click **Install**.

    <figure markdown="span">
      ![Project name, website, virtual directory and physical directory](../../docs_assets/images/CoreDeployment/installer/deploy-basic-en.png)
      <figcaption>The details of the basic installation</figcaption>
    </figure>

=== "Advanced"

    ## Advanced installation

    Installs **Frontend and Backend on different servers or sites**, or only one of them.

    1. Turn on **Frontend**, **Backend** or both, and go on with the button at the bottom.

        <figure markdown="span">
          ![Frontend and Backend turned on](../../docs_assets/images/CoreDeployment/installer/deploy-advanced-components-en.png)
          <figcaption>What is installed on this server</figcaption>
        </figure>

    2. Fill in the same details as in the basic installation for each one. The tag next to the title says which one you are setting up.

        <figure markdown="span">
          ![Advanced installation with the Frontend tag](../../docs_assets/images/CoreDeployment/installer/deploy-advanced-frontend-en.png)
          <figcaption>The Frontend details; the Backend ones are the same</figcaption>
        </figure>

=== "Docker"

    ## Installation with Docker

    Choose **Where will it be deployed?**:

    - **This computer (Docker Desktop)**: the installer starts the containers here. If Docker Desktop is not installed or is stopped, it offers to install or start it.
    - **Another server (Linux or Windows)**: the installer prepares `docker-compose.yml` and `.env`, and gives you the commands to copy them and start on the server. Docker is not needed on this computer.

    In **Database**, choose **In container** or **External** (a SQL Server you already have). With a container, Flexygo sets itself up on the first start: the installer asks you for the password the `admin` user will have. With an external one, you enter it in the wizard when you open the application.

    <figure markdown="span">
      ![Deploy with Docker on another server, with the project name, the database and the port](../../docs_assets/images/CoreDeployment/installer/docker-remote-en.png)
      <figcaption>Docker on another server. The server name is an example.</figcaption>
    </figure>

    !!! warning "The .env file holds passwords"
        Do not share it or commit it to git.

---

## 3. Progress and completion

On IIS you will see the steps: setting up the environment, downloading the files, installing the application and finishing. When it ends, opening the application takes you to the [configuration wizard](../2ConfigWizard/Configuration.md).

The installer lets the application read and write the IIS sections it needs. If IIS does not allow it, it tells you which command the administrator has to run; you also have it in [WebDAV and IIS permissions](../IisWebDav.md).
