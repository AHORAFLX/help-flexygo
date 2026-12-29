# TeamCity

Flexygo products are built in TeamCity from a common template, **Template flexygo products core**. Each product creates its build configuration from it and only fills in its parameters: the steps, the artifacts and the version number come from the template.

For the general idea of the pipeline, valid in any tool, see the [overview](1Overview.md).

---

## Creating a product's configuration

1. In TeamCity, inside the products project, create a new **Build Configuration** from the **Template flexygo products core** template.
2. Fill in its parameters under **Parameters**:

| Parameter | What it is | Example |
|---|---|---|
| `ProductName` | Prefix of the solution's projects, those of the [product template](../2ProductDevelopment/2Template.md): `<ProductName>.Frontend`, `.Backend`, `.Conf.Database`, `.Data.Database`, `.UnitTest` and `.InterfaceTest` | `MyProduct` |
| `ProductGitUrl` | Address of the product's repository | — |
| `ProductBranch` | Branch that is built | `develop` |
| `DEVEXPRESS_API` | Key of the DevExpress NuGet feed | — |
| `env.msbuild.debugrelease` | Build configuration | `release` |

!!! warning "Credentials"
    Keys and passwords (DevExpress's, the test databases' SQL Server one, the one to publish NuGets) go in parameters of type **Password**, so TeamCity masks them in the build logs. They are never written in a step's text.

<figure markdown="span">
  ![The Parameters page of a product created from the template](../docs_assets/images/CoreCICD/ci-cd/teamcity-parameters.png)
  <figcaption>The parameters inherited from the template, filled in for a product; the DevExpress key is masked</figcaption>
</figure>

The configuration uses the products' common VCS root with **clean checkout**, so every build starts from a clean copy.

---

## The steps

The template has 19 steps. They group like this:

<figure markdown="span">
  ![Steps 1 to 10 of the template](../docs_assets/images/CoreCICD/ci-cd/teamcity-build-steps-1.png)
  ![Steps 11 to 19 of the template](../docs_assets/images/CoreCICD/ci-cd/teamcity-build-steps-2.png)
  <figcaption>The template's 19 steps, with their type, what they run and when: the last one runs even if something failed before (step names in Spanish)</figcaption>
</figure>

### 1. Restore

| Step | What it does |
|---|---|
| Restore NuGet packages | `dotnet restore <ProductName>.sln` with four sources: nuget.org, DevExpress (with `%DEVEXPRESS_API%`) and Flexygo's two NuGet feeds, the stable and the beta one. |

### 2. Publish

| Step | What it does |
|---|---|
| Publish frontend | `dotnet publish` in Release to `publish\<ProductName>\<ProductName>.Frontend`, with `Version`, `FileVersion` and `InformationalVersion` (the build number and the commit). |
| Publish backend | The same, to `publish\<ProductName>\<ProductName>.Backend`. |
| Publish the product's unit tests | Publishes the `<ProductName>.UnitTest` project into the published Backend's folder. |

!!! warning "Node.js on the agent"
    The Frontend compiles TypeScript with `node`. If the agent does not have it, publishing the Frontend fails with `MSB6003`.

### 3. Databases

| Step | What it does |
|---|---|
| Build the CONFIG database | `dotnet build` of `<ProductName>.Conf.Database.sqlproj` in Release, with `/p:DacVersion=%build.number%`. |
| Publish the CONFIG database | Publishes the dacpac with `sqlpackage /Action:Publish` to a test database, `<ProductName>BD_IC`, on the test SQL Server: it creates it from scratch, with the dacpac version equal to the build number. If sqlpackage fails, the step fails. |
| Build the data database | The same with `<ProductName>.Data.Database.sqlproj`. |
| Publish the data database | The same, to the product's test database. |

So every build checks that both databases really build and publish, not only that the project compiles.

### 4. Start the application and test

