# Versión 10.1

Flexygo 10.1 actualiza la plataforma a .NET 10 y refuerza la supervisión, la seguridad y la gestión de versiones. También incorpora mejoras para desarrollar, desplegar y trabajar con la aplicación, incluida una navegación más ágil.

## Qué revisar en tu producto al pasar a la 10.1

Si tu producto o proyecto tiene código, plantillas, procesos o integraciones propias, revisa esto antes de actualizar:

- **jQuery 3:** adapta tu JavaScript y cierra las etiquetas de tus plantillas. [Adaptar el código a jQuery 3](../../1Deployment/3Updater/JQuery3.md)
- **.NET 10:** instala el Hosting Bundle en los servidores y actualiza tu solución. [Instalar .NET 10](../../1Deployment/3Updater/Net10Runtime.md)
- **SQL Server 2017 o posterior** para la base de datos de configuración. [Requisitos del sistema](../../1Deployment/SystemRequirements.md#sql-server)
- **Mejoras de seguridad:** algunos procesos, permisos, integraciones y pantallas pueden necesitar un ajuste, empezando por los parámetros ocultos o bloqueados de los procesos. [Qué cambia y cómo adaptarlo](../../1Deployment/3Updater/SecurityChanges.md)
- **Librerías que ya no vienen:** si tu código usa SheetJS, pdfmake, lodash u otra de la lista, inclúyela en tu producto. [Qué librerías son y qué hacer](../../1Deployment/3Updater/UpgradeNotes.md#librerias-retiradas)
- **Configuración cambiada por SQL:** no se debe escribir directamente en la base de datos de configuración. Si algo tuyo lo hace, hay que recargar la caché del servidor para ver el cambio. [Por qué y cómo](../../1Deployment/3Updater/UpgradeNotes.md#configuracion-por-sql)

Con Docker no tienes que instalar .NET 10: las imágenes ya lo llevan. Si compilas tu propio producto, instala también el [SDK de .NET 10](../../1Deployment/3Updater/Net10Runtime.md#sdk-10) donde se compila.

Con eso preparado, actualiza desde [Gestión de versiones](../../1Deployment/3Updater/VersionManagement.md). El actualizador hace las copias y, si algo falla, vuelve a la versión anterior. Antes de empezar verás un aviso con las [funciones que retira la 10.1](../../1Deployment/3Updater/VersionManagement.md#elementos-retirados). Con Docker se actualiza [como siempre](../../1Deployment/3Updater/DockerUpdate.md).

## Problemas que te puedes encontrar en el servidor { #server-101 }

Para quien administra el servidor. **No son pasos previos**: si tu 10.0 ya funciona bien en ese servidor, normalmente no tienes que tocar nada. Son los dos problemas más habituales y cómo dejarlos resueltos de primeras.

!!! warning "Hay un proxy delante y no deja pasar WebSockets"
    **Qué se nota:** la aplicación abre desde fuera, pero los avisos en tiempo real no llegan o se pierde la conexión, y dentro del servidor funciona bien.

    **Qué hacer:** permitir WebSockets en el proxy (Apache, nginx, IIS con ARR o un WAF). La guía trae [cómo comprobarlo y la configuración de cada proxy](../../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md), también si el IIS va por `https`.

!!! warning "IIS no deja pasar PUT y DELETE, o bloquea la aplicación"
    **Qué se nota:** la aplicación no abre y da **500.19** con el código **0x80070021**, o abre pero editar y borrar por la WebAPI da **405**.

    **Qué hacer:** permitir en IIS las secciones `modules` y `handlers`, y quitar WebDAV de la aplicación. La guía explica [cómo hacerlo para tu sitio o para todo el servidor](../../1Deployment/IisWebDav.md).

## Lo más destacado

### Flexygo sobre .NET 10

Flexygo pasa a .NET 10 y actualiza componentes del servidor y del navegador para reducir vulnerabilidades conocidas.

![Flexygo sobre .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: requisitos de .NET](../../1Deployment/3Updater/Net10Runtime.md)

### Salud y recursos

Un nuevo panel reúne el estado, las métricas y los ajustes de la aplicación para ayudarte a supervisarla y optimizarla. Consulta alertas, recomendaciones y usuarios conectados; los cambios quedan registrados y puedes deshacer los índices sugeridos. Lo encontrarás en Administración > Entorno > Salud y recursos o en el dashboard de la skin 2026.

![Salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: salud y recursos](../../Help/Administration/HealthPanel.md)

### Autenticación en dos pasos

Protege el inicio de sesión con una app de autenticación y un segundo código. Actívala desde el menú de tu perfil con un código QR y guarda los diez códigos de recuperación; si alguien los necesita, los administradores pueden restablecer la configuración desde la ficha del usuario.

![Autenticación en dos pasos](../../docs_assets/images/Versions/Version10_1/two-factor-app.png)

[Más información: autenticación multifactor](../../Help/Information/MFA.md)

### Correo con Microsoft 365

Envía el correo de la aplicación mediante Microsoft 365 sin utilizar la contraseña de un usuario. Configura el envío con una aplicación de Microsoft Entra desde el asistente de instalación o los ajustes de la aplicación; puedes limitarlo a un buzón y recibir avisos sobre secretos que caducan o son rechazados.

![Correo con Microsoft 365](../../docs_assets/images/Versions/Version10_1/microsoft365-mail.png)

[Más información: correo con OAuth](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Atajos de teclado

Pulsa Ctrl+K para abrir favoritos y páginas recientes, y usa las flechas y Enter para elegir. En la skin 2026, / busca en la lista visible y ? muestra los atajos; ambos funcionan sin interferir al escribir, incluso con un diálogo o panel lateral abierto.

![Atajos de teclado](../../docs_assets/images/Versions/Version10_1/search-shortcuts.png)

[Más información: atajos de teclado](../../Help/Information/KeyboardShortcuts.md)

### Actualizaciones programadas

Programa, modifica o cancela actualizaciones para que se ejecuten en segundo plano a la hora que elijas. Flexygo prepara la versión con antelación y activa el modo de mantenimiento al empezar; al terminar, lo desactiva. Recibirás avisos cuando finalice o si algún problema impide completar la actualización.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

## Otras novedades

### Instalación y despliegue

- **Asesor de instalación:** compara la configuración con la calculadora de recursos y adapta las recomendaciones al espacio disponible. [Más información](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Calculadora de recursos:** recomienda los servidores necesarios según el uso previsto de la aplicación.
- **Exportación de proyectos:** elige si incluir el modelo de datos de una conexión y consulta qué SDK de .NET se usará. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Comprobación de disponibilidad:** el endpoint `/health` permite comprobar la aplicación y sus bases de datos.

### Actualizaciones

- **Revisión previa:** consulta problemas de base de datos, permisos necesarios y funcionalidades que se retirarán antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** se actualiza a sí mismo y completa preparaciones que superen el tiempo de espera habitual. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** la actualización sigue los pasos del asistente, termina con un resumen y permite revisar las diferencias personalizadas pendientes. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Preparación nocturna:** una tarea prepara en segundo plano la siguiente versión y registra el resultado. [Más información](../../1Deployment/3Updater/VersionManagement.md)

### Rendimiento y desarrollo

- **Carga más ágil:** páginas, módulos, procesos, llamadas a la API y listas reutilizan ajustes para abrirse antes.
- **Configuración en desarrollo:** los cambios se aplican en la siguiente solicitud sin recargar la caché.
- **Diseño de páginas:** coloca módulos con el botón derecho y cambia su distribución desde una barra más clara. [Más información](../../Help/Modules/ModuleManagement.md)
- **Menús en la skin 2026:** gestiona los nodos con el botón derecho y accede a sus opciones de edición y configuración. [Más información](../../Help/Administration/Skin2026.md)
- **Colecciones:** configura sus ajustes desde el banco de trabajo del objeto.
- **Código de desarrollo:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar C# 14.

### Interfaz e integraciones

- **Navegación de la skin 2026:** conserva mejor el contexto al actualizar o volver a una página. [Más información](../../Help/Administration/Skin2026.md)
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados.
- **Mapas:** elige Google, mapas abiertos o selección automática, sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Pantallas con MCP:** los asistentes conectados pueden trabajar con las pantallas de Flexygo si das tu aprobación. [Más información](../../Help/AIAssistants/2Reference.md)
- **Procesos con MCP:** los asistentes pueden seguir los procesos largos hasta que terminan. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizador:** la actualización espera a que terminen la parte web y la del servidor, y la página de versiones solo ofrece versiones posteriores a la instalada. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
    - **Instalación:** al reanudar una instalación se conserva el progreso y se indica qué bases de datos faltan. El asistente de objetos permite elegir el esquema en una base de datos nueva. [Más información](../../1Deployment/2ConfigWizard/Configuration.md)
    - **Configuración:** guardar un ajuste ya no se queda esperando con la caché desactivada, y la pantalla de ajustes ya no muestra las conexiones a bases de datos. El panel de control filtra bien por origen y por proyecto. [Más información](../../Help/Administration/AppSettings.md)
    - **Inicio de sesión:** el acceso con LDAP vuelve a comprobar la contraseña en el directorio, y las cuentas bloqueadas siguen bloqueadas al guardar el usuario. [Más información](../../Help/Information/Security.md)
    - **Listas, vistas y formularios:** todos los usuarios ven los mensajes de validación, las vistas admiten parámetros vacíos y cuentan bien los registros, y un kanban sin tablero muestra «Sin resultados». [Más información](../../Help/Modules/Kanban.md)
    - **Informes y procesos:** los informes de Crystal Reports funcionan con autenticación de Windows, y un proceso ya no aparece como completado si no ha podido usar un valor recibido.
    - **Tareas programadas y agendas:** las tareas se detienen bien al reiniciar la aplicación en IIS, y las agendas calculan bien las fechas.
    - **Interfaz:** los registros nuevos muestran su título, el distintivo cuenta todos los avisos y funciona el cuadro de búsqueda de Usuarios, Roles, Facultades y Perfiles. El recortador de imágenes y los esqueletos siguen el modo oscuro. [Más información](../../Help/Administration/Skin2026.md)
    - **Aplicaciones sin conexión:** al sincronizar se conservan los campos que la aplicación no ha recibido. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
    - **Integraciones:** las conexiones externas funcionan con las versiones actuales de MySQL. En SendinBlue (hoy Brevo) puedes añadir o quitar contactos de una lista indicando solo su correo. [Más información](../../Help/Connectors/SendinBlue.md)
    - **Seguridad:** se refuerzan los permisos por rol al leer y guardar registros, los orígenes permitidos de la WebAPI, el contenido de formularios y plantillas y la firma de PDF. [Más información](../../1Deployment/3Updater/SecurityChanges.md)
