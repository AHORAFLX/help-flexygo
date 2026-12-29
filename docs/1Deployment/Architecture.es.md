# Arquitectura de Flexygo <span class="fh-version-tag" title="Disponible desde la versión 10">10.0+</span>

Desde la versión 10, Flexygo funciona sobre **.NET**, la plataforma actual de Microsoft, en lugar de .NET Framework: la 10.0 sobre .NET 9 y, desde la 10.1, sobre **.NET 10**. Es más rápido y más seguro, y sigue recibiendo actualizaciones de Microsoft.

La aplicación se divide en tres piezas que pueden estar **juntas en un mismo servidor o cada una en el suyo**:

![Arquitectura de Flexygo: usuarios, frontend, backend y SQL Server](../docs_assets/images/Architecture/net10-architecture.png)

| Pieza | Qué hace |
| --- | --- |
| **Frontend** | Es lo que abre el navegador: las pantallas, los menús y la skin, y los asistentes de instalación y de versiones. No se conecta a la base de datos: le pide todo al backend. |
| **Backend** | Hace el trabajo: la lógica, la seguridad, los procesos, las tareas programadas y los informes. También atiende la **WebAPI** y el **servidor MCP** de las integraciones. |
| **SQL Server** | Guarda la configuración de la aplicación y los datos del producto. |

Separarlas permite, por ejemplo, dejar el frontend en un servidor accesible desde fuera y el backend y la base de datos en la red interna, o dar más recursos solo a la pieza que más trabajo tiene.

## Dónde se puede instalar

- **IIS**, en Windows: el [instalador](1Installer/Introduction.md) lo hace todo. En modo **IIS básico** frontend y backend van en el mismo sitio; en **IIS avanzado** pueden ir en sitios o servidores distintos.
- **Docker**: frontend y backend en contenedores, con la base de datos fuera de Docker en producción. Ver [Despliegue con Docker](4Docker/index.md).
- **Servicio independiente (Kestrel)**, en Windows o en **Linux**, normalmente detrás de un proxy inverso como nginx. No tiene instalador propio. Ver [Despliegue con Kestrel](5Kestrel/index.md) y [Proxy inverso](6ReverseProxy/index.md).

Antes de instalar, revisa los [requisitos del sistema](SystemRequirements.md).

## Frontend y backend en servidores distintos: qué rutas tienen que coincidir { #rutas-dos-servidores }

| Qué | ¿Igual en los dos? |
|---|---|
| Las carpetas de **DocumentPath**, **ImagePath** y **MailPath**, si tienen valor | **Sí.** El backend da la ruta completa y el frontend la usa tal cual en su servidor. Lo más sencillo es una carpeta de red, `\\servidor\recurso\MiProyecto`, con permiso para las cuentas de los dos |
| Esos tres parámetros vacíos | No hay nada que igualar: los ficheros se guardan en el servidor del frontend |
| La carpeta de instalación | **No.** Cada servidor puede tener la suya |
| `FrontendEndpoint` y `BackendEndpoint` | **No.** Cada uno lleva la dirección del otro: ver [los pasos](2ConfigWizard/EncryptedSettings.md#pasos-backend-y-frontend) |

Si antes tenías las dos partes en el mismo servidor, quita la copia antigua de la que te has llevado. Si se queda en la misma ruta que en el servidor nuevo, el asistente de actualización comprueba esa copia en lugar de la buena.

Cómo sacar los documentos a una carpeta común: [Sacar los documentos y las imágenes de la carpeta custom](3Updater/DocumentsOutsideCustom.md). Qué necesita cada servidor antes de actualizar: [Dos servidores](3Updater/Net10Runtime.md#dos-servidores).

## Actualizar

Flexygo se actualiza desde la propia aplicación con el asistente de versiones, que comprueba los requisitos antes de empezar y puede deshacer una actualización. Ver [Actualizador de Flexygo](3Updater/UpdateFlow.md). Para pasar de la 10.0 a la 10.1, instala antes .NET 10 en los servidores: ver [Instalar .NET 10 antes de actualizar a la 10.1](3Updater/Net10Runtime.md).

## Comprobar que responde: `/health` <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

Desde la 10.1, el frontend y el backend tienen la dirección `/health`. Sirve para que una herramienta de monitorización (o un balanceador) sepa si la aplicación y sus bases de datos responden. No hace falta iniciar sesión.

- **Para quién:** quien vigila el servidor.
- **Qué hace falta:** nada. Viene activado y no tiene ajustes.
- **Dirección:** la de la aplicación más `/health`, por ejemplo `https://erp.contoso.com/health`. En una subaplicación de IIS, con su carpeta: `https://contoso.com/miapp/health`.

### Qué responde

| Respuesta | Código HTTP | Qué significa |
| --- | --- | --- |
| `OK` | 200 | El frontend, el backend y las dos bases de datos responden. |
| `BACKEND_UNREACHABLE: The backend does not answer` | 503 | El frontend no consigue respuesta del backend. |
| `CONFIG_DB_UNREACHABLE: The configuration database does not answer` | 503 | No responde la base de configuración. |
| `DATA_DB_UNREACHABLE: The data database does not answer` | 503 | No responde la base de datos del producto. |
| `DATABASES_UNREACHABLE: The configuration and data databases do not answer` | 503 | No responde ninguna de las dos. |

Para vigilar la aplicación entera, consulta el `/health` del **frontend**: pregunta al backend, y el backend hace `SELECT 1` en las dos bases. El `/health` del backend comprueba solo las bases.

### Cómo se comporta

- Solo admite `GET` y `HEAD`. Cualquier otro método recibe 405.
- Responde también en **modo mantenimiento**: el mantenimiento lo pone un administrador a propósito y no es un fallo.
- Cada paso espera como mucho **3 segundos**, sin reintentos.
- Guarda el resultado **5 segundos**: consultarlo muy seguido no carga las bases.
- La respuesta lleva `Cache-Control: no-store` y nunca incluye servidores, rutas, nombres de bases ni el texto del error.
- Si la base de datos del producto no es SQL Server o no está escrita, no se comprueba.
- Una instalación que aún no ha pasado por el asistente de configuración responde `OK`: todavía no hay base que comprobar.

### Probarlo

```powershell
Invoke-WebRequest https://erp.contoso.com/health -UseBasicParsing | Select-Object StatusCode, Content
```

Con `curl`: `curl -i https://erp.contoso.com/health`.

### Qué no hace

- No mide el rendimiento ni el uso de recursos: para eso está el [panel de la aplicación](../Help/Administration/HealthPanel.md).
- No existe en versiones anteriores a la 10.1. Ahí, comprueba que responde la página de inicio de sesión.
