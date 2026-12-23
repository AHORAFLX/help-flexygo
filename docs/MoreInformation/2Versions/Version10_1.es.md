# Versión 10.1

Flexygo 10.1 renueva la gestión de actualizaciones y ofrece más herramientas para vigilar la salud y los recursos de tu aplicación. También actualiza la plataforma a .NET 10 y amplía las opciones de administración, desarrollo e integración.

## Lo más destacado

### Actualizaciones programadas

Programa una actualización para que se ejecute en segundo plano a la hora que elijas, o modifica o cancela la programación desde la información de versión. La versión se prepara antes; durante la actualización, el modo mantenimiento avisa a los usuarios y permite el acceso al administrador que la inició.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Panel de salud y recursos

Consulta desde un solo panel las alertas, recomendaciones, usuarios conectados y métricas de la aplicación, junto con sus ajustes y propuestas de optimización. Puedes revisar los cambios registrados y deshacer los índices sugeridos; está disponible para administradores y desde el dashboard de la skin 2026.

![Panel de salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: salud de la aplicación](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y renueva los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala .NET 10 Hosting Bundle en el servidor; los productos creados con Flexygo también deben actualizarse y las compilaciones se detienen si detectan vulnerabilidades críticas o altas.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: instalar .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones y despliegue

- **Comprobaciones previas:** consulta problemas de base de datos, permisos y posibles efectos de las funcionalidades que se retirarán antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo, completar preparaciones largas y registrar la preparación nocturna de la siguiente versión. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** sigue un asistente de actualización con un resumen del resultado y conserva las personalizaciones de la página de mantenimiento. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Instalación:** el asesor compara la configuración y el espacio disponible con las recomendaciones de recursos, y puedes calcular los servidores necesarios para tu uso.
- **Exportación de productos:** al exportar un proyecto, puedes decidir si incluyes el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Administración y configuración

- **Configuración desde la página:** completa valores, formatos, iconos y alternativas con datos de la propia página.
- **Ajustes de la aplicación:** los administradores pueden consultar y modificar la configuración desde su pantalla. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra elementos por origen, y objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Configuración en desarrollo:** los cambios se aplican en la siguiente solicitud, sin recargar la caché; también puedes ajustar el tiempo máximo de las llamadas entre frontend y backend. [Más información](../../1Deployment/2ConfigWizard/AppSettingsReference.md)

### Herramientas de desarrollo

- **Diseño de módulos:** colócalos con el botón derecho o arrastrándolos, cambia la distribución y usa el atajo Ctrl+Mayús+M si tienes permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Asistente de objetos:** crea y configura filtros con sus propiedades y botones, y elige el esquema al crear una tabla en una base de datos nueva. [Más información](../../Help/Modules/ObjectFilters.md)
- **Accesos de desarrollo:** genera scripts desde el acceso rápido y configura los ajustes de una colección desde el banco de trabajo del objeto. [Más información](../../Help/Administration/ControlPanel.md)
- **Exportación de proyectos:** consulta qué SDK de .NET se utilizará y recibe un aviso si es demasiado antiguo. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Procesos y vistas:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar C# 14.

### Integraciones e inteligencia artificial

- **Correo con Microsoft 365:** envía los correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedimientos almacenados:** admite parámetros vacíos como NULL y mejora la gestión de parámetros y datos sensibles de conexión. [Más información](../../Help/Programming/CustomStored.md)
- **Procedimientos JSON:** los objetos admiten claves numéricas y GUID al insertar o modificar registros. [Más información](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Asistentes de IA:** consultan vistas de datos con parámetros y validan sus valores según el tipo declarado; mediante MCP, también pueden trabajar con pantallas de Flexygo con aprobación del usuario. [Más información](../../Help/AIAssistants/3Decisions.md)
- **MCP:** refuerza la aprobación de herramientas y permite seguir el progreso de procesos largos. [Más información](../../Help/AIAssistants/2Reference.md)

### Interfaz y experiencia de uso

- **Skin 2026:** la búsqueda funciona en Usuarios, Roles, Facultades y Perfiles, y añade atajos para buscar, consultar favoritos y páginas recientes, navegar y trabajar con registros. [Más información](../../Help/Administration/Skin2026.md)
- **Menú:** en la skin 2026 puedes editarlo y administrarlo con el botón derecho; el menú lateral solo muestra Importar cuando hay una configuración de importación activa. [Más información](../../Help/Administration/Skin2026.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Modo oscuro:** la skin 2026 adapta el recortador de imágenes y las vistas de esqueletos. [Más información](../../Help/Administration/Skin2026.md)
- **Navegación:** la skin 2026 facilita el cambio de página y conserva mejor el contexto al actualizar o volver a una página. [Más información](../../Help/Administration/Skin2026.md)

### Datos, listas e informes

- **Sincronización sin conexión:** recibe documentos e imágenes, conserva su categoría y aplica las eliminaciones hechas en el dispositivo. [Más información](../../Help/Modules/DocAndImageManager.md)
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados.
- **Exportación a Excel:** exporta informes y listados al mismo tiempo sin mezclar los archivos.
- **Kanban:** muestra «Sin resultados» si no existe el registro del tablero, en lugar de quedarse cargando. [Más información](../../Help/Modules/Kanban.md)

### Seguridad

- **Contenido de formularios y listas:** se muestra de forma segura y se limpia para retirar código peligroso. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Permisos de rol:** las restricciones de visibilidad y edición se aplican al consultar y guardar registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Instaladores:** ya no incluyen la configuración de pruebas con credenciales locales; además, se protege la firma de documentos PDF frente a una vulnerabilidad. [Más información](../../MoreInformation/4Security/VulnerabilityManagement.md)

### Rendimiento y avisos

- **Salud del sistema:** mejora los avisos sobre tareas de limpieza desactivadas y copias de seguridad antiguas. [Más información](../../Help/Administration/HealthPanel.md)
- **Carga de páginas:** páginas, módulos y procesos abren más rápido al reutilizar sus definiciones en memoria.
- **Actualización de bases de datos:** la configuración y varias pantallas cargan más rápido, y ahora se muestra el avance por fases y tablas.
- **Correo automático:** identifica los mensajes automáticos para evitar respuestas automáticas y tickets duplicados.

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizador y configuración:** se corrigen los permisos, el intercambio de datos entre aplicaciones, el guardado de ajustes y la telemetría.
    - **Instalación y despliegue:** Flexygo vuelve a localizar sus archivos tras actualizarse e inicia en IIS con configuraciones heredadas; el asistente reconoce bases existentes y permite indicar otro origen de paquetes.
    - **Filtros y formularios:** vuelven a funcionar las fechas en otras zonas horarias, los valores con comillas, tildes o llaves y el redimensionado de campos.
    - **Herramientas de desarrollo:** se corrigen el arranque de proyectos 10.1, los scripts con let o const y las confirmaciones al sobrescribir registros con MCP.
    - **Informes, procesos y vistas:** vuelven a funcionar los informes relacionados y de Crystal Reports, los procesos con claves compuestas y los parámetros vacíos o filtros de las vistas.
    - **Inicio de sesión y seguridad:** se corrigen el acceso con Microsoft offline, la verificación por SMS, LDAP, la protección de datos sensibles y varias vulnerabilidades.
    - **Integraciones y WebAPI:** se corrigen los valores predeterminados en registros nuevos, las solicitudes firmadas, las conexiones MySQL y la aplicación de orígenes permitidos y permisos de proceso. [Más información](../../Help/Programming/WebAPISecurity.md)
    - **Asistentes de IA:** los totales respetan filtros y permisos; los asistentes pueden filtrar y ordenar vistas, y reciben avisos si el servidor deja de estar disponible. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Interfaz y notificaciones:** se corrigen la reconexión tras un proxy HTTPS, los avisos sin leer, las imágenes en Linux y Docker y la carga de páginas y menús.
    - **Listas y registros:** se corrigen filtros, permisos de impresión, valores con signos $, controles dependientes, exportaciones y condiciones de listas, gráficos y planificadores.
