# Instalador: Preparar equipo

**Preparar equipo** es la pantalla del instalador de Flexygo que revisa el equipo antes de trabajar con Flexygo. Te dice qué programas y herramientas tienes instalados, qué falta y qué tiene una versión nueva, y lo instala o lo actualiza desde la misma pantalla.

En la pantalla principal del instalador es la tarjeta **Preparar equipo** (*Entorno de trabajo*), después de **Despliegue**, **Desarrollo** y **Migración**. Al entrar, comprueba el equipo; no instala nada hasta que lo pides.

<figure markdown="span">
  ![Preparar equipo con el uso Desp. IIS: falta el protocolo WebSocket y hay una versión nueva de SQL Server Management Studio](../../docs_assets/images/CoreDeployment/installer/prepare-deploy-es.png)
  <figcaption>Preparar equipo con <b>Desp. IIS</b>: qué falta y qué tiene versión nueva</figcaption>
</figure>

## Cuándo usarla

- **En un equipo de desarrollo nuevo**, antes de crear el primer producto con el [modo Desarrollo](Development.md) y antes de usar el [servidor MCP de Flexygo](../../2ProductDevelopment/MCP/0Guide.md). Deja el equipo con el SDK de .NET, Node.js, VS Code, SqlPackage, las herramientas de Flexygo y las plantillas.
- **En un servidor**, antes de un [despliegue](Deployment.md) en IIS o en Docker, para tener IIS, el Hosting Bundle, WSL 2 o Docker Desktop listos.
- **De vez en cuando**, para poner al día lo que ya tienes: la pantalla avisa de las versiones nuevas de cada elemento.

## Conseguir el instalador