| Step | What it does |
|---|---|
| Create the start file | Writes `publish\<ProductName>\run_windows.bat`, which starts the Frontend and the Backend with Kestrel. |
| Change the test config file | Keeps a clean copy of the published `conf\appsettings.json` files and gives them the test databases' connection strings, the local addresses (Frontend `http://localhost:7111`, Backend `http://localhost:7110/api/backend/`) and mail as configured. Starts the application and checks that it answers. |
| Run the unit tests | `dotnet test` of `Flexygo.UnitTest.dll`, the core's tests, from the published Backend's folder. |
| Run the product's unit tests | `dotnet test` of `<ProductName>.UnitTest.csproj`. |
| Run the interface tests | `dotnet test` of `<ProductName>.InterfaceTest.csproj`, against the running application. |
| Clean appsettings | Deletes the published `appsettings.local.json` files and puts back the clean `appsettings.json`: it undoes the "Change the test config file" step. |

The three test steps use the .NET 6 SDK.

### 5. Generate the NuGets

| Step | What it does |
|---|---|
| Generate the Frontend NuGet | `NuGet pack` of `<ProductName>.Frontend.nuspec`, with the version equal to the build number, to `publish/`, and publishes the package. |
| Generate the Backend and Library NuGets | The same with `<ProductName>.Backend.nuspec` and `<ProductName>.Library.nuspec`. |
| Generate the CONFIG database NuGet | The same with `<ProductName>.Conf.Database.nuspec`. |
| Generate the data database NuGet | The same with `<ProductName>.Data.Database.nuspec`. |

All five use NuGet.CommandLine 6.12.2.

### 6. Stop

| Step | What it does |
|---|---|
| Stop the application | Stops the Frontend and the Backend that were started. It **always** runs, also when an earlier step failed, so the application is not left running on the agent. |

The step names above describe each step; in TeamCity the template names them in Spanish, for example «Restaurar paquetes NuGet» or «Detener aplicación».

---

## Artifacts

The configuration collects:

- `publish\<ProductName>.v<build number>.zip`, the published product;
- `publish\DockerCompose<build number>.zip`, to deploy it with Docker;
- `<ProductName>.InterfaceTest\bin\Debug\net10.0\tracing` (`net9.0` with 10.0), the interface tests' traces, to see what happened when one fails.

They are downloaded from each build's **Artifacts** tab.

---

## Build number and trigger

- **Build number:** `1.0.%build.counter%.1`. It is the version of everything the build produces: the assemblies, the dacpacs and the NuGets.
- **Trigger:** VCS. Every push to the `ProductBranch` branch starts a build.

---

## Build features

| Feature | What it does |
|---|---|
| AssemblyInfo patcher | Sets the build number as the assemblies' version. |
| File content replacer on `**/*.sqlproj` | Sets `<DacVersion>` to the build number, so the dacpacs carry the same version as the rest. |
| Performance monitor | Records the agent's CPU, memory and disk use during the build. |

---

## What the agent needs

- The **.NET 10 SDK** (with 10.0, the .NET 9 one), to build and publish, and the **.NET 6 SDK**, for the test steps.
- **Node.js**, for the Frontend's TypeScript.
- **sqlpackage**, to publish the databases.
- A **SQL Server** where the test databases are created.
- **NuGet.CommandLine 6.12.2**, to generate the NuGets.

---

## Generating a product's template

If your product is the base others build theirs on, like a distributor's, you can offer them your own [product template](../2ProductDevelopment/2Template.md), just as Flexygo offers `Flexygo.Product.Template`. In TeamCity it is generated by a second build configuration, which runs when the product's build finishes.

The build produces **a single NuGet package**, `<TemplateIdentity>.<version>.nupkg`, with the two `dotnet new` templates:

- the **product** one, to create a new product on top of yours;
- the **addon** one, to create an addon for that product.

This guide describes the complete configuration so you can create it by hand in your TeamCity. There is nothing to import.

### Before you start

- **Access to the `flexygo-core-template` repository**, which holds the two templates, with read permission from your TeamCity. If you don't have it, ask Flexygo.
- An **SSH key uploaded to the TeamCity project** (or the authentication method your Git server uses) with read access to that repository.
- The **product's build**, the one in the previous section, which generates its NuGets. The template is versioned with it.
- An agent with **PowerShell** and the **.NET SDK**.
- Optional: your own **NuGet feed** and its key, to publish the template.

### 1. The VCS root

Create a **Git** VCS root in the project with these values:

