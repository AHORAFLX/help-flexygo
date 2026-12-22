# Versión 10.1

Flexygo 10.1 incorpora actualizaciones programadas y un panel para consultar la salud y los recursos de la aplicación. También actualiza la plataforma a .NET 10 y amplía las herramientas para configurar, desplegar e integrar tus aplicaciones.

## Lo más destacado

### Actualizaciones programadas

Programa una actualización para que se ejecute en segundo plano a la hora que elijas, o modifica o cancela la programación desde la información de versión. La aplicación activa el modo mantenimiento durante el proceso y avisa a los administradores cuando termina.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Panel de salud y recursos

Consulta en un mismo panel las alertas, recomendaciones, usuarios conectados y métricas de la aplicación, junto con sus ajustes y sugerencias de optimización. Los cambios quedan registrados y puedes deshacer los índices sugeridos. Está disponible para administradores y en el dashboard de la skin 2026.

![Panel de salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de salud](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y renueva los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala el Hosting Bundle de .NET 10 en el servidor. Los productos creados con Flexygo también deben actualizarse con `flexygo-product update`.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: instalar .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones

- **Revisión previa:** consulta problemas de base de datos, permisos y posibles efectos de las funciones que se retirarán antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Proceso de actualización:** el Actualizador puede actualizarse a sí mismo, completar preparaciones largas y guiar las actualizaciones en Docker hasta mostrar un resumen. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Preparación automática:** puedes preparar cada noche la siguiente versión en segundo plano y consultar el resultado de la tarea. [Más información](../../1Deployment/3Updater/VersionManagement.md)

### Instalación y despliegue

- **Comprobación de disponibilidad:** el endpoint `/health` permite revisar si la aplicación y sus bases de datos están disponibles.
- **Recursos de despliegue:** el asesor compara la configuración y el espacio disponible con las recomendaciones de la calculadora, que también estima los servidores necesarios.
- **Exportación de productos:** al exportar un proyecto puedes elegir si incluir el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Actualización en Docker:** la guía explica cómo actualizar mediante imágenes y conservar las personalizaciones de la página de mantenimiento. [Más información](../../1Deployment/3Updater/DockerUpdate.md)

### Configuración y administración

- **Valores y formatos:** la configuración permite completar valores de páginas, listas y menús, y dar formato a los datos. [Más información](../../Help/Templates/Formats.md)
- **Panel de control:** separa los elementos por origen y organiza los objetos y las colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Ajustes de la aplicación:** los administradores pueden consultar y modificar los ajustes desde su pantalla de configuración. [Más información](../../Help/Administration/AppSettings.md)
- **Configuración en desarrollo:** los cambios se aplican en la siguiente solicitud sin recargar la caché; también puedes ajustar cuánto esperan las llamadas del frontend al backend. [Más información](../../1Deployment/2ConfigWizard/AppSettingsReference.md)

### Herramientas de desarrollo

- **Asistente de objetos:** crea y configura filtros con sus propiedades y botones, y selecciona el esquema al crear una tabla en una base de datos nueva. [Más información](../../Help/Modules/ObjectFilters.md)
- **Diseño de módulos:** coloca módulos con el botón derecho o arrastrándolos, cambia su distribución y usa Ctrl+Mayús+M si tienes permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Accesos de desarrollo:** genera scripts desde el acceso rápido y configura los ajustes de una colección desde el banco de trabajo del objeto.
- **Código y scripts:** los procesos integrados y las vistas recompiladas pueden usar C# 14; los scripts respetan la cultura del usuario y permiten esperar procesos.
- **Exportación de proyectos:** consulta qué SDK de .NET se utilizará y recibe un aviso si es demasiado antiguo. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Integraciones e inteligencia artificial

- **Correo con Microsoft 365:** envía correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedimientos y datos:** los procedimientos almacenados admiten parámetros vacíos como NULL, y los procedimientos JSON aceptan claves numéricas y GUID al guardar objetos.
- **Brevo:** añade o quita contactos de una lista indicando solo su dirección de correo. [Más información](../../Help/Connectors/SendinBlue.md)
- **Asistentes de IA:** pueden consultar vistas con parámetros y validar los valores según el tipo declarado. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP y pantallas:** los asistentes conectados por MCP pueden trabajar con las pantallas de Flexygo, previa aprobación del usuario. [Más información](../../Help/AIAssistants/3Decisions.md)

### Interfaz y navegación

- **Skin 2026:** incorpora atajos para buscar, navegar, trabajar con registros y acceder a opciones de diseño; la búsqueda también funciona en Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Menú de la skin 2026:** puedes editarlo y administrarlo con el botón derecho. [Más información](../../Help/Administration/Skin2026.md)
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar entre todos los resultados.
- **Navegación y modo oscuro:** la skin 2026 mejora la continuidad al actualizar o volver a una página y adapta al modo oscuro el recortador de imágenes y las vistas de esqueletos. [Más información](../../Help/Administration/Skin2026.md)

### Datos, procesos e informes

- **Parámetros de proceso:** los parámetros ocultos o bloqueados conservan sus valores y avisan si necesitan un registro que no está disponible.
- **Validación de formularios:** los errores muestran sus traducciones en lugar de limitarse al mensaje de campo obligatorio. [Más información](../../Help/Programming/FormValidators.md)
- **Informes:** exporta informes y listados a Excel a la vez sin que se mezclen los archivos; el diseñador ofrece más textos traducidos.
- **Botones de proceso:** los botones genéricos pueden mostrarse sin icono.

### Rendimiento y seguridad

- **Carga más rápida:** páginas, módulos, procesos, configuración y varias pantallas reutilizan definiciones y cargan con mayor rapidez.
- **Actualización de la base de datos:** muestra el avance de sus fases y tablas.
- **Protección de contenido:** formularios, registros, listas y popovers protegen el contenido para evitar que se ejecute código no deseado.
- **Seguridad y roles:** los instaladores ya no incluyen credenciales locales de prueba; las restricciones de visibilidad y edición también se aplican al consultar y guardar registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Configuración y Actualizador:** vuelven a funcionar correctamente los permisos, el guardado inmediato de ajustes, la telemetría y la carga de las descripciones de objetos.
    - **Instalación y despliegue:** se corrigen la detección y reutilización de bases de datos, la selección del origen de paquetes y el inicio en IIS y tras actualizar.
    - **Inicio de sesión:** vuelven a funcionar el acceso sin conexión con Microsoft, la verificación por SMS y la validación de contraseñas LDAP.
    - **Integraciones y WebAPI:** se corrigen los valores predeterminados al crear registros, las conexiones MySQL, los webhooks y la aplicación de permisos, orígenes y procesos permitidos. [Más información](../../Help/Programming/WebAPISecurity.md)
    - **Inteligencia artificial:** los asistentes respetan filtros, permisos e idioma al consultar datos, y muestran avisos cuando la aplicación no está disponible. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Interfaz:** se corrigen la reconexión tras un proxy HTTPS, la navegación, los avisos, los menús y la carga de páginas, también en instalaciones Linux y Docker.
    - **Formularios, filtros y listas:** vuelven a funcionar el redimensionado de campos, los valores con comillas o tildes, los filtros de fecha y la aplicación de condiciones y permisos.
    - **Informes, vistas y procesos:** se corrigen los informes relacionados, Crystal Reports con autenticación de Windows, los parámetros vacíos y las agendas.
    - **Seguridad:** se corrigen vulnerabilidades en dependencias, la protección de datos sensibles, el acceso a Swagger sin iniciar sesión y la renovación de sesiones MCP de cuentas bloqueadas. [Más información](../../MoreInformation/4Security/VulnerabilityManagement.md)

## Obsoleto

- **Runtime:** instala ASP.NET Core 10 antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery 2.2.4:** adapta tus proyectos a jQuery 3 antes de que Flexygo retire jQuery 2.2.4 en la versión 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Diseñador GIPE:** deja de estar disponible; gestiona los flujos de trabajo desde la página de edición genérica.
