# Instalador: Modo Migración

El modo **Migración** del instalador permite trasladar proyectos y aplicaciones de .NET Framework a .NET Core (Flexygo). Ofrece dos variantes según el punto de partida.

<figure markdown="span">
  ![Pantalla principal — sección Migración](../../docs_assets/images/CoreDeployment/installer/migrate-es.png)
  <figcaption>El modo Migración ofrece 2 opciones</figcaption>
</figure>

!!! danger "Flexygo 10 requiere SQL Server 2017 o superior"
    A partir de Flexygo 10, la versión mínima de SQL Server es **SQL Server 2017**. Antes de migrar, comprueba que el servidor SQL donde están las bases de datos de la aplicación cumple este requisito; si no, actualízalo primero. Consulta los [Requisitos del sistema](../SystemRequirements.md).

---

=== "Migrar Productos"

    ## Migrar proyectos

    Esta opción escanea el workspace en busca de soluciones .NET Framework de Flexygo y permite migrarlas a la estructura de Flexygo (.NET moderno).

    ### Migrar desde VS Code con Claude Code

    Si abres un proyecto de Flexygo para .NET Framework en VS Code con la [extensión de Flexygo](../../2ProductDevelopment/5IDEExtensions.md#migrar-un-proyecto-antiguo), el panel avisa de que usa una versión obsoleta y ofrece **Migrar a Flexygo Core**. La ventana que se abre propone dos caminos:

    - **Con IA (Claude Code)**: la extensión instala la skill `flexygo-migrar-core`, que hace toda la migración por ti: crea la rama, actualiza el NuGet de Flexygo, lanza este instalador, coloca la solución Core en el repositorio, la valida y la corrige, y deja un informe, con un commit por fase. Copia el comando `/flexygo-migrar-core` y pégalo en Claude Code abierto en la carpeta del proyecto, o pulsa **Abrir Claude Code en un terminal**.
    - **Sin IA**: descarga el instalador y migra el proyecto a mano con los pasos de este apartado.

    <figure markdown="span">
      ![Migrar a Flexygo Core desde VS Code](../../docs_assets/images/CoreDeployment/installer/Migracion/migrarVSCodeClaude.png)
      <figcaption>La extensión de VS Code detecta el proyecto .NET Framework y propone migrarlo con la skill de Claude Code</figcaption>
    </figure>

    ### Carga del workspace

    Indica la **carpeta de trabajo** donde se encuentran los proyectos y pulsa **Escanear proyectos**. El instalador analizará el workspace en busca de soluciones .NET Framework de Flexygo.

    ### Lista de productos

    Los proyectos encontrados se muestran con su versión actual. Se puede alternar entre vista de lista y cuadrícula, y filtrar por nombre.

    <figure markdown="span">
      ![Lista de proyectos migrables](../../docs_assets/images/CoreDeployment/installer/migrate-products-list-es.png)
      <figcaption>Vista de lista con los proyectos disponibles para migrar</figcaption>
    </figure>

    ### Migrar

    Pulsa **Migrar** en el proyecto deseado. El instalador crea el proyecto nuevo en una carpeta `core` y copia tu contenido personalizado y tus procesos de C#. **El proyecto original no se modifica.** Si no sabe cuál es la base de datos de configuración, te lo pregunta.

    ### Migración completada

    Al finalizar, el instalador ofrece abrir el proyecto migrado directamente en VS Code.

    !!! warning "Revisiones necesarias tras migrar el proyecto"
        Antes de compilar y probar el proyecto migrado, revisa los siguientes puntos:

        **Conf.Database**

        - Abre el proyecto `Conf.Database` y revisa el fichero de configuración y la integridad del script **postdeploy** migrado.
        - Revisa también los scripts de **staticdata** para asegurarte de que se han migrado correctamente y no contienen referencias obsoletas.
        - Verifica también el fichero **config.sql** y comprueba su integridad. El migrador reemplaza automáticamente `AutoUpdatePackageId` por `AutoUpdatePackageNamespace` en este fichero, pero si tienes este valor configurado en algún otro script deberás reemplazarlo manualmente. Comprueba además que `AutoUpdatePackageNamespace` tiene el namespace de tus NuGets y `AutoUpdateURL` tu feed o carpeta de paquetes; si no, las instalaciones buscarán las actualizaciones en el feed de Flexygo ([El namespace y el feed de tu producto](../../2ProductDevelopment/2Template.md#el-namespace-y-el-feed-de-tu-producto)).

        **Carpetas de artefactos antiguos**

        Elimina manualmente las carpetas `Properties`, `obj` y `debug` que puedan haber quedado de la solución anterior en los proyectos **Frontend**, **Backend** y **Processes** (si existe). Estas carpetas pueden contener assemblies de .NET Framework incompatibles con la nueva solución. Se volverán a generar correctamente al compilar.

        **Namespaces obsoletos en Processes**

        Si los Processes están escritos en C#, es posible que hagan uso de namespaces que ya no existen en .NET moderno. Los casos más habituales son:

        | Namespace .NET Framework | Equivalente en .NET |
        |--------------------------|---------------------|
        | `System.Web` | `Microsoft.AspNetCore.Http` |
        | `System.Web.HttpContext` | `Microsoft.AspNetCore.Http.HttpContext` |
        | `System.Web.HttpRequest` | `Microsoft.AspNetCore.Http.HttpRequest` |
        | `System.Web.HttpResponse` | `Microsoft.AspNetCore.Http.HttpResponse` |
        | `System.Web.HttpServerUtility` | `Microsoft.AspNetCore.Hosting.IWebHostEnvironment` |
        | `System.Web.SessionState` | `Microsoft.AspNetCore.Http.ISession` |

        Revisa los `using` de cada Process y sustituye los obsoletos por sus equivalentes. Si hay casos no contemplados en la tabla, consulta la [guía oficial de migración de ASP.NET a ASP.NET Core](https://learn.microsoft.com/es-es/aspnet/core/migration/proper-to-2x/).

=== "Migrar Aplicaciones"

    ## Migrar aplicaciones IIS

    Esta opción detecta las aplicaciones Flexygo de .NET Framework desplegadas en IIS y las migra a .NET Core en su lugar.

    ### Versión de la aplicación de origen <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

    El instalador comprueba la versión de archivo de `bin\Flexygo.dll` en la aplicación de IIS. Todos los productos, incluidos los personalizados, necesitan **Flexygo 9.2.0.1 o posterior**. El producto puede tener además su propio mínimo.

    Si el instalador no detecta la versión, comprueba que la DLL esté en esa ruta. Si es anterior al mínimo, actualiza primero la aplicación con el paquete NuGet de tu producto para la última versión de Flexygo en .NET Framework y vuelve a iniciar la migración.

    En este vídeo tienes la migración de una aplicación paso a paso:

    <div class="video-wrapper">
      <iframe src="https://www.youtube.com/embed/cClDqheVsCc" title="Cómo migrar tu aplicación Flexygo de .NET Framework a .NET 9" frameborder="0" allowfullscreen></iframe>
    </div>

    ### Aplicaciones encontradas

    El instalador lista las aplicaciones IIS de Flexygo Framework detectadas en el sistema.

    ### Origen de paquetes NuGet

    Antes de iniciar, el instalador solicita el namespace del producto y la URL del feed NuGet desde donde descargará los paquetes correspondientes a la aplicación que se pretenda migrar.

    ### Confirmación — Leer antes de continuar

    El instalador muestra un diálogo de confirmación con advertencias importantes:

    !!! warning "Antes de confirmar, ten en cuenta:"
        - El proceso **puede tardar varios minutos**
        - La aplicación **puede verse afectada** durante el proceso — se recomienda que nadie trabaje en ella mientras dure la migración
        - Si la aplicación utiliza **DLLs personalizadas**, deberán probarse tras la migración para validar su correcto funcionamiento
        - Si tienes **diferencias entre versiones pendientes** de revisar, hazlo **antes** de continuar — una vez migrada la aplicación ya no estarán disponibles
        - El **Application Pool antiguo NO se para ni elimina** automáticamente — si otras aplicaciones lo comparten, deberás gestionarlo manualmente tras la migración

    ### Qué se copia y qué se actualiza <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

    El instalador trabaja sobre una copia de la base de configuración. Para la base de datos de la aplicación, comprueba la fila `DataConnectionString` de `DbConnectionStrings` antes de confirmar.

    | Ajuste | Efecto en la migración |
    |---|---|
    | `UpdateDataModel` | Con `0` se omite la base de datos de la aplicación. Con `1` se aplica el DACPAC de datos según los dos ajustes siguientes. |
    | `BackupDataModel` | Con `1` se actualiza una copia y luego se intercambian las bases. Con `0` se actualiza directamente la base original. |
    | `IncludeCompositeObjects` | Con `0` se excluyen los objetos de los proyectos referenciados, por ejemplo los del ERP. Con `1` se incluyen. Si falta la columna, se usa `1`. |

    El instalador genera una clave JWT nueva y la escribe en el Backend y el Frontend antes de registrar el Backend en IIS. No tienes que copiarla a mano.

    !!! note "Una aplicación cada vez"
        El instalador migra una sola aplicación a la vez. Si avisa de que **hay carpetas de una migración anterior**, elimínalas, o renómbralas si son de otra instalación, y vuelve a migrar. No se ha modificado nada.

    ### Progreso

    Verás el progreso general, el paso actual y los mensajes de estado.

    !!! warning "Qué se puede recuperar si falla la migración"
        Al sustituir la aplicación, el instalador conserva la carpeta original y la base de configuración con el sufijo `_OLD_<fecha y hora>`. Si algo falla, intenta recuperar los originales. Solo puede recuperar así la base de datos de la aplicación si trabajó sobre una copia.

        Si ves el aviso de que la base se actualiza **sin copia** (`BackupDataModel = 0`), los cambios ya aplicados a esa base **se mantienen aunque se revierta la migración**.

    ### Migración completada

    Al finalizar, el instalador muestra un resumen con los sitios IIS creados (Frontend y Backend) y sus rutas físicas, confirma que la base de datos ha sido actualizada al esquema .NET Core, y ofrece abrir la aplicación directamente.

    !!! warning "Acciones necesarias tras la migración"
        - **Licencia regenerada** — la licencia se regenera automáticamente para mantener la misma licencia ya existente bajo la nueva tecnología. No es necesaria ninguna acción adicional.
        - **Todos los usuarios deberán iniciar sesión de nuevo** — la migración invalida las sesiones activas.
        - **Recarga de caché del navegador recomendada** — al mantenerse el mismo site e IIS puede que el navegador sirva archivos estáticos anteriores. Recarga con `Ctrl + Shift + R` o limpia la caché antes de usar la aplicación.

    !!! tip "Siguientes pasos"
        El ciclo de despliegue y actualización es idéntico al de cualquier instalación Flexygo. Consulta las guías de [Despliegue](Deployment.md) y [Actualización](../3Updater/UpdateFlow.md) para los siguientes pasos.

<!-- MIG-01, MIG-02, MIG-03 -->
