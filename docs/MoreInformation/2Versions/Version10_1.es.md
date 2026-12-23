# Versión 10.1

Flexygo 10.1 actualiza la plataforma a .NET 10 y facilita la gestión de actualizaciones, el despliegue y la supervisión de las aplicaciones. También incorpora herramientas para trabajar con más seguridad y agilidad, tanto en la administración como en el desarrollo.

## Lo más destacado

### Actualizaciones programadas

Programa una actualización para que se ejecute en segundo plano a la hora que elijas, o modifica y cancela la programación desde la información de versión. La aplicación activa el modo de mantenimiento durante el proceso y vuelve a estar disponible al terminar; los administradores reciben avisos por correo y en la campana.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos

Consulta desde un único panel las alertas, recomendaciones, usuarios conectados y métricas de la aplicación, junto con sus ajustes y sugerencias de optimización. Puedes revisar los cambios registrados y deshacer los índices sugeridos. Está disponible para administradores y en el dashboard de la skin 2026.

![Salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: salud de la aplicación](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y renueva los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala .NET 10 Hosting Bundle en el servidor. Los productos creados con Flexygo también deben actualizarse; las compilaciones se detienen si detectan paquetes con vulnerabilidades críticas o altas.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: requisitos de .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones e instalación

- **Comprobaciones previas:** consulta los problemas de base de datos, los permisos necesarios y los efectos de las funciones que se retirarán antes de confirmar una actualización. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo y completar preparaciones largas; además, comprueba más rápido las tablas y la copia de configuración. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Preparación nocturna:** prepara en segundo plano la siguiente versión y registra el resultado de la tarea.
- **Docker:** la actualización sigue un asistente con un resumen final; la guía explica el uso de imágenes y cómo conservar las personalizaciones de mantenimiento. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Instalaciones más ágiles:** las instalaciones y actualizaciones cargan antes las traducciones, los datos estáticos y otros contenidos.

### Despliegue y recursos

- **Estado del servicio:** el endpoint `/health` permite comprobar si la aplicación y sus bases de datos están disponibles.
- **Asesor de instalación:** compara la configuración y el espacio disponible con las recomendaciones de la calculadora de recursos. [Más información](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Dimensionamiento:** calcula los servidores recomendados según las características de uso del despliegue.
- **Exportación de productos:** al exportar un proyecto, puedes decidir si incluir el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Configuración y administración

- **Valores dinámicos:** la configuración puede completar los datos de una página con valores, formatos y expresiones.
- **Panel de control:** filtra elementos por origen y objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Cambios de configuración:** en desarrollo se aplican en la siguiente solicitud, sin recargar la caché. [Más información](../../Help/Administration/AppSettings.md)
- **Ajustes de la aplicación:** los administradores pueden consultar y modificar los ajustes desde su pantalla; también pueden configurar cuánto duran las llamadas entre frontend y backend. [Más información](../../Help/Administration/AppSettings.md)

### Herramientas de desarrollo

- **Filtros:** crea y configura filtros desde el asistente de objetos, con las propiedades y los botones necesarios. [Más información](../../Help/Modules/ObjectFilters.md)
- **Tablas:** el asistente permite seleccionar el esquema al crear una tabla en una base de datos nueva.
- **Diseño de páginas:** coloca módulos con el botón derecho o arrastrándolos, cambia la distribución y usa Ctrl+Mayús+M si tienes permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Scripts:** genéralos desde el acceso rápido y haz que respeten la cultura del usuario o esperen a que terminen los procesos.
- **Colecciones:** configura sus ajustes desde el banco de trabajo del objeto.

### Integraciones e inteligencia artificial

- **Microsoft 365:** envía los correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedimientos almacenados:** admiten parámetros vacíos como NULL y evitan errores al actualizar parámetros o mostrar datos sensibles de conexión. [Más información](../../Help/Programming/CustomStored.md)
- **Procedimientos JSON:** los objetos admiten claves numéricas y GUID al insertarse o modificarse. [Más información](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico. [Más información](../../Help/Connectors/SendinBlue.md)
- **Asistentes de IA:** consultan vistas de datos con parámetros y validan los valores según el tipo declarado; mediante MCP pueden trabajar con pantallas de Flexygo si el usuario lo aprueba. [Más información](../../Help/AIAssistants/2Reference.md)

### Interfaz y experiencia de uso

- **Skin 2026:** incorpora atajos para buscar, navegar, trabajar con registros y acceder a opciones de diseño. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Búsqueda en administración:** en la skin 2026, el cuadro de búsqueda funciona en las pestañas Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Menú:** en la skin 2026 puedes editarlo y administrarlo con el botón derecho; al arrastrar, solo se selecciona si empiezas sobre el mismo elemento. [Más información](../../Help/Administration/Skin2026.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados.

### Seguridad y control

- **Contenido seguro:** el contenido de formularios, listas y campos de edición se limpia para retirar código peligroso. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Permisos por rol:** las restricciones de visibilidad y edición se aplican al consultar y guardar registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Instaladores:** ya no incluyen la configuración de pruebas con credenciales locales.
- **Supervisión:** mejora los avisos sobre tareas de limpieza desactivadas y copias de seguridad antiguas.

### Rendimiento y compatibilidad

- **Carga de pantallas:** páginas, módulos y procesos abren más rápido al reutilizar sus definiciones en memoria.
- **Actualización de bases de datos:** la configuración y varias pantallas cargan más rápido, y el avance muestra sus fases y tablas.
- **jQuery 3:** Flexygo pasa a esta versión y ofrece ayuda para localizar código antiguo antes de adaptar los proyectos. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **.NET:** los proyectos exportados indican qué SDK se utilizará y avisan si es demasiado antiguo; los procesos integrados y las vistas recompiladas pueden usar C# 14. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Configuración:** se corrigen el acceso y guardado de ajustes, el arranque con ajustes de solo lectura, la protección de conexiones y el envío de datos de diagnóstico.
    - **Instalación y despliegue:** se corrigen la detección de bases de datos, la selección de paquetes, el despliegue sobre una base existente y el inicio en IIS, Linux y Docker.
    - **Filtros y vistas:** vuelven a funcionar los valores con comillas, tildes o llaves, las fechas en distintas zonas horarias y los parámetros vacíos.
    - **Formularios y listas:** se corrigen el diseñador, los filtros y permisos de impresión, los valores dependientes, las exportaciones y la presentación de caracteres especiales.
    - **Desarrollo:** vuelven a funcionar los proyectos de la plantilla 10.1, los scripts de página y las herramientas de creación y actualización de registros.
    - **Informes y procesos:** se corrigen los informes relacionados y de Crystal Reports, además de los procesos con claves compuestas y parámetros ocultos.
    - **Inicio de sesión:** se recuperan el acceso con Microsoft en la aplicación sin conexión, los códigos SMS y la validación de contraseñas LDAP.
    - **Integraciones e IA:** se corrigen los valores predeterminados, las solicitudes firmadas, las sesiones MCP, los permisos y filtros de asistentes, y las conexiones MySQL.
    - **Interfaz:** se corrigen la reconexión tras un proxy HTTPS, la carga después de un inicio concurrido, los avisos, los módulos y varias vistas.
    - **Seguridad y tareas:** se corrigen vulnerabilidades, el control de orígenes y procesos de WebAPI y MCP, las restricciones de acceso y el cálculo y cierre de tareas programadas.

## Obsoleto

- **jQuery:** jQuery 2.2.4 se retirará en Flexygo 10.2; adapta tus proyectos a jQuery 3. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Diseñador GIPE:** deja de estar disponible; gestiona los flujos de trabajo desde la página de edición genérica.
