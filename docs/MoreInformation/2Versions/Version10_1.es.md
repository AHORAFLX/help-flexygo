# Versión 10.1

Flexygo 10.1 incorpora actualizaciones programadas y un panel para consultar la salud y los recursos de la aplicación. También actualiza la plataforma a .NET 10 e incluye mejoras para el despliegue, el desarrollo y el uso diario.

## Lo más destacado

### Programa las actualizaciones

Programa una actualización para que se ejecute en segundo plano a la hora que elijas, o modifica y cancela una ya prevista. La versión se prepara antes; durante la instalación, el modo mantenimiento avisa a los usuarios y, al terminar, la aplicación vuelve a estar disponible.

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos

Consulta alertas, recomendaciones, usuarios conectados y métricas desde un único panel, junto con ajustes y sugerencias para optimizar la aplicación. Los cambios quedan registrados y puedes deshacer los índices sugeridos. Está disponible para administradores y desde el dashboard de la skin 2026.

[Más información: salud de la aplicación](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y actualiza los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala .NET 10 Hosting Bundle en el servidor. Los productos creados con Flexygo también deben actualizarse, y la compilación se detendrá si detecta paquetes con vulnerabilidades críticas o altas.

[Más información: requisitos de .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones

- **Comprobaciones previas:** consulta problemas de base de datos, permisos necesarios y funcionalidades que podrían retirarse antes de confirmar la actualización. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo y completar preparaciones largas; además, acelera algunas comprobaciones y amplía los idiomas de la precarga. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** sigue un asistente de actualización con resumen final; la guía explica el uso de imágenes y conserva las personalizaciones de la página de mantenimiento. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Preparación nocturna:** prepara en segundo plano la siguiente versión y registra el resultado de la tarea.

### Configuración y administración

- **Valores de configuración:** admite valores dinámicos, formatos y expresiones al completar los datos de una página. [Más información](../../1Deployment/2ConfigWizard/Configuration.md)
- **Panel de control:** filtra elementos por origen y objetos y colecciones por proyecto; los cambios de configuración en desarrollo se aplican en la siguiente solicitud. [Más información](../../Help/Administration/ControlPanel.md)
- **Ajustes de la aplicación:** los administradores pueden consultar y modificar los ajustes desde su pantalla; también puedes configurar cuánto duran las llamadas al backend. [Más información](../../Help/Administration/AppSettings.md)
- **Correo con Microsoft 365:** envía los correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Instalación y despliegue

- **Estado de la aplicación:** el endpoint `/health` permite comprobar si la aplicación y sus bases de datos están disponibles.
- **Recursos del despliegue:** el asesor de instalación compara la configuración y el espacio disponible con las recomendaciones de la calculadora de recursos. [Más información](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Tamaño del despliegue:** calcula los servidores recomendados según las características de uso. [Más información](../../1Deployment/SystemRequirements.md)
- **Exportación de productos:** al exportar un proyecto, puedes elegir si incluir el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Herramientas de desarrollo

- **Filtros:** crea y configura filtros desde el asistente de objetos, con las propiedades y los botones necesarios. [Más información](../../Help/Modules/ObjectFilters.md)
- **Diseño de páginas:** coloca módulos con el botón derecho o arrastrándolos, y cambia la distribución; el atajo Ctrl+Mayús+M requiere permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Accesos de desarrollo:** genera scripts desde el acceso rápido y configura los ajustes de una colección desde el banco de trabajo del objeto.
- **C# 14:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar esta versión.
- **Exportación de proyectos:** consulta qué SDK de .NET se usará y recibe un aviso si es demasiado antiguo. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Integraciones e inteligencia artificial

- **Procedimientos almacenados:** admiten parámetros vacíos como NULL y evitan errores al actualizar parámetros o mostrar datos sensibles de conexión. [Más información](../../Help/Programming/CustomStored.md)
- **Procedimientos JSON:** los objetos admiten claves numéricas y GUID al insertar o modificar registros. [Más información](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico.
- **Asistentes de IA:** consultan vistas de datos con parámetros y validan los valores según el tipo declarado. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP:** los asistentes conectados pueden trabajar con las pantallas de Flexygo con aprobación del usuario; las aprobaciones y el seguimiento de procesos largos también mejoran. [Más información](../../Help/AIAssistants/3Decisions.md)

### Interfaz y skins

- **Skin 2026:** incorpora atajos para buscar, navegar, trabajar con registros y acceder a opciones de diseño. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Búsqueda de administración:** en la skin 2026, el cuadro de búsqueda funciona en Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Menús:** en la skin 2026 puedes editar y administrar el menú con el botón derecho; el menú lateral solo muestra Importar si hay una configuración activa. [Más información](../../Help/Administration/Skin2026.md)
- **jQuery 3:** Flexygo pasa a esta versión y ofrece ayuda para localizar código antiguo antes de adaptar los proyectos. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Navegación:** la skin 2026 ofrece una navegación más fluida y conserva mejor el contexto al actualizar o volver a una página. [Más información](../../Help/Administration/Skin2026.md)
- **Modo oscuro:** la skin 2026 adapta el recortador de imágenes y las vistas de esqueletos. [Más información](../../Help/Administration/Skin2026.md)

### Mapas, procesos e informes

- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Procesos:** los parámetros ocultos o bloqueados conservan sus valores y avisan si necesitan un registro que no está disponible.
- **Validación de formularios:** los errores muestran sus traducciones y no solo el mensaje de campo obligatorio. [Más información](../../Help/Programming/FormValidators.md)
- **Informes y Excel:** el diseñador de informes ofrece más textos traducidos y puedes exportar informes y listados a Excel a la vez sin mezclar archivos.
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados.
- **Kanban:** muestra «Sin resultados» si no existe el registro del tablero, en vez de quedarse cargando. [Más información](../../Help/Modules/Kanban.md)

### Rendimiento y seguridad

- **Carga de páginas:** las páginas, los módulos y los procesos abren más rápido al reutilizar sus definiciones en memoria.
- **Actualización de la base de datos:** la configuración y varias pantallas cargan más rápido, y puedes seguir el avance por fases y tablas.
- **Seguridad de los datos:** el contenido de formularios, listas y campos de edición se limpia para retirar código peligroso. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Seguridad por rol:** las restricciones de visibilidad y edición se aplican al consultar y guardar registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Instaladores:** ya no incluyen la configuración de pruebas con credenciales locales; también se protege la firma de documentos PDF frente a una vulnerabilidad. [Más información](../../MoreInformation/4Security/SecureConfigurationGuide.md)

### Cambios que debes preparar

- **jQuery 2.2.4:** se retirará en la versión 10.2; adapta tus proyectos a jQuery 3 antes de actualizar. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Diseñador GIPE:** deja de estar disponible; gestiona los flujos de trabajo desde la página de edición genérica.

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Seguridad y acceso:** se corrigen problemas de inicio de sesión, permisos, datos sensibles, sesiones MCP y acceso a páginas y servicios. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
    - **Instalación y despliegue:** vuelven a funcionar la detección y reutilización de bases de datos, la instalación con otro origen de paquetes y el inicio en IIS. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Configuración:** se corrigen el guardado de ajustes, el arranque con ajustes de solo lectura, la protección de conexiones y el envío de telemetría. [Más información](../../Help/Administration/AppSettings.md)
    - **Filtros y vistas:** vuelven a funcionar los valores con comillas, tildes o llaves, las fechas entre zonas horarias y las vistas con parámetros vacíos. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Formularios, listas y registros:** se corrigen el redimensionado de campos, los filtros y permisos de impresión, la exportación y la presentación de valores.
    - **Desarrollo y procesos:** vuelven a funcionar proyectos de la plantilla 10.1, scripts de página y procesos con claves compuestas; se corrigen también las confirmaciones MCP. [Más información](../../2ProductDevelopment/MCP/4Tools.md)
    - **Informes e interfaz:** se corrigen los informes relacionados, la generación de Crystal Reports, las tarjetas de inicio, la reconexión y varios elementos de la interfaz.
    - **Inicio de sesión:** se restablecen el acceso con Microsoft en la aplicación sin conexión, los códigos de verificación por SMS y la validación LDAP. [Más información](../../Help/OfflineApp/AccessandDescription.md)
    - **Integraciones y asistentes de IA:** se corrigen los valores predeterminados, webhooks, conexiones MySQL y consultas MCP, que vuelven a respetar filtros y permisos. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Agendas y tareas:** se corrigen el cálculo de fechas y horas de fin, y la detención de tareas programadas al reiniciar o actualizar en IIS. [Más información](../../Help/Modules/SchedulerCalendar.md)

## Obsoleto

- **Diseñador GIPE:** deja de estar disponible; gestiona los flujos de trabajo desde la página de edición genérica.
- **jQuery 2.2.4:** se retirará en la versión 10.2; adapta tus proyectos a jQuery 3 antes de actualizar. [Más información](../../1Deployment/3Updater/JQuery3.md)
