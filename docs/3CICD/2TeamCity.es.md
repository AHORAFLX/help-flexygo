# TeamCity

Los productos Flexygo se compilan en TeamCity a partir de una plantilla común, **Template flexygo products core**. Cada producto crea su configuración de build desde ella y solo rellena sus parámetros: los pasos, los artefactos y el número de versión vienen de la plantilla.

Para la idea general del pipeline, válida en cualquier herramienta, consulta la [visión general](1Overview.md).

---

## Crear la configuración de un producto

1. En TeamCity, dentro del proyecto de productos, crea una **Build Configuration** nueva a partir de la plantilla **Template flexygo products core**.
2. Rellena sus parámetros en **Parameters**:

| Parámetro | Qué es | Ejemplo |
|---|---|---|
| `ProductName` | Prefijo de los proyectos de la solución, los de la [plantilla de producto](../2ProductDevelopment/2Template.md): `<ProductName>.Frontend`, `.Backend`, `.Conf.Database`, `.Data.Database`, `.UnitTest` e `.InterfaceTest` | `MiProducto` |
| `ProductGitUrl` | Dirección del repositorio del producto | — |
| `ProductBranch` | Rama que se compila | `develop` |
| `DEVEXPRESS_API` | Clave del feed NuGet de DevExpress | — |
| `env.msbuild.debugrelease` | Configuración de compilación | `release` |

!!! warning "Credenciales"
    Las claves y contraseñas (la de DevExpress, la del SQL Server de las bases de prueba, la de publicar NuGets) van en parámetros de tipo **Password**, para que TeamCity las enmascare en los logs. Nunca se escriben en el texto de un paso.

<figure markdown="span">
  ![La página Parameters de un producto creado desde la plantilla](../docs_assets/images/CoreCICD/ci-cd/teamcity-parameters.png)
  <figcaption>Los parámetros heredados de la plantilla, rellenados para un producto; la clave de DevExpress sale enmascarada</figcaption>
</figure>

La configuración usa la raíz VCS común de los productos con **clean checkout**, así que cada build parte de una copia limpia.

---

## Los pasos

La plantilla tiene 19 pasos. Se agrupan así:

<figure markdown="span">
  ![Los pasos 1 a 10 de la plantilla](../docs_assets/images/CoreCICD/ci-cd/teamcity-build-steps-1.png)
  ![Los pasos 11 a 19 de la plantilla](../docs_assets/images/CoreCICD/ci-cd/teamcity-build-steps-2.png)
  <figcaption>Los 19 pasos de la plantilla, con su tipo, lo que ejecutan y cuándo: el último se ejecuta aunque falle algo antes</figcaption>
</figure>

### 1. Restaurar

| Paso | Qué hace |
|---|---|
| Restaurar paquetes NuGet | `dotnet restore <ProductName>.sln` con cuatro orígenes: nuget.org, DevExpress (con `%DEVEXPRESS_API%`) y los dos feeds NuGet de Flexygo, el estable y el beta. |

### 2. Publicar

| Paso | Qué hace |
|---|---|
| Publicar frontend | `dotnet publish` en Release a `publish\<ProductName>\<ProductName>.Frontend`, con `Version`, `FileVersion` e `InformationalVersion` (el número de build y el commit). |
| Publicar backend | Lo mismo, a `publish\<ProductName>\<ProductName>.Backend`. |
| Publicar Unit Test Producto | Publica el proyecto `<ProductName>.UnitTest` en la carpeta del Backend publicado. |

!!! warning "Node.js en el agente"
    El Frontend compila TypeScript con `node`. Si el agente no lo tiene, la publicación del Frontend falla con `MSB6003`.

### 3. Bases de datos

| Paso | Qué hace |
|---|---|
| Compilar BBDD CONFIG | `dotnet build` de `<ProductName>.Conf.Database.sqlproj` en Release, con `/p:DacVersion=%build.number%`. |
| Publicar BBDD CONFIG | Publica el dacpac con `sqlpackage /Action:Publish` en una base de pruebas, `<ProductName>BD_IC`, del SQL Server de pruebas: la crea de cero, con la versión del dacpac igual al número de build. Si sqlpackage falla, el paso falla. |
| Compilar BBDD Datos | Lo mismo con `<ProductName>.Data.Database.sqlproj`. |
| Publicar BBDD Datos | Lo mismo, en la base de datos de pruebas del producto. |

