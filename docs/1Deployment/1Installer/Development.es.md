# Instalador: Modo Desarrollo

El modo **Desarrollo** del instalador está orientado a desarrolladores que trabajan con proyectos Flexygo en Visual Studio o VS Code. Ofrece tres operaciones: crear un nuevo producto desde la plantilla oficial, crear un addon (en los productos que los admiten, como Flexygo) o gestionar productos ya existentes en el workspace.

!!! warning "Requisito previo para VS Code: Node.js en PATH global"
    Si vas a trabajar con el proyecto desde **VS Code**, necesitas tener **Node.js** instalado y disponible en el **PATH global** del sistema. Si no está en el PATH, la compilación del Frontend fallará. Consulta los [requisitos de desarrollo](../../2ProductDevelopment/1Requirements.md).

<figure markdown="span">
  ![Pantalla principal del instalador — sección Desarrollo](../../docs_assets/images/CoreDeployment/installer/develop-es.png)
  <figcaption>Pantalla principal del modo Desarrollo</figcaption>
</figure>

---

=== "Crear producto"

    ## Crear un nuevo producto

    Esta opción genera la estructura completa de un producto Flexygo a partir de la plantilla oficial: proyectos Frontend, Backend y bases de datos, listos para abrir en Visual Studio o VS Code.

    <figure markdown="span">
      ![Pantalla de creación de producto](../../docs_assets/images/CoreDeployment/installer/develop-create-product-es.png)
      <figcaption>Formulario para crear un nuevo producto</figcaption>
    </figure>

    Introduce el nombre del producto y la ruta donde se generará el proyecto. El instalador instala la plantilla (o la actualiza si ya está instalada) e instala o actualiza también las herramientas de desarrollo:

    - **Flexygo Product Tools** — permite generar NuGets y actualizar el proyecto desde línea de comandos o desde las extensiones de Visual Studio y VS Code
    - **Flexygo MCP** — servidor MCP para construir la aplicación con Claude Code y otros clientes de IA

    Después crea la solución. Al terminar, puedes abrirla en VS Code desde el propio instalador.

    !!! tip "Alternativa por línea de comandos"
        También puedes crear un producto usando la plantilla directamente con `dotnet new`. Consulta la guía de [Plantilla de producto](../../2ProductDevelopment/2Template.md).

=== "Crear addon"

    ## Crear un addon

    La opción **Crear addon** solo aparece en los productos que admiten addons, como Flexygo. Genera la solución de un addon con la plantilla de addon del producto: pide la carpeta del producto y el nombre del addon, que tiene que ser distinto del del producto. Si la carpeta está vacía, crea primero el producto y después el addon.

    <figure markdown="span">
      ![Crear addon: carpeta del producto y nombre del addon](../../docs_assets/images/CoreDeployment/installer/develop-create-addon-es.png)
      <figcaption>Los datos del addon</figcaption>
    </figure>

    El proceso completo, desde la creación hasta el empaquetado como NuGet, está en [Crear un addon](../../2ProductDevelopment/7Addons.md).

=== "Gestionar"

    ## Gestionar productos existentes

    Esta opción escanea el workspace en busca de proyectos Flexygo y permite **actualizar** la versión del Core o **generar los NuGets** del producto.

    ### Buscar los productos

    Indica la **Carpeta de trabajo** y pulsa **Escanear proyectos**.

    ### Lista de productos

    Los productos aparecen mostrando la versión actual instalada y la última versión estable disponible de Flexygo. Se puede alternar entre vista de lista y cuadrícula, y filtrar por nombre.

    <figure markdown="span">
      ![Lista de productos encontrados](../../docs_assets/images/CoreDeployment/installer/develop-manage-list-es.png)
      <figcaption>Vista de lista: versión actual → última versión estable disponible, con acciones por producto</figcaption>
    </figure>

    ### Actualizar versión del Core

    Pulsa **Actualizar** en el producto deseado para actualizar los paquetes NuGet del Core a la versión disponible. El instalador realiza el proceso y confirma el resultado.

    !!! warning "No actualices manualmente los paquetes NuGet"
        El actualizador realiza pasos adicionales (sincronización de recursos, sustitución de los `appsettings` conservando tus `ConnectionStrings`, `DatabaseNuget` y `MailSettings`…; ver [Gestión de productos](../../2ProductDevelopment/3ProductManagement.md)) que no ocurren con una actualización manual de NuGet desde Visual Studio o VS Code.

    ### Generar NuGets del producto

    Pulsa **Generar NuGets** para empaquetar el producto. El instalador pide la versión con la que etiquetar los paquetes generados.

    Al completarse, se abre automáticamente el explorador de archivos con la carpeta donde se han generado los paquetes. Los paquetes resultantes (Frontend, Backend, Conf.Database, Data.Database) quedan disponibles para publicar en un feed NuGet o distribuir al instalador.
