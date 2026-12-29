# Product Management

## Installing and using Flexygo Product Tools

**Flexygo Product Tools** is a set of utilities that let you manage and maintain your Flexygo products easily. With them you can generate your own custom NuGet packages, package your product's addons, update your solution to new versions, and automatically sync resources and configuration.

!!! tip "CLI is optional"
    Using the command-line tool is optional. The same operations are available from the **Flexygo Installer**, the **Visual Studio 2022 extension** ([see more](./5IDEExtensions.md)), and the **Flexygo Developer Tools extension for VS Code** ([see more](./5IDEExtensions.md)), without needing to use the terminal.


!!! warning "Important"
    Do not update the solution's projects manually, since the updater performs additional actions that are necessary for the system to work correctly.

## 1. Installing the tool

The tools are distributed as a **.NET Global Tool** and are installed by running the following command in a terminal:

```bash
dotnet tool install --global Flexygo.Tools.Product
```

This makes the ```flexygo-product``` command globally available on your system.

> **Note:**  
> If you need parameter autocompletion support in the console, you can also install:
>
> ```bash
> dotnet tool install --global dotnet-suggest
> ```

## 2. Basic usage

The main command is ```flexygo-product```, which has three subcommands: ```nuget```, ```update```, and ```addon```.

### a) Generate a custom NuGet

Lets you generate your solution's NuGet packages.

```bash
flexygo-product nuget -s "PATH_TO_YOUR_SOLUTION" -v VERSION [-c CONFIGURATION] [--include-addons]
```

- ```-s```: Path to the solution (**required**)
- ```-v```: Version to generate for the NuGet (**required**)
- ```-c```: Configuration (```Release``` or ```Debug```, defaults to ```Release```)
- ```--include-addons```: Also packages the solution's addons (**optional**, see [Packaging addons](#c-packaging-addons))

### b) Update your Flexygo product

Updates your Flexygo solution to the latest version (or to a specific version if you provide one).

```bash
flexygo-product update -s "PATH_TO_YOUR_SOLUTION" [-v VERSION] [-n NAMESPACE]
```