Así cada build comprueba que las dos bases se compilan y se publican de verdad, no solo que el proyecto compila.

### 4. Arrancar la aplicación y probar

| Paso | Qué hace |
|---|---|
| Crear fichero de inicio | Escribe `publish\<ProductName>\run_windows.bat`, que arranca el Frontend y el Backend con Kestrel. |
| Cambiar test config file | Guarda una copia limpia de los `conf\appsettings.json` publicados y les pone las cadenas de conexión de las bases de pruebas, las direcciones locales (Frontend `http://localhost:7111`, Backend `http://localhost:7110/api/backend/`) y el correo como configurado. Arranca la aplicación y comprueba que responde. |
| Ejecutar test unitarios | `dotnet test` de `Flexygo.UnitTest.dll`, los tests del núcleo, desde la carpeta del Backend publicado. |
| Ejecutar Unit Test Producto | `dotnet test` de `<ProductName>.UnitTest.csproj`. |
| Ejecutar test interfaz | `dotnet test` de `<ProductName>.InterfaceTest.csproj`, contra la aplicación arrancada. |
| Limpiar appsettings | Borra los `appsettings.local.json` publicados y devuelve los `appsettings.json` limpios: deshace lo del paso «Cambiar test config file». |

Los tres pasos de test usan el SDK de .NET 6.

### 5. Generar los NuGets

| Paso | Qué hace |
|---|---|
| Generar NuGet Frontend | `NuGet pack` de `<ProductName>.Frontend.nuspec`, con la versión igual al número de build, a `publish/`, y publica el paquete. |
| Generar NuGet Backend y Library | Lo mismo con `<ProductName>.Backend.nuspec` y `<ProductName>.Library.nuspec`. |
| Generar NuGet BBDD CONFIG | Lo mismo con `<ProductName>.Conf.Database.nuspec`. |
| Generar NuGet BBDD Datos | Lo mismo con `<ProductName>.Data.Database.nuspec`. |

Los cinco usan NuGet.CommandLine 6.12.2.

### 6. Detener

| Paso | Qué hace |
|---|---|
| Detener aplicación | Para el Frontend y el Backend arrancados. Se ejecuta **siempre**, también si un paso anterior ha fallado, para no dejar la aplicación viva en el agente. |

---

## Artefactos

La configuración recoge:

- `publish\<ProductName>.v<número de build>.zip`, el producto publicado;
- `publish\DockerCompose<número de build>.zip`, para desplegarlo con Docker;
- `<ProductName>.InterfaceTest\bin\Debug\net10.0\tracing` (`net9.0` con la 10.0), las trazas de los tests de interfaz, para ver qué pasó cuando uno falla.

Se descargan desde la pestaña **Artifacts** de cada build.

---

## Número de build y disparador

- **Número de build:** `1.0.%build.counter%.1`. Es la versión de todo lo que sale de la build: los ensamblados, los dacpac y los NuGets.
- **Disparador:** VCS. Cada push a la rama `ProductBranch` lanza una build.

---

## Funciones de build

| Función | Qué hace |
|---|---|
| AssemblyInfo patcher | Pone el número de build como versión de los ensamblados. |
| Reemplazo de contenido en `**/*.sqlproj` | Pone `<DacVersion>` igual al número de build, para que los dacpac lleven la misma versión que el resto. |
| Performance monitor | Registra el uso de CPU, memoria y disco del agente durante la build. |

---

## Lo que necesita el agente

- **SDK de .NET 10** (con la 10.0, el de .NET 9), para compilar y publicar, y **SDK de .NET 6**, para los pasos de test.
- **Node.js**, para el TypeScript del Frontend.
- **sqlpackage**, para publicar las bases de datos.
- Un **SQL Server** donde crear las bases de prueba.
- **NuGet.CommandLine 6.12.2**, para generar los NuGets.

