# Versión 10.1

Flexygo 10.1 actualiza la plataforma a .NET 10 y renueva el proceso de actualización, con más opciones para planificar y comprobar cada cambio. También reúne nuevas herramientas de administración, mejoras para desarrollar e integrar aplicaciones y una interfaz más ágil.

## Lo más destacado

### Actualizaciones programadas

Programa, cambia o cancela una actualización para que se ejecute en segundo plano a la hora que elijas. Antes de empezar puedes revisar la acción y ver una vista previa; durante la actualización se activa el modo de mantenimiento, y los administradores reciben avisos al inicio y al terminar.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Panel de salud y recursos

Consulta desde un único panel las alertas, recomendaciones, usuarios conectados y métricas de la aplicación, junto con sus ajustes y sugerencias de optimización. Los cambios quedan registrados y puedes deshacer los índices sugeridos. Está disponible para administradores y desde el dashboard de la skin 2026.

![Panel de salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de salud](../../Help/Administration/HealthPanel.md)

### Flexygo con .NET 10

Flexygo pasa a .NET 10 y renueva los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala el Hosting Bundle de .NET 10 en el servidor IIS; los productos también deben actualizarse y no podrán compilarse si tienen paquetes con vulnerabilidades críticas o altas.

![Flexygo con .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: requisitos de .NET](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualización y despliegue

- **Comprobaciones previas:** consulta problemas de base de datos, permisos, funcionalidades que se retirarán y posibles efectos antes de confirmar la actualización. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo, completar preparaciones largas y preparar cada noche la siguiente versión, con el resultado de la tarea registrado. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** un asistente guía la actualización y muestra un resumen final; la ayuda explica el uso de imágenes y cómo conservar las personalizaciones de la página de mantenimiento. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Comprobación de disponibilidad:** el endpoint `/health` permite verificar si la aplicación y sus bases de datos están disponibles.
- **Recursos de despliegue:** el asesor compara la instalación con las recomendaciones de la calculadora, que estima los servidores necesarios según el uso previsto.
- **Exportación de productos:** al exportar un proyecto, puedes decidir si incluyes el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Requisitos de actualización:** adapta el JavaScript y las plantillas a jQuery 3 antes de actualizar; la base de datos de configuración requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/3Updater/JQuery3.md)

### Configuración y administración

- **Valores de configuración:** completa valores, formatos, iconos y alternativas con datos de la página. [Más información](../../Help/Administration/AppSettings.md)
- **Ajustes de la aplicación:** los administradores pueden consultarlos y modificarlos desde su pantalla de configuración. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra los elementos por origen, y los objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Cambios de configuración:** en desarrollo, se aplican en la siguiente solicitud sin recargar la caché; también puedes definir cuánto duran las llamadas entre frontend y backend. [Más información](../../Help/Administration/AppSettings.md)
- **Correo con Microsoft 365:** envía correos de la aplicación sin usar la contraseña de una persona. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Herramientas de desarrollo

- **Filtros de objetos:** créalos y configúralos desde el asistente de objetos con sus propiedades y botones. [Más información](../../Help/Modules/ObjectFilters.md)
- **Diseño de módulos:** coloca módulos con el botón derecho o arrastrándolos, cambia la distribución y usa el atajo Ctrl+Mayús+M si tienes permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Creación de tablas:** al crear una tabla en una base de datos nueva, el asistente permite elegir el esquema.
- **Scripts:** genéralos también desde el acceso rápido, respeta la cultura del usuario y permite esperar a que terminen los procesos.
- **Diseño de objetos:** configura los ajustes de una colección desde el banco de trabajo del objeto; los procesos integrados y las vistas recompiladas pueden usar C# 14.
- **Exportación de proyectos:** consulta qué SDK de .NET se usará y recibe un aviso si es demasiado antiguo. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Integraciones e inteligencia artificial