- ```-s```: Path to the solution (**required**)
- ```-v```: Version to update to (**optional**; if not specified, it updates to the latest available)
- ```-n```: Namespace of the product whose NuGets to update, e.g. ```Flexygo``` or ```flxSAT``` (**optional**; see [Non-Flexygo products](#non-flexygo-products))

!!! warning "Does your product come from 1.2 or earlier?"
    Before moving to 1.3 or any later version, follow the [guide to migrate to 1.3](4Migration131.md). It comes with a script that changes the project structure; if you skip it, the product does not compile after updating. If you already did it at the time, you do not have to repeat it.

!!! warning "Moving to 10.1 needs the .NET 10 SDK"
    Install it on the machine where you run `update` and on the build server. If a `global.json` in the solution folder, or in one above it, pins version 9, `update` fails: see [how to tell and how to change it](../1Deployment/3Updater/Net10Runtime.md#sdk-10).

This automatically does the following:

- Searches for the solution's ```Frontend```, ```Backend```, ```Processes```, and ```Conf.Database``` projects.
- Checks and updates the ```{Product}.Frontend```, ```{Product}.Backend```, ```{Product}.Library```, and ```{Product}.Conf.Database``` NuGet packages to the requested version or the latest available.
- Replaces the ```conf/appsettings.json``` and ```conf/appsettings.Development.json``` files of the Frontend and Backend with those from the updated NuGet.
- Pins the exact version of the parent package in your product's ```.nuspec``` and, if it exists, in the ```Directory.Packages.props```.

!!! warning "What's kept from your ```appsettings``` and what isn't"
    In the **Backend**, the ```appsettings``` are **replaced** with those from the NuGet, and afterwards only three of your own sections are restored: ```DatabaseNuget```, ```ConnectionStrings```, and ```MailSettings```. Any other custom key you added to those files **is lost**.

    In the **Frontend** they are overwritten directly, with nothing preserved.

    If you have your own configuration, keep it outside those files or make a copy before updating.

!!! tip "Version channel (prereleases)"
    If the version you have installed is a prerelease — it contains a hyphen, like ```1.5.0-beta.9``` —, the "latest version" search automatically includes prereleases and you stay on your channel. If you're on a stable version, only stable versions are considered.

If your solution has addons, ```update``` also updates the ```{Product}.Library``` package consumed by each addon's ```Processes```, and if the addon's ```.nuspec``` declares that dependency, it syncs its pinned version.

#### When it ends: what you have to check { #update-result }

When it ends, the tool shows a summary. Read **Check before publishing**: these are the [notices](../1Deployment/3Updater/VersionManagement.md#inherited-notices) from Flexygo and from every product yours is built on, with the link to their guide. You may have to adapt your code.

<figure markdown="span">
  ![Summary of flexygo-product update with three Flexygo notices and their guides](../docs_assets/images/CoreProductDevelopment/update-notices-es.png)
  <figcaption>Notices at the end, with the tool in Spanish. The picture is from a preview of 10.1.</figcaption>
</figure>

- **The text of the notices is not translated**: it is shown as each product's publisher wrote it.
- **Did you close the window?** Run the same command again: it shows the notices since the version of your last commit.
- **If it says they could not be checked**, your machine could not reach the package source. Check the connection and run the command again, or see [what to check for your version](../1Deployment/3Updater/VersionManagement.md#no-notices).
- **If there is no summary**, your tool is an old one. Update it with `dotnet tool update --global Flexygo.Tools.Product`.

#### Going back to the previous version { #go-back }

The tool **does not go down to an earlier version**: if you ask for one earlier than yours, it stops and changes nothing, because the database does not go back. Get ready **before** updating:

1. **Commit** all your work.
2. **Back up** the databases.

To go back, restore both: the commit from before the update and the database backup.

#### Non-Flexygo products

By default the tool **detects the product's namespace on its own**, by reading the ```PackageReference``` of your solution's ```*.Frontend.csproj``` files. You only need ```-n``` if detection fails because it finds none or finds several different ones. To see the officially supported namespaces:

```bash
flexygo-product products
```

### Tell the people who use your product { #dep-notice }

When a version of your product **removes something or needs code to be adapted**, the people who use it have to know before they update.

**Notices are inherited**: whoever updates your product sees yours, those of every product it is built on, and Flexygo's. You do not have to repeat Flexygo's, such as .NET 10 or jQuery 3. **Tell them about yours**, because only you can.

!!! note "Write it in the language of the people who will read it"
    The text is not translated: it is shown just as you publish it.

There are two ways, depending on how you publish your product:

- **If your notes are generated from the commits**, make the change in a commit that starts with `DEP:`. The subject says what the people who use it have to do, and the body has the link to your guide:

    ```
    DEP: Move your visit reports to the new panel before updating

    - The old visit report is removed in this version
    - Guide: https://example.com/visit-report
    ```

    Do not write just "The visit report is removed": that would be the notice, and it does not say what to do.

- **If you write the notes by hand**, add a `Deprecated:` block to `<releaseNotes>` in the `.nuspec` files of the Frontend and the Backend. A blank line separates it from the rest, with one point per line:

    ```xml
    <releaseNotes>
    New features:
    - Your new feature

    Deprecated:
    - Move your visit reports to the new panel before updating. Guide: https://example.com/visit-report
    </releaseNotes>
    ```

Before you publish it for everyone, update a test environment and check that the point appears in the [removed items](../1Deployment/3Updater/VersionManagement.md#removed-items).

### c) Packaging addons

An **addon** is an extension that is installed on top of an already-deployed Flexygo product. It's distributed as its own NuGet and has **its own version cycle**, independent from the product's. A product can have several addons.

They're created with the template, by running the command **from the folder that contains the product's ```.sln```**:

```bash
dotnet new flexygoaddon --name Facturacion --allow-scripts yes
```

Each addon lives in its own folder with a ```config/module.json``` and a single ```.nuspec``` at its root. Those two files are what the tool uses to detect it, so **the addon's name is free** and doesn't have to be derived from the product's name.

```bash
flexygo-product addon -s "PATH_TO_YOUR_SOLUTION" [-a NAME] [-v VERSION] [-c CONFIGURATION]
```

- ```-s```: Path to the solution (**required**)
- ```-a```: Name of the addon to package (**optional**, repeatable; if not specified, all detected addons are packaged)
- ```-v```: Addon version (**optional**; if not specified, the one already declared in its ```.nuspec``` is used)
- ```-c```: Configuration (```Release``` or ```Debug```, defaults to ```Release```)

Examples:

```bash
# All addons, each with the version from its own .nuspec
flexygo-product addon -s "C:\Proyectos\CRMCore"

# Just one
flexygo-product addon -s "C:\Proyectos\CRMCore" -a Facturacion

# Several specific addons
flexygo-product addon -s "C:\Proyectos\CRMCore" -a Facturacion -a Portal

# Bump an addon's version and package it
flexygo-product addon -s "C:\Proyectos\CRMCore" -a Facturacion -v 2.0.0.5
```

When you specify ```-v```, the version **is written into the addon's ```.nuspec```** and stays there for subsequent runs, so remember to commit that change. Since each addon has its own cycle, ```-v``` is only accepted when you've selected **a single addon** with ```-a```; to bump several, run the command once per addon.

!!! warning "Order matters"
    The ```nuget``` subcommand **clears the ```publish\nuget``` folder** before generating. If you're going to generate the product and addons separately, always run ```nuget``` **before** ```addon```, or you'll lose the addon packages already generated.

!!! tip "Product and addons in a single pass"
    For the release flow, ```flexygo-product nuget -s "PATH" -v 1.2.3 --include-addons``` generates the product's packages and then those of all the addons. Addons **never inherit** the version specified in ```-v```: each is packaged with the one from its own ```.nuspec```. To change it, use the ```addon``` subcommand with ```-v```.

If an addon fails to build or package, **the rest are not aborted**: the other addons and the product's packages are still generated, the failed ones are listed in the final summary, and the command exits with code ```3```.

!!! note "Database projects are always built in Release"
    The ```.nuspec``` generated by the addon template takes the ```.dacpac``` files from ```bin\Release```. That's why its database projects are built in ```Release``` even if you specify ```-c Debug``` — otherwise, an outdated ```.dacpac``` would be packaged or packaging would fail. The ```-c``` option does apply to the addon's ```Processes``` project.

## 3. Available options

You can see all the options at any time with:

```bash
flexygo-product --help
```

And the specific help for each subcommand, which documents its behavior in detail:

```bash
flexygo-product update --help
flexygo-product nuget  --help
flexygo-product addon  --help
```

### Exit codes

Useful if you integrate the tool into a CI *pipeline*:

| Command | Code | Meaning |
|---------|--------|-------------|
| ```update``` | ```0``` | Everything OK |
| ```update``` | ```1``` | Error; the command aborts on the first failure |
| ```nuget``` | ```0``` | Everything OK |
| ```nuget``` | ```2``` | Error generating the product's packages |
| ```nuget``` | ```3``` | The product was generated, but some addon failed |
| ```addon``` | ```0``` | Everything OK |
| ```addon``` | ```3``` | At least one addon failed |

## 4. Important notes

- It's advisable to back up your solution before updating packages and resources, especially if you have manual modifications in the ```wwwroot``` folders.
- After updating, review the ```appsettings``` file in case you want to adjust any new setting.

---

!!! tip "NuGet naming convention"
    For the installer to correctly detect your product's packages they must follow the standard naming convention. See the [NuGet naming convention](./2Template.md#nuget-naming-convention) section in the product creation guide. For installations to update with your packages, also set [your product's namespace and feed](./2Template.md#your-products-namespace-and-feed) (`AutoUpdatePackageNamespace` and `AutoUpdateURL`).
