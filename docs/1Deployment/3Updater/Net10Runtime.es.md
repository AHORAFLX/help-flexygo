# Instalar .NET 10 antes de actualizar a la 10.1 <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

!!! info "Novedad en la versión 10.1"

    Además del cambio a .NET 10, se han actualizado o sustituido las bibliotecas del servidor con vulnerabilidades conocidas; el análisis de seguridad ya no detecta ninguna. También se han renovado los plugins del navegador para reducir riesgos. Los informes usan DevExpress 25.2 y se han actualizado las bibliotecas de MySQL, Oracle, Power BI y correo; ahora funcionan también los servidores MySQL 8.4.

    Actualiza también los productos creados con Flexygo con `flexygo-product update` para llevar toda la solución a .NET 10. Las compilaciones se detienen si detectan paquetes con vulnerabilidades críticas o altas.

!!! danger "Obligatorio"
    Sin .NET 10 en el servidor IIS, la aplicación no arranca después de actualizar a la 10.1.

Desde la versión **10.1**, Flexygo funciona sobre **.NET 10**. La 10.0 funcionaba sobre .NET 9. Antes de actualizar una aplicación de la 10.0 a la 10.1 o posterior, hay que instalar el **Hosting Bundle de .NET 10** en cada servidor IIS donde estén el frontend o el backend. Si no está, la versión nueva no arranca: IIS responde con el error **HTTP 500.31** (*Failed to load ASP.NET Core runtime*).

## Si desarrollas un producto { #sdk-10 }