- **Asistentes de IA:** consultan vistas de datos con parámetros y validan los valores según el tipo declarado. [Más información](../../Help/AIAssistants/2Reference.md)
- **Pantallas de Flexygo y MCP:** los asistentes conectados pueden trabajar con ellas, siempre con la aprobación del usuario. [Más información](../../Help/AIAssistants/3Decisions.md)
- **Procedimientos almacenados:** admiten parámetros vacíos como NULL y evitan errores al actualizar parámetros o mostrar contraseñas de conexión. [Más información](../../Help/Programming/CustomStored.md)
- **Procedimientos JSON:** los objetos guardados admiten claves numéricas y GUID al insertarse o modificarse. [Más información](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico.

### Interfaz y navegación

- **Búsqueda en la skin 2026:** el cuadro de búsqueda funciona en las pestañas Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Atajos de la skin 2026:** accede más rápido a la búsqueda, los favoritos, las páginas recientes, la navegación y los registros. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Menú:** en la skin 2026 puedes editarlo y administrarlo con el botón derecho; al arrastrar, solo se selecciona si empiezas sobre el mismo elemento. [Más información](../../Help/Administration/Skin2026.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **jQuery 3:** Flexygo deja atrás jQuery 2.2.4; adapta el código antiguo de tu proyecto. [Más información](../../1Deployment/3Updater/JQuery3.md)

### Datos, formularios y trabajo sin conexión

- **Documentos e imágenes offline:** la sincronización los recibe, conserva su categoría y aplica las eliminaciones hechas en el dispositivo. [Más información](../../Help/Modules/DocAndImageManager.md)
- **Parámetros de procesos:** los parámetros ocultos o bloqueados conservan sus valores y avisan si necesitan un registro que no está disponible.
- **Validación de formularios:** los errores muestran sus traducciones y no solo el aviso de campo obligatorio. [Más información](../../Help/Programming/FormValidators.md)
- **Vistas:** los campos que no son necesarios en la leyenda de la agenda dejan de ser obligatorios. [Más información](../../Help/Modules/SchedulerCalendar.md)

### Seguridad y mantenimiento

- **Contenido de formularios:** el contenido de formularios, listas y campos de edición se limpia para retirar código peligroso. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Permisos de rol:** las restricciones de visibilidad y edición se aplican al consultar y guardar registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Avisos de supervisión:** se mejoran las notificaciones de tareas de limpieza desactivadas y de copias de seguridad antiguas.
- **Correo automático:** los mensajes se identifican para evitar respuestas automáticas y tickets duplicados.

### Rendimiento e informes

- **Carga de páginas y procesos:** sus definiciones se reutilizan en memoria para abrirlos más rápido.
- **Instalación y actualización:** cargan más rápido las traducciones, los datos estáticos y otros contenidos; la actualización de la base de datos muestra el avance por fases y tablas. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Exportaciones a Excel:** exporta informes y listados a la vez sin que se mezclen los archivos.
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar entre todos los resultados.

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Configuración:** el acceso, los ajustes, las actualizaciones y los asistentes de IA respetan la configuración definida; guardar vuelve a ser inmediato con la caché desactivada. [Más información](../../Help/Administration/AppSettings.md)
    - **Despliegue e instalación:** la aplicación encuentra sus archivos tras actualizarse y arranca en IIS con configuraciones ASP.NET heredadas; los asistentes reconocen las bases de datos existentes y distinguen las ausentes de los errores de credenciales. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Inicio de sesión:** vuelven a funcionar el acceso con Microsoft en la aplicación offline, la verificación por SMS y la validación de contraseñas mediante LDAP.
    - **Interfaz:** se recuperan la reconexión tras un proxy HTTPS y el funcionamiento de páginas, menús y vistas tras inicios con mucha actividad; también se corrigen avisos, títulos y elementos duplicados. [Más información](../../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md)
    - **Formularios y filtros:** vuelven a funcionar el redimensionado de campos, las búsquedas con comillas, tildes o llaves y los filtros de fecha con la zona horaria correcta. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Listas y vistas:** se corrigen filtros y permisos de impresión, valores con signos de dólar, condiciones adicionales y contenido en la skin 2026; las exportaciones muestran los valores como texto.
    - **Integraciones y WebAPI:** vuelven a aplicarse valores predeterminados y solicitudes firmadas; WebAPI y MCP respetan los orígenes permitidos y ejecutan cada proceso solo sobre su objeto. [Más información](../../Help/Programming/WebAPISecurity.md)
    - **Inteligencia artificial:** los asistentes respetan filtros, ordenación, permisos e idioma al consultar datos, y pueden avisar cuando el servidor deja de estar disponible. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Seguridad:** se corrigen problemas de inicio de sesión, datos sensibles en registros, sesiones MCP de cuentas bloqueadas, contenido de Swagger sin autenticar y vulnerabilidades en dependencias. [Más información](../../MoreInformation/4Security/VulnerabilityManagement.md)
    - **Informes, procesos y tareas:** se corrigen informes relacionados y de Crystal Reports, procesos con claves compuestas, parámetros vacíos y cálculos de agenda; las tareas se detienen correctamente al reiniciar o actualizar en IIS.

## Obsoleto

- **IIS:** instala el Hosting Bundle de .NET 10 antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md) [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** adapta el JavaScript y las plantillas del proyecto a jQuery 3 antes de actualizar; la opción de volver a jQuery 2.2.4 desaparecerá en la versión 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md) [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Base de datos de configuración:** necesitas SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md) [Más información](../../1Deployment/SystemRequirements.md)