| Field | Value |
|---|---|
| **VCS root name** | `flexygo-core-template (%CoreTemplateBranch%)` |
| **Fetch URL** | `%CoreTemplateGitUrl%` |
| **Default branch** | `refs/heads/%CoreTemplateBranch%` |
| **Branch specification** | `+:refs/heads/%CoreTemplateBranch%` |
| **Authentication method** | **Uploaded Key**, with your SSH key |
| **Username** | `git` |
| **Ignore known hosts database** | Enabled |
| **Submodules** | **Checkout submodules** |
| **Clean policy** / **Clean files policy** | **On branch change** / **All untracked files** |

The address and the branch are parameters (`%CoreTemplateGitUrl%` and `%CoreTemplateBranch%`), defined in the build configuration of the next section.

### 2. The build configuration

Create a **template** (**Create template**) in the project, so you can reuse it for every product. If you will only ever generate one product template, it can be a build configuration directly. You can call it **Template flexygo product template**.

- In **Version Control Settings**, attach the VCS root from the previous section.
- In **Parameters**, define these parameters:

| Parameter | What it is | Example |
|---|---|---|
| `ProductBuildNumber` | Version of the product the template and its package point to. It is filled with the build number of the product's build ([see below](#3-the-dependency-and-the-trigger)). | `%dep.<product build id>.build.number%` |
| `TemplateIdentity` | Identity of the template and id of the NuGet package. **Must end in `.Product.Template`.** | `MyProduct.Product.Template` |
| `TemplateDisplayName` | Name of the template. **Must end in `Product`.** | `MyProduct Product` |
| `TemplateShortName` | `dotnet new` short name, in lower case. **Must end in `product`.** | `myproductproduct` |
| `ProductLevelNumber` | Level of the product: [see the rule](#4-the-product-level). | `2` |
| `ParentLibraryPackage` | `Library` package of the product the one created with the template is born from. | `MyParentProduct.Library` |
| `ParentBackendPackage` | Its `Backend` package. | `MyParentProduct.Backend` |
| `ParentFrontendPackage` | Its `Frontend` package. | `MyParentProduct.Frontend` |
| `ParentConfDatabasePackage` | Its `Conf.Database` package. | `MyParentProduct.Conf.Database` |
| `ParentDataDatabasePackage` | Its `Data.Database` package. **Empty** if the parent product has no data database: the template drops that reference. | `MyParentProduct.Data.Database` |
| `CoreTemplateGitUrl` | Address of the `flexygo-core-template` repository. | `git@<your-git-server>:<path>/flexygo-core-template.git` |
| `CoreTemplateBranch` | `flexygo-core-template` branch to use: `master` for the stable one, `develop` for the development one. | `master` |
| `NuGetFeed` | Feed the template is published to. | `https://<your-feed>/v3/index.json` |
| `NuGetApiKey` | Key of the feed. **When empty, the template is not published** ([see when](#5-publishing-only-with-a-key)). | — |

`TemplateIdentity`, `TemplateDisplayName` and `TemplateShortName` must end like that because the script derives the addon template's from them (`.Addon.Template`, `Addon` and `addon`). If they don't, the addon template keeps the same values as the product one.

The type of each parameter, under **Edit parameter**:

| Parameters | Type | Display | Validation |
|---|---|---|---|
| `ProductBuildNumber`, `TemplateIdentity`, `TemplateDisplayName`, `TemplateShortName`, `ParentLibraryPackage`, `ParentBackendPackage`, `ParentFrontendPackage`, `ParentConfDatabasePackage` | **Text** | **Prompt**: TeamCity asks for them when you create the configuration from the template | **Not empty** |
| `ProductLevelNumber` | **Text** | **Normal** | **Regex** `^[0-9]+$` |
| `ParentDataDatabasePackage` | **Text** | **Normal** | None |
| `CoreTemplateGitUrl`, `CoreTemplateBranch`, `NuGetFeed` | **Text** | **Normal** | **Not empty** |
| `NuGetApiKey` | **Password** | **Normal** | None |

!!! warning "The feed key"
    `NuGetApiKey` is of type **Password**, so TeamCity masks it in the logs. Never write it in a step's text.

#### The steps

There are three, in this order.

| Step | Type | What it does |
|---|---|---|
| **1. Change version and packages** | **PowerShell** | Replaces the version and the parent packages in the template sources, and names the product and addon templates. |
| **2. Pack the template NuGet** | **.NET** | `dotnet pack` of the `dotnet-template` folder: generates the package with both templates. |
| **3. Publish the template NuGet** | **PowerShell** | Publishes the package to `%NuGetFeed%`, only if `NuGetApiKey` has a value. |

**Step 1.** Set it up like this:

- **Script execution mode**: **Execute .ps1 from external file**.
- **Script**: **Source code**, with the script below.
- Tick **Add -NoProfile argument**.

??? example "Step 1 script"

    ```powershell
    $version         = "%ProductBuildNumber%"      # version of the product the template belongs to
    $parentLib       = "%ParentLibraryPackage%"
    $parentBack      = "%ParentBackendPackage%"
    $parentFront     = "%ParentFrontendPackage%"
    $parentConfDb    = "%ParentConfDatabasePackage%"
    $parentDataDb    = "%ParentDataDatabasePackage%"
    $templateId      = "%TemplateIdentity%"
    $templateName    = "%TemplateDisplayName%"
    $templateShort   = "%TemplateShortName%"
    $productLevel    = "%ProductLevelNumber%"      # 1 if born from Flexygo, 2 if born from CRM, 3 if born from a child of CRM

    # --- Empty parent data package (or a parameter TeamCity did not replace) = the product has no parent data database ---
    if ([string]::IsNullOrWhiteSpace($parentDataDb)) {
        $parentDataDb = ''
    }

    # --- No parent data database: remove everything about the parent BEFORE the tokens are replaced ---
    if ([string]::IsNullOrWhiteSpace($parentDataDb)) {

        # sqlproj: remove the <ItemGroup> with the reference to the parent package and the <FlexygoParentDatabasePackage> line
        Get-ChildItem -Recurse -Filter "*.sqlproj" | Where-Object { $_.Name -like "*Data.Database*" } | ForEach-Object {
            (Get-Content $_.FullName -Raw) `
                -replace '(?s)\s*<ItemGroup>\s*<PackageReference Include="PARENT_DATADATABASE_PACKAGE"[^/]*/>\s*</ItemGroup>', '' `
                -replace '(?m)[ \t]*<FlexygoParentDatabasePackage>.*?</FlexygoParentDatabasePackage>[ \t]*\r?\n', '' |
            Set-Content $_.FullName -Encoding UTF8
        }

        # nuspec: remove the whole <dependencies> block
        Get-ChildItem -Recurse -Include "*.nuspec.RENAME_ME","*.nuspec" | Where-Object { $_.Name -like "*Data.Database*" } | ForEach-Object {
            (Get-Content $_.FullName -Raw) `
                -replace '(?s)\s*<dependencies>.*?</dependencies>', '' |
            Set-Content $_.FullName -Encoding UTF8
        }
    }

    # --- Token replacement: version and parent packages ---
    Get-ChildItem -Recurse -Include "*.csproj","*.sqlproj" | ForEach-Object {
        (Get-Content $_.FullName -Raw) `
            -replace 'Version="\*"',                "Version=`"$version`"" `
            -replace 'PARENT_LIBRARY_PACKAGE',       $parentLib `
            -replace 'PARENT_BACKEND_PACKAGE',       $parentBack `
            -replace 'PARENT_FRONTEND_PACKAGE',      $parentFront `
            -replace 'PARENT_DATADATABASE_PACKAGE',  $parentDataDb `
            -replace 'PARENT_CONFDATABASE_PACKAGE',  $parentConfDb |
        Set-Content $_.FullName -Encoding UTF8
    }

    $initFile = Get-ChildItem -Recurse -Filter "init.ps1" | Select-Object -First 1
    if ($initFile) {
        (Get-Content $initFile.FullName -Raw) `
            -replace 'PARENT_BACKEND_PACKAGE',   $parentBack `
            -replace 'PARENT_FRONTEND_PACKAGE',  $parentFront |
        Set-Content $initFile.FullName -Encoding UTF8
    }

    Get-ChildItem -Recurse -Include "*.nuspec.RENAME_ME","*.nuspec" | ForEach-Object {
        (Get-Content $_.FullName -Raw) `
            -replace 'version="\*"',                 "version=`"$version`"" `
            -replace 'PARENT_LIBRARY_PACKAGE',        $parentLib `
            -replace 'PARENT_BACKEND_PACKAGE',        $parentBack `
            -replace 'PARENT_FRONTEND_PACKAGE',       $parentFront `
            -replace 'PARENT_DATADATABASE_PACKAGE',   $parentDataDb `
            -replace 'PARENT_CONFDATABASE_PACKAGE',   $parentConfDb |
        Set-Content $_.FullName -Encoding UTF8
    }

    # --- The repository holds two templates: product (sourceName ProductName.1) and addon (sourceName AddonName).
    #     The addon values are derived from the product ones: .Product.Template -> .Addon.Template,
    #     a trailing "Product" -> "Addon" and a trailing "product" -> "addon". ---
    $addonId    = $templateId    -replace '\.Product\.Template$', '.Addon.Template'
    $addonName  = $templateName  -replace '\s*Product\s*$',       ' Addon'
    $addonShort = $templateShort -replace 'product$',             'addon'

    $foundProduct = $false
    Get-ChildItem -Recurse -Filter "template.json" | ForEach-Object {
        $raw     = Get-Content $_.FullName -Raw
        $isAddon = $raw -match '"sourceName"\s*:\s*"AddonName'

        $id    = if ($isAddon) { $addonId }    else { $templateId }
        $nm    = if ($isAddon) { $addonName }  else { $templateName }
        $short = if ($isAddon) { $addonShort } else { $templateShort }
        if (-not $isAddon) { $foundProduct = $true }

        Write-Host ("Template {0}: {1} / {2}" -f $(if($isAddon){"addon"}else{"product"}), $short, $id)

        $raw `
            -replace '"identity"\s*:\s*"[^"]*"',   "`"identity`": `"$id`"" `
            -replace '"name"\s*:\s*"[^"]*"',       "`"name`": `"$nm`"" `
            -replace '"shortName"\s*:\s*"[^"]*"',  "`"shortName`": `"$short`"" |
        Set-Content $_.FullName -Encoding UTF8
    }

    if (-not $foundProduct) { throw "The product template was not found (sourceName ProductName.1)." }

    # Product level in the Conf.Database pre and post deployment scripts.
    Get-ChildItem -Recurse -Include "Script.PreDeployment.sql","Script.PostDeployment.sql" | ForEach-Object {
        (Get-Content $_.FullName -Raw) `
            -replace 'PRODUCT_LEVEL_NUMBER',  $productLevel |
        Set-Content $_.FullName -Encoding UTF8
    }
    ```

What the script does, in parts:

- Reads the parameters and, if `ParentDataDatabasePackage` is empty, removes from the `Data.Database` `.sqlproj` and `.nuspec` everything that references the parent.
- Replaces, in the `.csproj`, `.sqlproj`, `.nuspec` and `init.ps1` files, the version (`Version="*"`) and the `PARENT_..._PACKAGE` markers with the parent packages.
- Writes `identity`, `name` and `shortName` into each template's `template.json`. It tells the product one from the addon one by its `sourceName`, and derives the addon values from the product ones.
- Fails if it doesn't find the product template.
- Writes the product level into the pre and post deployment scripts of the `Conf.Database`.

**Step 2.** Set it up like this:

| Field | Value |
|---|---|
| **Command** | `pack` |
| **Working directory** | `%teamcity.build.checkoutDir%\dotnet-template` |
| **Arguments** | `-p:Version=%ProductBuildNumber% -p:PackageId=%TemplateIdentity%` |
| **Output directory** | `%teamcity.build.checkoutDir%` |

It generates `<TemplateIdentity>.<ProductBuildNumber>.nupkg` in the checkout folder.

**Step 3.** It is another **PowerShell** step, set up like the first one, with this script:

??? example "Step 3 script"

    ```powershell
    $key = "%NuGetApiKey%"
    $pkg = Join-Path "%teamcity.build.checkoutDir%" "%TemplateIdentity%.%ProductBuildNumber%.nupkg"
    if (-not (Test-Path $pkg)) { throw "Package not found: $pkg" }
    if ([string]::IsNullOrWhiteSpace($key)) {
        Write-Host "NuGetApiKey is empty: the package stays as an artifact and is not published."
        exit 0
    }
    dotnet nuget push $pkg --source "%NuGetFeed%" --api-key $key --timeout 1800 --skip-duplicate
    if ($LASTEXITCODE -ne 0) { throw "dotnet nuget push failed ($LASTEXITCODE)" }
    ```

#### General settings

| Setting | Value |
|---|---|
| **Artifact paths** | `%TemplateIdentity%.%ProductBuildNumber%.nupkg` |
| **Build number format** | `%ProductBuildNumber% (%build.counter%)` |
| **Clean all files in the checkout directory before the build** | Enabled |
| **Build features** | **Performance monitor** |

The package stays as an artifact of every build, whether it is published or not.

### 3. The dependency and the trigger

The template doesn't include them, because they depend on each product's build. Add them by hand in the configuration you create from it:

1. In **Dependencies**, add a **snapshot dependency** on the product's build, the one that generates its NuGets.
2. In **Parameters**, set `ProductBuildNumber` to `%dep.<id>.build.number%`, where `<id>` is the **Build configuration ID** of the product's build (in its **General Settings**). The parameter doesn't resolve until the dependency exists.
3. In **Triggers**, add a **Finish Build Trigger** on the product's build, with **Trigger after successful build only** enabled. Every version of the product then generates its template.

Also fill in the rest of the parameters of the table above.

The template's version is the product's: if the product's build number is `1.0.12.1`, the package is `<TemplateIdentity>.1.0.12.1.nupkg`.

### 4. The product level

`ProductLevelNumber` is the product's level, according to what it is born from:

| Level | The product is born from… |
|---|---|
| `1` | Flexygo |
| `2` | CRM |
| `3` | A child of CRM |

The script writes that number into the pre and post deployment scripts of the configuration database (`Script.PreDeployment.sql` and `Script.PostDeployment.sql`), where the `PRODUCT_LEVEL_NUMBER` marker is. The `Parent...` packages are those of the product it is born from.

### 5. Publishing only with a key

Step 3 publishes the template **only if `NuGetApiKey` has a value**:

- **With a key**: it runs `dotnet nuget push` to `%NuGetFeed%`. If that version is already in the feed it is not an error (`--skip-duplicate`). If the push fails, the build fails.
- **Without a key**: the build finishes fine, leaves the `.nupkg` as an artifact and writes in the log that it is not published.

This way you can try the build without touching the feed, and download the package from the **Artifacts** tab.

### 6. Using the template

Whoever wants to create a product on top of yours installs the template from your feed, with the identity you set in `TemplateIdentity`:

```bash
dotnet new install MyProduct.Product.Template --nuget-source https://<your-feed>/v3/index.json --force
```

And creates the product with its short name:

```bash
dotnet new myproductproduct --name MyNewProduct --output "C:\Projects\MyNewProduct" --allow-scripts yes
```

To create an addon for that product, run the short name of the addon template, which is the product one with `addon` at the end, **from the folder that contains the product's `.sln`**:

```bash
dotnet new myproductaddon --name Invoicing --allow-scripts yes
```

To try the package without publishing it, install it from the downloaded artifact:

```bash
dotnet new install .\MyProduct.Product.Template.1.0.12.1.nupkg
```

To remove it: `dotnet new uninstall MyProduct.Product.Template`. The rest works as with Flexygo's template: [Template](../2ProductDevelopment/2Template.md).

!!! tip "If something goes wrong"
    - **The addon template has the same name as the product one**: `TemplateIdentity`, `TemplateDisplayName` or `TemplateShortName` don't end as stated.
    - **Step 1 fails with "The product template was not found"**: the `CoreTemplateBranch` branch doesn't contain the product template (the one with `sourceName` `ProductName.1`).
    - **Step 3 fails with "Package not found"**: step 2 didn't leave the `.nupkg` with that name in the checkout folder.
