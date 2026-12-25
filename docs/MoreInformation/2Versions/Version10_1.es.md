# Versión 10.1

Flexygo 10.1 facilita la gestión de actualizaciones y ofrece más visibilidad sobre la salud y los recursos de la aplicación. También actualiza la plataforma y amplía las herramientas para administrar, desarrollar e integrar tus aplicaciones.

## Lo más destacado

### Actualizaciones programadas

Programa, cambia o cancela una actualización para que se ejecute en segundo plano a la hora que elijas. La versión se prepara con antelación; durante la actualización, el modo de mantenimiento avisa a los usuarios y permite al administrador que la inició seguir trabajando.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos

Consulta en un único panel las alertas, recomendaciones, usuarios conectados, métricas y ajustes de la aplicación. También puedes revisar sugerencias para optimizarla, deshacer los índices sugeridos y consultar el registro de los cambios; está disponible para administradores y en el dashboard de la skin 2026.

![Salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de salud](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y actualiza los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala el Hosting Bundle de .NET 10 en el servidor; los productos creados con Flexygo también deben actualizarse con `flexygo-product update`.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: requisitos de .NET](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualización y despliegue

- **Comprobaciones previas:** el asistente revisa problemas de base de datos, permisos y funcionalidades que dejarán de estar disponibles antes de actualizar. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Tareas de actualización:** la preparación y las actualizaciones pueden continuar aunque superen el tiempo de espera habitual; el Actualizador también puede actualizarse a sí mismo. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker y Kestrel:** durante la actualización, los administradores pueden revisar y resolver diferencias personalizadas pendientes. [Más información](../../1Deployment/4Docker/index.md)
- **Comprobación de disponibilidad:** el endpoint `/health` permite comprobar si la aplicación y sus bases de datos están disponibles. [Más información](../../1Deployment/Architecture.md)
- **Requisitos para actualizar:** instala el Hosting Bundle de .NET 10 en IIS, adapta el código y las plantillas a jQuery 3, y usa SQL Server 2017 o posterior para la base de configuración. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)

### Configuración y administración

- **Valores de configuración:** completa valores, formatos, iconos y alternativas con datos de la página. [Más información](../../Help/Administration/AppSettings.md)
- **Ajustes de la aplicación:** los administradores pueden consultar y modificar los ajustes desde su pantalla de configuración. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra elementos por origen y objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Cambios de configuración:** en desarrollo, los cambios se aplican en la siguiente solicitud sin recargar la caché; también puedes ajustar cuánto duran las llamadas entre frontend y backend. [Más información](../../Help/Administration/AppSettings.md)

### Herramientas de desarrollo

- **Filtros de objetos:** crea y configura filtros desde el asistente de objetos, con sus propiedades y botones. [Más información](../../Help/Modules/ObjectFilters.md)
- **Diseño de páginas:** coloca módulos con el botón derecho o arrastrándolos, y cambia su distribución; el atajo Ctrl+Mayús+M requiere permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Generación de scripts:** crea scripts desde el acceso rápido, además del panel de control.
- **Diseñador de objetos:** configura los ajustes de una colección desde el banco de trabajo del objeto.
- **Compatibilidad de desarrollo:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar C# 14.

### Integraciones e inteligencia artificial

- **Correo con Microsoft 365:** envía correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Asistentes de IA:** pueden consultar vistas de datos con parámetros y validar sus valores según el tipo declarado. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP y pantallas:** los asistentes conectados por MCP pueden trabajar con pantallas de Flexygo si el usuario lo aprueba. [Más información](../../Help/AIAssistants/3Decisions.md)
- **Procedimientos almacenados:** aceptan parámetros vacíos como NULL y gestionan correctamente cambios de parámetros y datos de conexión. [Más información](../../Help/Programming/CustomStored.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico. [Más información](../../Help/Connectors/SendinBlue.md)

### Interfaz y navegación

- **Skin 2026:** incorpora atajos para buscar, consultar favoritos y páginas recientes, navegar y trabajar con registros. [Más información](../../Help/Administration/Skin2026.md)
- **Búsqueda de usuarios y permisos:** el cuadro de búsqueda funciona en las pestañas Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Menú de la skin 2026:** edítalo y adminístralo con el botón derecho. [Más información](../../Help/Administration/Skin2026.md)
- **Listas:** la búsqueda distingue entre filtrar la página actual y buscar en todos los resultados.

### Datos, documentos y mapas

- **Sincronización sin conexión:** recibe documentos e imágenes, conserva su categoría y aplica las eliminaciones realizadas desde el dispositivo. [Más información](../../Help/Modules/DocAndImageManager.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Exportación de proyectos:** al exportar un proyecto como producto, decide si incluyes el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Creación de tablas:** el asistente permite elegir el esquema al crear una tabla en una base de datos nueva.

### Seguridad y supervisión

- **Contenido seguro:** el contenido de formularios, listas y campos de edición se limpia para retirar código peligroso. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Permisos por rol:** las restricciones de visibilidad y edición del rol se aplican al consultar y guardar registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Supervisión del sistema:** mejora los avisos cuando las tareas de limpieza están desactivadas o las copias de seguridad son antiguas. [Más información](../../Help/Administration/HealthPanel.md)
- **Alertas de conexión y mantenimiento:** los avisos indican si WebSocket está bloqueado y quién activó el modo de mantenimiento. [Más información](../../MoreInformation/3DidYouKnow/MaintenanceMode.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizador:** se corrigen la carga de estilos y la conexión tras actualizar, y se mantienen los archivos disponibles sin reiniciar la aplicación. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
    - **Configuración:** se corrigen el acceso a los ajustes, su guardado, la telemetría, los marcadores y el arranque con ajustes de solo lectura. [Más información](../../Help/Administration/AppSettings.md)
    - **Instalación y despliegue:** se solucionan problemas al detectar bases de datos y paquetes, desplegar sobre bases existentes y arrancar en IIS. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Filtros y vistas:** vuelven a funcionar los filtros con fechas, valores especiales o vacíos, y se corrigen recuentos y parámetros de vistas. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Formularios y listas:** se corrigen el redimensionado de campos, los filtros y permisos de impresión, la exportación segura y la presentación de valores.
    - **Herramientas de desarrollo:** se solucionan problemas al iniciar proyectos, reabrir páginas con scripts y confirmar cambios desde clientes MCP. [Más información](../../2ProductDevelopment/MCP/4Tools.md)
    - **Informes y tareas:** se corrigen los informes relacionados, la conexión con Crystal Reports y el cálculo de fechas y paradas de tareas programadas.
    - **Inicio de sesión:** se corrigen el acceso sin conexión con Microsoft, los códigos SMS y la validación de contraseñas LDAP.
    - **Integraciones e IA:** se corrigen búsquedas sin conexión, valores predeterminados, webhooks y MCP; los asistentes respetan los filtros y permisos del usuario. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Seguridad:** se corrigen problemas de acceso, protección de datos y validación de permisos en registros, WebAPI y MCP. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)

## Obsoleto

- **Actualizador:** Instala el Hosting Bundle de .NET 10 en tus servidores IIS antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **Despliegue:** Desde la 10.1 Flexygo usa jQuery 3 en lugar de jQuery 2.2.4: adapta el JavaScript y las plantillas de tu proyecto antes de actualizar, porque algunas cosas fallan desde el primer día. La vuelta a jQuery 2.2.4 desaparece en la 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Requisitos del sistema:** La base de datos de configuración requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md)