Descarga el instalador desde [la página de descarga](https://ayuda.ahora.es/Flexygo/files/flexygoinstallercore.zip), descomprime el zip y abre `flexygoinstallercore.exe`. Es un ejecutable suelto: no hace falta instalarlo.

!!! warning "Permisos de administrador"
    Al abrirse, el instalador se vuelve a lanzar como administrador y Windows pide confirmarlo. Los necesita para activar IIS, instalar SQL Server y los programas que se instalan para todo el equipo. Si tu usuario no es administrador, pide a tu departamento de IT que lo abra con una cuenta que lo sea.

## Para qué vas a usar el equipo

En la parte de arriba eliges para qué vas a usar el equipo. Cambia qué elementos se muestran y cuáles son imprescindibles; el instalador recuerda la elección para la próxima vez.

| Uso | Qué incluye |
|-----|-------------|
| **Desp. IIS** | IIS, su protocolo WebSocket, el Hosting Bundle y SQL Server (opcional). |
| **Desp. Docker** | WSL 2 y Docker Desktop. |
| **Desarrollo** | SDK de .NET, Node.js, VS Code y su extensión de Flexygo, SqlPackage, las herramientas y las plantillas de Flexygo. Opcionales: Git, SQL Server, WSL 2, Docker Desktop y las demás extensiones de VS Code. |
| **Todo** | Todos los elementos. Es la opción de partida. |

El feed NuGet de Flexygo, winget y SQL Server Management Studio aparecen en todos los usos.

## Qué comprueba y qué instala

Los elementos se agrupan como en la pantalla. Lo que se instala con **winget** (el gestor de paquetes de Windows) usa el identificador de paquete de la columna de la derecha.

### Sistema

| Elemento | Qué comprueba | Cómo lo instala o actualiza |
|----------|---------------|-----------------------------|
| **SDK de .NET** | Los SDK que devuelve `dotnet --list-sdks`. Si solo hay runtime, falta. Con un SDK más antiguo que el que piden las plantillas, sale para actualizar. | winget (`Microsoft.DotNet.SDK.*`). |
| **Feed NuGet de Flexygo** | Que responde el origen de paquetes, plantillas y herramientas (`https://nuget.ahorabh.com/v3/index.json` o el que tenga configurado el instalador). | No se instala: si no responde, revisa la conexión a internet, la VPN o el proxy. |
| **Node.js** | `node --version`. Hace falta para compilar el frontend. | winget (`OpenJS.NodeJS.LTS`). |
| **Git** | `git --version`. | winget (`Git.Git`). |
| **winget** | `winget --version`. Es lo que usa la pantalla para instalar casi todos los programas. | No se instala desde aquí: instala o actualiza **Instalador de aplicación** (*App Installer*) desde Microsoft Store. |

### Servidor web

| Elemento | Qué comprueba | Cómo lo instala o actualiza |
|----------|---------------|-----------------------------|
| **IIS** | Que las características de IIS de Windows están activas. | Las activa con DISM. |
| **Protocolo WebSocket de IIS** | Que la característica está activa. La usan las notificaciones en tiempo real. | La activa. |
| **ASP.NET Core Hosting Bundle** | Que está el de .NET 10, el que necesita la 10.1. Si solo tienes el de .NET 9, sale como que falta. Requiere IIS. | Si falta, descarga de Microsoft la misma versión que pone el despliegue. Si hay una versión nueva, winget (`Microsoft.DotNet.HostingBundle`). |

### Base de datos

| Elemento | Qué comprueba | Cómo lo instala o actualiza |
|----------|---------------|-----------------------------|
| **SQL Server** | Las instancias del equipo, su versión (hace falta **2017 o superior**) y si el servicio está en ejecución. Es opcional: la base de datos puede estar en otra máquina. | Su propio instalador. La fila pide antes el tipo de instalación, la instancia, la contraseña de `sa` y la intercalación, y propone una edición según la memoria y los núcleos del equipo. SQL Server 2025 necesita Windows 11 o Windows Server 2022. |
| **SqlPackage** | La herramienta global `microsoft.sqlpackage`. Publica, extrae e importa bases de datos (dacpac/bacpac) desde la línea de comandos. | `dotnet tool`, desde nuget.org. |
| **SQL Server Management Studio** | Si está instalado y su versión. | Si falta, descarga el instalador de Microsoft. Si hay una versión nueva, winget (`Microsoft.SQLServerManagementStudio`). |

### Contenedores

| Elemento | Qué comprueba | Cómo lo instala o actualiza |
|----------|---------------|-----------------------------|
| **WSL 2** | Que WSL responde. Lo necesita Docker Desktop. | Si falta, `wsl --install --no-distribution`. Si hay una versión nueva, winget (`Microsoft.WSL`). Si Docker Desktop está abierto, lo cierra antes: vuelve a abrirlo al terminar. |
| **Docker Desktop** | Que está instalado y en ejecución. Si está instalado pero parado, sale **Revisar**: inícialo. | Si falta, descarga el instalador de Docker. Si hay una versión nueva, winget (`Docker.DockerDesktop`). |

### VS Code

| Elemento | Qué comprueba | Cómo lo instala o actualiza |
|----------|---------------|-----------------------------|
| **Visual Studio Code** | Si está instalado y su versión. | winget (`Microsoft.VisualStudioCode`). |
| **Flexygo Developer Tools (VS Code)** | La extensión de Flexygo para VS Code y si hay una versión nueva en el Marketplace. Requiere VS Code. | La instala en VS Code (`code --install-extension`). |
| **C# Dev Kit**, **SQL Server (mssql)** y **Docker** | Las extensiones de VS Code para C#, SQL Server y Docker. Opcionales. | Igual que la anterior. |

### Herramientas y plantillas Flexygo

| Elemento | Qué comprueba | Cómo lo instala o actualiza |
|----------|---------------|-----------------------------|
| **Flexygo MCP** | La herramienta global `flexygo-mcp`, el servidor MCP de Flexygo para los asistentes de IA, frente a la última versión del feed. | `dotnet tool`, desde el feed de Flexygo. Si necesita un SDK de .NET que el equipo no tiene, lo instala antes. |
| **Flexygo Product Tools** | La herramienta global `flexygo.tools.product`, que actualiza y genera los NuGets de los productos. | Igual que la anterior. |
| **Plantilla *producto*** | Una fila por cada producto que se puede desarrollar (por ejemplo, Flexygo): la plantilla de `dotnet new` y si hay una versión nueva. | La instala o la actualiza desde el feed de Flexygo. |

!!! info "Lo que esta pantalla no instala"
    Visual Studio, Claude Code y Google Chrome no forman parte de esta pantalla. Lo que necesita el servidor MCP está en sus [prerrequisitos](../../2ProductDevelopment/MCP/1Prerequisites.md), y lo que necesita el desarrollo en [Requisitos](../../2ProductDevelopment/1Requirements.md).

## Leer la pantalla

Cada fila muestra el estado del elemento:

- **Instalado**: está y al día.
- **Actualizar**: está, pero hay una versión nueva.
- **Falta**: no está y es imprescindible para el uso elegido.
- **Opcional**: no está, pero no es imprescindible.
- **Revisar**: está, pero algo no va (por ejemplo, Docker Desktop parado o el feed sin respuesta).
- **Error**: no se pudo instalar; debajo sale el motivo.

Arriba, el resumen dice cuántos imprescindibles faltan, cuántos elementos se pueden actualizar y cuántos avisos hay, o que **el equipo está listo para trabajar con Flexygo**. Por defecto solo se ve lo que necesita atención; **Inst.** muestra también lo que ya está al día.

<figure markdown="span">
  ![Preparar equipo con Inst. activado: el ASP.NET Core Hosting Bundle sale instalado con sus versiones](../../docs_assets/images/CoreDeployment/installer/prepare-installed-es.png)
  <figcaption>Con <b>Inst.</b> también sale lo que está al día. Aquí, el Hosting Bundle con sus versiones: para la 10.1 tiene que haber una que empiece por 10.</figcaption>
</figure>

## Instalar y actualizar

- **Instalar** o **Actualizar** en una fila instala solo ese elemento; **Instalar / actualizar (*n*)** en un grupo, todo lo que el grupo tiene pendiente.
- Para elegir varios, márcalos y pulsa **Instalar seleccionados (*n*)**. Las casillas de arriba marcan de una vez todo, las actualizaciones (**Act.**) o lo que falta (**Nuevos**).
- Se instalan en el orden de la pantalla: el SDK de .NET antes que las herramientas y las plantillas, y VS Code antes que sus extensiones. Puede tardar varios minutos.
- **Volver a comprobar** repite la revisión. Úsalo también cuando instales algo por tu cuenta: la pantalla detecta los programas instalados por cualquier vía.

!!! warning "Programas abiertos"
    Un programa abierto no se puede actualizar. Antes de empezar, la pantalla lista lo que hay que cerrar (terminales de Git Bash, también los de VS Code y Claude Code, contenedores de Docker, servidores de Node.js, el servidor MCP de Flexygo…) y te deja elegir entre **Cerrarlos y actualizar** o **No cerrar (saltar esos)**. Los asistentes de IA que usan el servidor MCP lo pierden hasta que se reconectan: `/mcp` en Claude Code, o reinicia el servidor MCP en VS Code.

## Reinicios pendientes

- **Antes de instalar IIS, su protocolo WebSocket o SQL Server**, si Windows tiene un reinicio pendiente (actualizaciones o componentes del sistema), el instalador te lo dice, porque instalarlos así suele fallar. Puedes **reiniciar ahora** o **continuar sin reiniciar**.
- **Si un programa termina pidiendo reiniciar**, su fila dice *Instalado: falta reiniciar el equipo para terminar* y no cuenta como fallo. Al acabar, el instalador ofrece reiniciar. Después del reinicio, vuelve a abrir el instalador y pulsa **Volver a comprobar**.

## Si algo falla

Cada fila que no se pudo instalar muestra el motivo en una frase, con estos enlaces:

- **Ver informe** y **Copiar informe**: datos del equipo y del instalador (versión, si se ejecuta como administrador, feed), los comandos que se lanzaron, su salida y el final de los logs. Es lo que hay que enviar a soporte.
- **Abrir log**, cuando hay uno: el log del instalador de ese programa. Los de winget se guardan en `%TEMP%\Flexygo\winget\`, uno por paquete y fecha. En SQL Server abre su paquete de diagnóstico.

El instalador también lo deja todo en el **Visor de eventos de Windows**: en **Registros de Windows → Aplicación**, con el origen **FlexygoInstallerCore**, o en la vista personalizada **Flexygo Core Installer**.

Motivos frecuentes:

| Mensaje | Qué hacer |
|---------|-----------|
| *… está en uso* o *el instalador de … ha fallado* | Cierra el programa y lo que lo use (terminales, editores, clientes Git) y vuelve a intentarlo. |
| *Ya hay otra instalación en curso* | Espera a que termine la otra instalación (Windows Update, otro instalador). |
| *Se ha cancelado la instalación* | Se rechazó el aviso de administrador de Windows: vuelve a intentarlo y acéptalo. |
| *winget no encuentra el paquete* | Ejecuta `winget source update` en una consola y vuelve a intentarlo. |
| *No hay espacio en disco* o *No hay conexión de red* | Libera espacio o revisa la conexión, la VPN o el proxy. |
| *El instalador terminó sin errores pero sigue apareciendo la versión anterior* | El programa estaba abierto: ciérralo (o reinicia el equipo) y pulsa **Volver a comprobar**. |
| *Una directiva de este equipo bloquea la instalación* | La empresa bloquea winget o ese programa: mira el apartado siguiente. |

## Si tu empresa bloquea winget

En algunos equipos de empresa winget está bloqueado por directiva, o no está porque Microsoft Store está desactivada. Se nota en que la fila **winget** sale como que falta, o en que las instalaciones fallan con *Una directiva de este equipo bloquea la instalación*.

No todo depende de winget. Sin él siguen funcionando:

- IIS y su protocolo WebSocket (características de Windows).
- SQL Server (su propio instalador).
- El Hosting Bundle, SQL Server Management Studio, WSL 2 y Docker Desktop **cuando faltan**: se descargan del fabricante. Sus **actualizaciones** sí usan winget.
- Las extensiones de VS Code, SqlPackage, las herramientas y las plantillas de Flexygo, si el SDK de .NET que necesitan ya está instalado.

Para el resto (SDK de .NET, Node.js, Git, VS Code y las actualizaciones), tienes dos caminos:

1. **Pide a tu departamento de IT** que permita esos paquetes de winget o que los instale con su sistema de distribución de software. Los identificadores de las tablas de arriba les dicen exactamente qué programa es.
2. **Instálalos a mano** desde la web de cada fabricante, si la directiva te lo permite.

Después, pulsa **Volver a comprobar**: la pantalla reconoce los programas aunque no los haya instalado ella.
