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

Flexygo pasa a .NET 10 y actualiza componentes del servidor y del navegador para reducir vulnerabilidades conocidas. Antes de actualizar, instala en el servidor el Hosting Bundle de .NET 10; si desarrollas productos con Flexygo, actualízalos también con `flexygo-product update`.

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

- **Asesor de instalación:** comprueba la compatibilidad con SQL Server y adapta las recomendaciones de recursos al espacio disponible. [Más información](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Calculadora de recursos:** recomienda los servidores necesarios según el uso previsto de la aplicación.
- **Despliegue Docker:** la actualización sigue los pasos del asistente, muestra un resumen y permite revisar diferencias personalizadas pendientes. [Más información](../../1Deployment/4Docker/index.md)
- **Exportación de proyectos:** elige si incluir el modelo de datos de una conexión y consulta qué SDK de .NET se usará. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Comprobación de disponibilidad:** el endpoint `/health` permite comprobar la aplicación y sus bases de datos.

### Actualizaciones

- **Revisión previa:** consulta problemas de base de datos, permisos necesarios y funcionalidades que se retirarán antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo y completar preparaciones que superen el tiempo de espera habitual. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** las actualizaciones siguen el flujo del asistente y terminan con un resumen del resultado. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Preparación nocturna:** una tarea prepara en segundo plano la siguiente versión y registra el resultado. [Más información](../../1Deployment/3Updater/VersionManagement.md)

### Configuración y rendimiento

- **Ajustes de la aplicación:** los administradores pueden consultarlos y modificarlos desde su pantalla de configuración. [Más información](../../Help/Administration/AppSettings.md)
- **Valores de página:** los menús, las listas y otros datos configurados pueden completarse con los valores y formatos de la página.
- **Panel de control:** filtra elementos por origen, y objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Configuración en desarrollo:** los cambios se aplican en la siguiente solicitud sin recargar la caché.
- **Carga más ágil:** páginas, módulos, procesos, llamadas a la API y listas reutilizan ajustes para abrirse antes.

### Desarrollo y personalización

- **Filtros de objetos:** créalos y configúralos desde el asistente de objetos con sus propiedades y botones. [Más información](../../Help/Modules/ObjectFilters.md)
- **Asistente de objetos:** selecciona el esquema al crear una tabla en una base de datos nueva.
- **Diseño de páginas:** coloca módulos con el botón derecho o arrastrándolos, y cambia su distribución desde una barra más clara. [Más información](../../Help/Modules/ModuleManagement.md)
- **Menús en la skin 2026:** gestiona los nodos con el botón derecho y accede a sus opciones de edición y configuración. [Más información](../../Help/Administration/Skin2026.md)
- **Código de desarrollo:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar C# 14.
- **Colecciones:** configura sus ajustes desde el banco de trabajo del objeto.

### Interfaz y navegación

- **Atajos de la skin 2026:** navega, trabaja con registros y accede a opciones de diseño mediante el teclado. [Más información](../../Help/Administration/Skin2026.md)
- **Búsqueda de administración:** la skin 2026 incorpora un cuadro de búsqueda en Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Navegación de la skin 2026:** conserva mejor el contexto al actualizar o volver a una página. [Más información](../../Help/Administration/Skin2026.md)
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados.
- **Proxy HTTPS:** vuelve a estar disponible la recarga de páginas tras reiniciar la aplicación. [Más información](../../1Deployment/6ReverseProxy/index.md)
- **Modo oscuro:** el recortador de imágenes y las vistas de esqueletos de la skin 2026 se adaptan a este modo. [Más información](../../Help/Administration/Skin2026.md)

### Seguridad y acceso

- **Verificación por SMS:** los usuarios pueden recibir y volver a solicitar códigos durante el inicio de sesión.
- **Contenido protegido:** los formularios, las plantillas y los campos de edición impiden que su contenido ejecute código. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Restricciones por rol:** las reglas de edición también se aplican a los valores guardados, y los filtros de visibilidad al leer registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Firma de PDF:** la firma de documentos queda protegida frente a una vulnerabilidad de seguridad.
- **Token de WebAPI:** puedes solicitarlo con el correo electrónico, además del nombre de usuario. [Más información](../../Help/Programming/WebAPI.md)

### Integraciones e inteligencia artificial

- **MCP:** los totales, recuentos y sumas respetan los permisos de cada usuario; también puedes seguir procesos largos. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
- **Asistentes de IA:** consultan vistas de datos con parámetros y validan los valores según el tipo esperado. [Más información](../../Help/AIAssistants/2Reference.md)
- **Pantallas con MCP:** los asistentes conectados pueden trabajar con las pantallas de Flexygo si das tu aprobación. [Más información](../../Help/AIAssistants/2Reference.md)
- **Webhooks:** devuelven el resultado de los procesos y conservan las solicitudes firmadas. [Más información](../../Help/Programming/ApprovalsAndWebhooks.md)
- **Brevo:** añade contactos a una lista o elimínalos indicando solo su correo electrónico. [Más información](../../Help/Connectors/SendinBlue.md)

### Aplicaciones y datos

- **Sincronización sin conexión:** descarga documentos e imágenes, respeta categorías y filtros, y refleja las eliminaciones hechas en el dispositivo. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Sincronización de datos:** conserva los campos que no se han recibido desde una aplicación sin conexión. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Mapas:** elige Google, mapas abiertos o selección automática, sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Paneles kanban:** muestran «Sin resultados» si no existe el registro del tablero, en lugar de quedarse cargando. [Más información](../../Help/Modules/Kanban.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizador:** las actualizaciones esperan a que terminen las partes web y del servidor, ofrecen versiones posteriores y ya no se bloquean por copias comprimidas no admitidas. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
    - **Configuración y bases de datos:** vuelven a funcionar el guardado, la telemetría y la lectura del estado; se corrigen también la recuperación, las comprobaciones y las conexiones. [Más información](../../Help/Administration/AppSettings.md)
    - **Instalación y despliegue:** se recupera el progreso al reanudar instalaciones y se corrigen el inicio en IIS, las actualizaciones Docker y el despliegue sobre bases de datos existentes. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Formularios, filtros y vistas:** vuelven a funcionar validaciones, búsquedas con caracteres especiales, parámetros vacíos, campos redimensionables y listas con filtros y ordenación. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Desarrollo:** se corrigen scripts, proyectos de la plantilla 10.1, guardado de widgets y administración de páginas en SQL Server 2017 y 2019. [Más información](../../2ProductDevelopment/2Template.md)
    - **Informes y procesos:** los informes relacionados usan el registro y los filtros correctos; se corrigen también la autenticación de Windows y varios parámetros de procesos. [Más información](../../Help/Programming/Events.md)
    - **Inicio de sesión y aplicaciones sin conexión:** se corrigen el acceso con Microsoft, LDAP y la gestión de errores de credenciales y conexión. [Más información](../../Help/OfflineApp/AccessandDescription.md)
    - **Integraciones e IA:** se corrigen permisos, filtros y procesos en WebAPI y MCP, las conexiones a MySQL y las consultas de asistentes de IA. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Interfaz y listas:** se corrigen la carga de páginas y listas, los títulos de registros, los avisos, las búsquedas en desplegables y la presentación de módulos. [Más información](../../Help/Administration/Skin2026.md)
    - **Seguridad:** se corrigen vulnerabilidades, accesos a Swagger y WebAPI, protección de conexiones y restricciones de origen; las cuentas bloqueadas siguen sin poder conectarse. [Más información](../../Help/Programming/WebAPISecurity.md)