Para **compilar** en la 10.1 hace falta el **SDK de .NET 10** en los equipos de desarrollo y en el servidor de compilación. No es lo mismo que el Hosting Bundle, que va en los servidores y solo sirve para ejecutar. Se descarga de [la misma página](https://dotnet.microsoft.com/download/dotnet/10.0), en la columna **SDK**.

1. Abre una consola **dentro de la carpeta de la solución** y ejecuta:

    ```bat
    dotnet --version
    ```

    Tiene que responder `10.0.` y un número.

2. Si responde `9.0.` o dice *A compatible .NET SDK was not found* y ya has instalado el SDK 10, hay un fichero `global.json` que fija la 9. Búscalo en la carpeta de la solución y en todas las de encima, y cámbialo a:

    ```json title="global.json"
    {
      "sdk": {
        "version": "10.0.100",
        "rollForward": "latestFeature"
      }
    }
    ```

    Repite `dotnet --version` para comprobarlo. Si no lo cambias, `flexygo-product update` y la compilación fallan aunque el SDK 10 esté instalado:

    ```text
    error NETSDK1045: El SDK de .NET actual no admite el destino .NET 10.0.
    ```

3. Ejecuta `flexygo-product update -s "RUTA_A_TU_SOLUCION"` en el [proyecto del producto](../../2ProductDevelopment/3ProductManagement.md) para pasar la solución a .NET 10.

En los servidores, `global.json` no influye: solo se usa al compilar.

Comprueba también el SDK al exportar. La compilación de Flexygo se detiene si detecta dependencias con avisos de gravedad alta o crítica.

La 10.1 renueva también las bibliotecas del servidor y los complementos del navegador. Si tienes JavaScript propio, revisa los mensajes de [jQuery Migrate](JQuery3.md) al abrir una página, volver a ella y actualizar sus módulos.

## Qué hace el actualizador

El asistente de **Gestión de versiones** lo comprueba antes de empezar, en sus requisitos (**Runtime de .NET**):

- Si la versión elegida necesita .NET 10 y el servidor no lo tiene, sale como **error** y no deja continuar.
- Si no puede saber qué necesita la versión elegida, sale como **aviso**: puedes continuar, porque la versión puede no necesitarlo (por ejemplo, una corrección de la 10.0).
- Al lanzar la actualización lo vuelve a comprobar: si falta, se detiene **antes de cambiar nada**, y la aplicación sigue en su versión actual.

Si actualizas con la línea de órdenes del actualizador o copiando los paquetes a mano, no cuentes con esta comprobación: instala antes .NET 10 y compruébalo con los pasos de abajo.

El actualizador no instala .NET por su cuenta: instalarlo reinicia IIS y afecta a todas las aplicaciones del servidor, así que lo decide quien administra el servidor.

## Pasos en IIS

!!! tip "La vía fácil: el instalador de Flexygo"
    Abre el [instalador](../1Installer/PrepareEnvironment.md) en el servidor, entra en **Preparar equipo** y elige **Desp. IIS**. En **ASP.NET Core Hosting Bundle**, pulsa **Instalar**: pone el de .NET 10 por ti. Después sigue desde el paso 4.

1. **Elige el momento.** Al instalar se reinicia IIS, y todas las aplicaciones del servidor dejan de responder durante unos segundos. La aplicación sigue en su versión actual, sobre .NET 9: no hace falta tenerla parada.
2. **Descarga el Hosting Bundle.** En [dotnet.microsoft.com/download/dotnet/10.0](https://dotnet.microsoft.com/download/dotnet/10.0), en la columna **ASP.NET Core Runtime 10.0**, apartado **Windows**, elige **Hosting Bundle**. Si el servidor no tiene salida a internet, descárgalo en otro equipo y cópialo.
3. **Instálalo como administrador** en cada servidor con frontend o backend. Si están en servidores distintos, en los dos.
4. **Reinicia IIS** si el instalador no lo ha hecho. En una consola de administrador:

    ```bat
    net stop was /y
    net start w3svc
    ```

5. **Comprueba que está instalado.** En una consola:

    ```bat
    dotnet --list-runtimes
    ```

    Tiene que aparecer una línea `Microsoft.AspNetCore.App 10.0.x`. El SDK de .NET 10 también la pone, pero no basta para IIS: hace falta el Hosting Bundle.

6. **Vuelve a Gestión de versiones** y lanza la actualización. El requisito **Runtime de .NET** ya sale correcto.

!!! warning "No desinstales .NET 9 todavía"
    La versión actual lo necesita hasta que actualices, y volver desde el asistente a una versión 10.0 también. Cuando la aplicación esté en la 10.1 y ya no vayas a volver atrás, puedes quitarlo si ninguna otra aplicación del servidor lo usa.

## Si el frontend y el backend están en dos servidores { #dos-servidores }

Cada servidor necesita lo suyo. Prepara **los dos** antes de actualizar:

- **El Hosting Bundle de .NET 10**, instalado en cada uno con los pasos de arriba.
- **Espacio libre en el disco de la aplicación**: el doble de lo que ocupa la parte que está en ese servidor.
- **Espacio libre en `C:`**, aunque la aplicación esté en otro disco: los paquetes se descargan en `C:\ProgramData\Flexygo`. El asistente no comprueba ese espacio si la aplicación está en otro disco.

En los requisitos, la pestaña **Frontend** habla de un servidor y la pestaña **Backend** del otro: mira las dos.

Durante la actualización, un servidor puede terminar diez minutos antes que el otro: [es normal](VersionManagement.md#esperas). Mira también [qué rutas tienen que coincidir](../Architecture.md#rutas-dos-servidores).

## Servicio independiente (Kestrel)

Instala el **ASP.NET Core Runtime 10.0** (en Windows sirve también el Hosting Bundle) y reinicia el servicio de cada aplicación. En Linux, instala el paquete `aspnetcore-runtime-10.0` de tu distribución: ver [Instalar .NET en Linux](https://learn.microsoft.com/dotnet/core/install/linux). Ver también [Despliegue con Kestrel](../5Kestrel/index.md).

## Docker

No hay que instalar nada: las imágenes de la 10.1 ya llevan .NET 10. Actualiza como siempre: ver la [Guía de actualización en contenedores](DockerUpdate.md).

## Si ya actualizaste y ves el error 500.31

Instala el Hosting Bundle como en los pasos anteriores y reinicia IIS. No hace falta reinstalar ni repetir la actualización.