---

## Generar la plantilla de un producto

Si tu producto sirve de base para que otros construyan los suyos, como el de un distribuidor, puedes ofrecerles una [plantilla de producto](../2ProductDevelopment/2Template.md) propia, igual que Flexygo ofrece `Flexygo.Product.Template`. En TeamCity se genera con una segunda configuración de build, que se lanza cuando termina la build del producto.

La build produce **un único paquete NuGet**, `<TemplateIdentity>.<versión>.nupkg`, con las dos plantillas de `dotnet new`:

- la de **producto**, para crear un producto nuevo sobre el tuyo;
- la de **addon**, para crear un addon de ese producto.

Esta guía describe la configuración completa para crearla a mano en tu TeamCity. No hace falta importar nada.

### Antes de empezar

- **Acceso al repositorio `flexygo-core-template`**, que contiene las dos plantillas, con permiso de lectura desde tu TeamCity. Si no lo tienes, pídelo a Flexygo.
- Una **clave SSH subida al proyecto** de TeamCity (o el método de autenticación que use tu servidor Git) con lectura sobre ese repositorio.
- La **build del producto**, la de la sección anterior, que genera sus NuGets. La plantilla se versiona con ella.
- Un agente con **PowerShell** y el **SDK de .NET**.
- Opcional: un **feed NuGet** tuyo y su clave, para publicar la plantilla.

### 1. La raíz VCS

Crea en el proyecto una raíz VCS de tipo **Git** con estos valores:

| Campo | Valor |
|---|---|
| **VCS root name** | `flexygo-core-template (%CoreTemplateBranch%)` |
| **Fetch URL** | `%CoreTemplateGitUrl%` |
| **Default branch** | `refs/heads/%CoreTemplateBranch%` |
| **Branch specification** | `+:refs/heads/%CoreTemplateBranch%` |
| **Authentication method** | **Uploaded Key**, con tu clave SSH |
| **Username** | `git` |
| **Ignore known hosts database** | Activado |
| **Submodules** | **Checkout submodules** |
| **Clean policy** / **Clean files policy** | **On branch change** / **All untracked files** |

La dirección y la rama van como parámetros (`%CoreTemplateGitUrl%` y `%CoreTemplateBranch%`) que se definen en la configuración del siguiente apartado.

### 2. La configuración de build

Crea una **plantilla** (**Create template**) en el proyecto, para poder reutilizarla en cada producto. Si solo vas a generar una plantilla de producto, puede ser directamente una build configuration. Le puedes llamar **Template flexygo product template**.

- En **Version Control Settings**, añade la raíz VCS del apartado anterior.
- En **Parameters**, define estos parámetros:

| Parámetro | Qué es | Ejemplo |
|---|---|---|
| `ProductBuildNumber` | Versión del producto a la que apuntan la plantilla y su paquete. Se rellena con el número de build de la build del producto ([más abajo](#3-la-dependencia-y-el-disparador)). | `%dep.<id de la build del producto>.build.number%` |
| `TemplateIdentity` | Identidad de la plantilla y id del paquete NuGet. **Debe acabar en `.Product.Template`.** | `MiProducto.Product.Template` |
| `TemplateDisplayName` | Nombre de la plantilla. **Debe acabar en `Product`.** | `MiProducto Product` |
| `TemplateShortName` | Nombre corto de `dotnet new`, en minúsculas. **Debe acabar en `product`.** | `miproductoproduct` |
| `ProductLevelNumber` | Nivel del producto: [ver la regla](#4-el-nivel-del-producto). | `2` |
| `ParentLibraryPackage` | Paquete `Library` del producto del que nace el que se crea con la plantilla. | `MiProductoPadre.Library` |
| `ParentBackendPackage` | Su paquete `Backend`. | `MiProductoPadre.Backend` |
| `ParentFrontendPackage` | Su paquete `Frontend`. | `MiProductoPadre.Frontend` |
| `ParentConfDatabasePackage` | Su paquete `Conf.Database`. | `MiProductoPadre.Conf.Database` |
| `ParentDataDatabasePackage` | Su paquete `Data.Database`. **Vacío** si el producto padre no tiene base de datos de datos: la plantilla quita esa referencia. | `MiProductoPadre.Data.Database` |
| `CoreTemplateGitUrl` | Dirección del repositorio `flexygo-core-template`. | `git@<tu-servidor-git>:<ruta>/flexygo-core-template.git` |
| `CoreTemplateBranch` | Rama de `flexygo-core-template` que se usa: `master` para la estable, `develop` para la de desarrollo. | `master` |
| `NuGetFeed` | Feed al que se publica la plantilla. | `https://<tu-feed>/v3/index.json` |
| `NuGetApiKey` | Clave del feed. **Vacía, la plantilla no se publica** ([ver cuándo](#5-publicar-solo-con-clave)). | — |

`TemplateIdentity`, `TemplateDisplayName` y `TemplateShortName` deben acabar así porque el script deriva de ellos los de la plantilla de addon (`.Addon.Template`, `Addon` y `addon`). Si no acaban así, la plantilla de addon se queda con los mismos valores que la de producto.

El tipo de cada parámetro, en **Edit parameter**:

| Parámetros | Tipo | Visualización | Validación |
|---|---|---|---|
| `ProductBuildNumber`, `TemplateIdentity`, `TemplateDisplayName`, `TemplateShortName`, `ParentLibraryPackage`, `ParentBackendPackage`, `ParentFrontendPackage`, `ParentConfDatabasePackage` | **Text** | **Prompt**: TeamCity los pide al crear la configuración desde la plantilla | **Not empty** |
| `ProductLevelNumber` | **Text** | **Normal** | **Regex** `^[0-9]+$` |
| `ParentDataDatabasePackage` | **Text** | **Normal** | Ninguna |
| `CoreTemplateGitUrl`, `CoreTemplateBranch`, `NuGetFeed` | **Text** | **Normal** | **Not empty** |
| `NuGetApiKey` | **Password** | **Normal** | Ninguna |

!!! warning "La clave del feed"
    `NuGetApiKey` es de tipo **Password**, para que TeamCity la enmascare en los logs. No la escribas nunca en el texto de un paso.

#### Los pasos

Son tres, en este orden.

| Paso | Tipo | Qué hace |
|---|---|---|
| **1. Cambiar versión y paquetes** | **PowerShell** | Sustituye en las fuentes de la plantilla la versión y los paquetes padre, y pone nombre a la plantilla de producto y a la de addon. |
| **2. Generar NuGet de plantilla** | **.NET** | `dotnet pack` de la carpeta `dotnet-template`: genera el paquete con las dos plantillas. |
| **3. Publicar NuGet de plantilla** | **PowerShell** | Publica el paquete en `%NuGetFeed%`, solo si `NuGetApiKey` tiene valor. |

**Paso 1.** Configúralo así:

- **Script execution mode**: **Execute .ps1 from external file**.
- **Script**: **Source code**, con el script de abajo.
- Marca **Add -NoProfile argument**.

??? example "Script del paso 1"

    ```powershell
    $version         = "%ProductBuildNumber%"      # versión del producto a la que pertenece la plantilla
    $parentLib       = "%ParentLibraryPackage%"
    $parentBack      = "%ParentBackendPackage%"
    $parentFront     = "%ParentFrontendPackage%"
    $parentConfDb    = "%ParentConfDatabasePackage%"
    $parentDataDb    = "%ParentDataDatabasePackage%"
    $templateId      = "%TemplateIdentity%"
    $templateName    = "%TemplateDisplayName%"
    $templateShort   = "%TemplateShortName%"
    $productLevel    = "%ProductLevelNumber%"      # 1 si nace de Flexygo, 2 si nace de CRM, 3 si nace de un hijo de CRM

    # --- Padre de datos vacío (o parámetro sin sustituir) = el producto no tiene padre de datos ---
    if ([string]::IsNullOrWhiteSpace($parentDataDb)) {
        $parentDataDb = ''
    }

    # --- Sin padre de datos: se quita todo lo del padre ANTES de sustituir los tokens ---
    if ([string]::IsNullOrWhiteSpace($parentDataDb)) {

        # sqlproj: quita el <ItemGroup> con la referencia al paquete padre y la línea <FlexygoParentDatabasePackage>
        Get-ChildItem -Recurse -Filter "*.sqlproj" | Where-Object { $_.Name -like "*Data.Database*" } | ForEach-Object {
            (Get-Content $_.FullName -Raw) `
                -replace '(?s)\s*<ItemGroup>\s*<PackageReference Include="PARENT_DATADATABASE_PACKAGE"[^/]*/>\s*</ItemGroup>', '' `
                -replace '(?m)[ \t]*<FlexygoParentDatabasePackage>.*?</FlexygoParentDatabasePackage>[ \t]*\r?\n', '' |
            Set-Content $_.FullName -Encoding UTF8
        }

        # nuspec: quita el bloque <dependencies> entero
        Get-ChildItem -Recurse -Include "*.nuspec.RENAME_ME","*.nuspec" | Where-Object { $_.Name -like "*Data.Database*" } | ForEach-Object {
            (Get-Content $_.FullName -Raw) `
                -replace '(?s)\s*<dependencies>.*?</dependencies>', '' |
            Set-Content $_.FullName -Encoding UTF8
        }
    }

    # --- Sustitución de tokens: versión y paquetes padre ---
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

    # --- La plantilla trae dos plantillas: producto (sourceName ProductName.1) y addon (sourceName AddonName).
    #     Los valores del addon se derivan de los del producto: .Product.Template -> .Addon.Template,
    #     "Product" final -> "Addon" y "product" final -> "addon". ---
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

        Write-Host ("Plantilla {0}: {1} / {2}" -f $(if($isAddon){"addon"}else{"producto"}), $short, $id)

        $raw `
            -replace '"identity"\s*:\s*"[^"]*"',   "`"identity`": `"$id`"" `
            -replace '"name"\s*:\s*"[^"]*"',       "`"name`": `"$nm`"" `
            -replace '"shortName"\s*:\s*"[^"]*"',  "`"shortName`": `"$short`"" |
        Set-Content $_.FullName -Encoding UTF8
    }

    if (-not $foundProduct) { throw "No se encontro la plantilla de producto (sourceName ProductName.1)." }

    # Nivel del producto en los scripts de pre y post despliegue de la Conf.Database.
    Get-ChildItem -Recurse -Include "Script.PreDeployment.sql","Script.PostDeployment.sql" | ForEach-Object {
        (Get-Content $_.FullName -Raw) `
            -replace 'PRODUCT_LEVEL_NUMBER',  $productLevel |
        Set-Content $_.FullName -Encoding UTF8
    }
    ```

Qué hace el script, por partes:

- Lee los parámetros y, si `ParentDataDatabasePackage` está vacío, quita del `.sqlproj` y del `.nuspec` de `Data.Database` todo lo que referencia al padre.
- Sustituye en los `.csproj`, `.sqlproj`, `.nuspec` y `init.ps1` la versión (`Version="*"`) y los marcadores `PARENT_..._PACKAGE` por los paquetes padre.
- Escribe `identity`, `name` y `shortName` en el `template.json` de cada plantilla. Distingue la de producto de la de addon por su `sourceName`, y deriva los valores del addon de los del producto.
- Falla si no encuentra la plantilla de producto.
- Escribe el nivel del producto en los scripts de pre y post despliegue de la `Conf.Database`.

**Paso 2.** Configúralo así:

| Campo | Valor |
|---|---|
| **Command** | `pack` |
| **Working directory** | `%teamcity.build.checkoutDir%\dotnet-template` |
| **Arguments** | `-p:Version=%ProductBuildNumber% -p:PackageId=%TemplateIdentity%` |
| **Output directory** | `%teamcity.build.checkoutDir%` |

Genera `<TemplateIdentity>.<ProductBuildNumber>.nupkg` en la carpeta de checkout.

**Paso 3.** Es otro paso **PowerShell**, con la misma configuración que el primero y este script:

??? example "Script del paso 3"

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

#### Ajustes generales

| Ajuste | Valor |
|---|---|
| **Artifact paths** | `%TemplateIdentity%.%ProductBuildNumber%.nupkg` |
| **Build number format** | `%ProductBuildNumber% (%build.counter%)` |
| **Clean all files in the checkout directory before the build** | Activado |
| **Build features** | **Performance monitor** |

El paquete queda como artefacto de cada build, se publique o no.

### 3. La dependencia y el disparador

La plantilla no los lleva, porque dependen de la build de cada producto. Añádelos a mano en la configuración que crees desde ella:

1. En **Dependencies**, añade una **snapshot dependency** a la build del producto, la que genera sus NuGets.
2. En **Parameters**, pon `ProductBuildNumber` a `%dep.<id>.build.number%`, donde `<id>` es el **Build configuration ID** de la build del producto (en sus **General Settings**). El parámetro no se resuelve hasta que existe la dependencia.
3. En **Triggers**, añade un **Finish Build Trigger** sobre la build del producto, con **Trigger after successful build only** activado. Cada versión del producto genera así su plantilla.

Rellena además el resto de parámetros de la tabla anterior.

La versión de la plantilla es la del producto: si el número de la build del producto es `1.0.12.1`, el paquete es `<TemplateIdentity>.1.0.12.1.nupkg`.

### 4. El nivel del producto

`ProductLevelNumber` es el nivel del producto según de dónde nace:

| Nivel | El producto nace de… |
|---|---|
| `1` | Flexygo |
| `2` | CRM |
| `3` | Un hijo de CRM |

El script escribe ese número en los scripts de pre y post despliegue de la base de datos de configuración (`Script.PreDeployment.sql` y `Script.PostDeployment.sql`), donde está el marcador `PRODUCT_LEVEL_NUMBER`. Los paquetes `Parent...` son los del producto del que nace.

### 5. Publicar solo con clave

El paso 3 publica la plantilla **únicamente si `NuGetApiKey` tiene valor**:

- **Con clave**: hace `dotnet nuget push` a `%NuGetFeed%`. Si esa versión ya está en el feed no es un error (`--skip-duplicate`). Si el push falla, falla la build.
- **Sin clave**: la build termina bien, deja el `.nupkg` como artefacto y escribe en el log que no se publica.

Así puedes probar la build sin tocar el feed, y descargar el paquete desde la pestaña **Artifacts**.

### 6. Usar la plantilla

Quien quiera crear un producto sobre el tuyo instala la plantilla desde tu feed, con la identidad que pusiste en `TemplateIdentity`:

```bash
dotnet new install MiProducto.Product.Template --nuget-source https://<tu-feed>/v3/index.json --force
```

Y crea el producto con su nombre corto:

```bash
dotnet new miproductoproduct --name MiNuevoProducto --output "C:\Proyectos\MiNuevoProducto" --allow-scripts yes
```

Para crear un addon de ese producto, ejecuta el nombre corto de la plantilla de addon, que es el de producto con `addon` al final, **desde la carpeta que contiene el `.sln`** del producto:

```bash
dotnet new miproductoaddon --name Facturacion --allow-scripts yes
```

Para probar el paquete sin publicarlo, instálalo desde el artefacto descargado:

```bash
dotnet new install .\MiProducto.Product.Template.1.0.12.1.nupkg
```

Para quitarlo: `dotnet new uninstall MiProducto.Product.Template`. El resto, igual que con la plantilla de Flexygo: [Plantilla](../2ProductDevelopment/2Template.md).

!!! tip "Si algo no sale"
    - **La plantilla de addon tiene el mismo nombre que la de producto**: `TemplateIdentity`, `TemplateDisplayName` o `TemplateShortName` no acaban como se indica.
    - **El paso 1 falla con «No se encontro la plantilla de producto»**: la rama de `CoreTemplateBranch` no contiene la plantilla de producto (la que tiene `sourceName` `ProductName.1`).
    - **El paso 3 falla con «Package not found»**: el paso 2 no ha dejado el `.nupkg` con ese nombre en la carpeta de checkout.
