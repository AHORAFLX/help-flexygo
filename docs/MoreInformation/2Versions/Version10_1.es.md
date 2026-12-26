# Versión 10.1

Flexygo 10.1 facilita la gestión de actualizaciones y reúne en un panel la salud, los recursos y la configuración de la aplicación. También incorpora cambios para desplegar y desarrollar con más seguridad, y amplía las opciones de trabajo con la interfaz, las integraciones y la IA.

## Lo más destacado

### Actualizaciones programadas

Programa, cambia o cancela una actualización desde la información de versión y revisa la acción antes de confirmarla. Flexygo prepara la versión y la instala a la hora prevista sin que tengas que dejar abierta la pantalla; durante el proceso activa el modo mantenimiento y avisa al terminar.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos en un panel

Consulta alertas, recomendaciones, usuarios conectados y métricas junto con los ajustes de la aplicación. El panel también registra los cambios y te permite deshacer los índices sugeridos; está disponible para administradores y desde el dashboard de la skin 2026.

![Salud y recursos en un panel](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de la aplicación](../../Help/Administration/HealthPanel.md)

### Flexygo sobre .NET 10

Flexygo pasa a .NET 10 y renueva los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala el Hosting Bundle de .NET 10 en el servidor; los productos creados con Flexygo también deben actualizarse y no se compilarán si tienen paquetes con vulnerabilidades críticas o altas.

![Flexygo sobre .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: instalar .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones

- **Comprobaciones previas:** consulta problemas de base de datos, permisos, funciones que se retirarán y avisos antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Preparación del Actualizador:** puede actualizarse a sí mismo y completar tareas que superen el tiempo de espera habitual; además, prepara cada noche la siguiente versión. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Actualización en Docker:** un asistente guía el proceso y muestra un resumen al terminar. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Comprobaciones más ágiles:** las actualizaciones revisan más rápido las tablas sin cambios y la copia de configuración; la ventana de cambio se cierra al restablecerse la conexión. [Más información](../../1Deployment/3Updater/UpdateFlow.md)

### Administración y configuración

- **Valores de página:** completa valores, formatos, iconos y alternativas de configuración con datos de la página. [Más información](../../Help/Administration/AppSettings.md)
- **Ajustes de la aplicación:** los administradores pueden consultarlos y modificarlos; en desarrollo, los cambios se aplican en la siguiente solicitud y puedes configurar la duración de las llamadas. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra elementos por origen y objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Supervisión:** los avisos del sistema detectan tareas de limpieza desactivadas y copias de seguridad antiguas.
- **Skin 2022:** muestra los paneles de configuración y salud con un diseño claro adaptado a sus colores. [Más información](../../Help/Administration/HealthPanel.md)

### Instalación y despliegue

- **Comprobación de disponibilidad:** la dirección `/health` permite comprobar si la aplicación y sus bases de datos están disponibles.
- **Recursos del despliegue:** el asesor de instalación compara el entorno con las recomendaciones y la calculadora estima los servidores necesarios según el uso previsto. [Más información](../../1Deployment/Architecture.md)
- **Exportar un producto:** elige si quieres incluir el modelo de datos de la conexión al exportar un proyecto. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Instalaciones y actualizaciones:** cargan más rápido las traducciones, los datos estáticos y otros contenidos.
- **Base de datos de configuración:** se requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md)

### Herramientas de desarrollo

- **Filtros de objetos:** créalos y configúralos desde el asistente de objetos con sus propiedades y botones. [Más información](../../Help/Modules/ObjectFilters.md)
- **Tablas nuevas:** selecciona el esquema al crear una tabla desde el asistente.
- **Gestión de objetos:** configura colecciones desde el banco de trabajo del objeto y gestiona nodos del menú con el botón derecho en la skin 2026. [Más información](../../Help/Administration/Skin2026.md)
- **Scripts y procesos:** genera scripts desde el acceso rápido; los scripts respetan la cultura del usuario y pueden esperar a que terminen los procesos.
- **C# 14:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar esta versión.
- **Diseño de páginas:** coloca módulos con el botón derecho o arrastrándolos, y cambia la distribución desde una barra más clara. [Más información](../../Help/Modules/ModuleManagement.md)

### Integraciones e inteligencia artificial

- **Correo con Microsoft 365:** envía los correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedimientos almacenados:** aceptan parámetros vacíos como `NULL` y evitan errores al actualizar parámetros o mostrar contraseñas de conexión. [Más información](../../Help/Programming/CustomStored.md)
- **Procedimientos JSON:** los objetos guardados con ellos admiten claves numéricas y GUID al insertarse o modificarse. [Más información](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico. [Más información](../../Help/Connectors/SendinBlue.md)
- **Asistentes de IA:** consultan vistas con parámetros, validan sus valores y pueden trabajar con las pantallas de Flexygo si el usuario lo aprueba. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP:** mejora la aprobación de herramientas y permite seguir el progreso de los procesos largos. [Más información](../../Help/AIAssistants/3Decisions.md)

### Interfaz y skins

- **Búsqueda y navegación:** la búsqueda funciona en las pestañas Usuarios, Roles, Facultades y Perfiles; la skin 2026 incorpora atajos para buscar, consultar favoritos y páginas recientes, navegar y trabajar con registros. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Menús:** el atajo Ctrl+Mayús+M ya no abre la colocación de módulos sin permiso de diseño; el menú lateral muestra Importar solo si hay una configuración activa. [Más información](../../Help/Administration/Skin2026.md)
- **Avisos:** indican si WebSocket está bloqueado y quién ha activado el modo mantenimiento. [Más información](../../MoreInformation/3DidYouKnow/MaintenanceMode.md)
- **jQuery 3:** Flexygo sustituye jQuery 2.2.4; adapta el JavaScript y las plantillas de tu proyecto para usar jQuery 3, ya que la opción de volver a la versión anterior desaparecerá en la 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Skin 2026:** el recortador de imágenes y las vistas de esqueletos se adaptan al modo oscuro; la navegación conserva mejor el contexto al actualizar o volver a una página. [Más información](../../Help/Administration/Skin2026.md)

### Datos, formularios e informes

- **Sincronización sin conexión:** admite documentos e imágenes, conserva su categoría y aplica las eliminaciones hechas en el dispositivo. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Campos ocultos:** las aplicaciones sin conexión los conservan al enviar cambios. [Más información](../../Help/OfflineApp/DesigningApp.md)
- **Validación de formularios:** los errores muestran sus traducciones, también cuando incluyen valores variables. [Más información](../../Help/Programming/FormValidators.md)
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados; los kanban muestran «Sin resultados» si falta el registro del tablero. [Más información](../../Help/Modules/Kanban.md)
- **Informes:** puedes exportar informes y listados a Excel a la vez sin que se mezclen los archivos; el diseñador incorpora más traducciones.
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrarlos sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)

### Seguridad y rendimiento

- **Protección de datos:** se protege el contenido de formularios, campos de edición y registros frente a la ejecución de código peligroso. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Permisos:** se respetan los del rol al consultar registros y guardar cambios. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Instaladores:** ya no incluyen la configuración de pruebas con credenciales locales; la firma de documentos PDF también queda protegida frente a una vulnerabilidad. [Más información](../../MoreInformation/4Security/VulnerabilityManagement.md)
- **Carga más rápida:** páginas, módulos y procesos reutilizan sus definiciones en memoria; varias pantallas y la configuración también cargan antes.
- **Actualización de la base de datos:** muestra el avance de sus fases y tablas. [Más información](../../1Deployment/3Updater/UpdateFlow.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizador y configuración:** se corrigen la selección de versiones, la espera de las tareas web y del servidor, el acceso a ajustes, el guardado sin caché y el envío de datos de diagnóstico.
    - **Instalación y despliegue:** se corrigen la detección y reutilización de bases de datos, la elección de otro origen de paquetes, el inicio en IIS y la localización de archivos tras actualizar.
    - **Inicio de sesión y seguridad:** vuelven a funcionar la validación LDAP, los códigos SMS y el acceso sin conexión con Microsoft; se refuerzan permisos, sesiones y protección de datos. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
    - **WebAPI y MCP:** se respetan los orígenes permitidos y los permisos; los procesos se limitan al objeto correspondiente y se corrigen errores de sesiones, registros y datos. [Más información](../../Help/Programming/WebAPISecurity.md)
    - **Inteligencia artificial:** filtros, ordenación, esquemas, recuentos y sumas respetan los permisos y filtros; los asistentes avisan si el servidor deja de estar disponible. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Filtros, vistas y listas:** se corrigen fechas y zonas horarias, valores con comillas o tildes, parámetros vacíos, filtros de impresión, condiciones y valores con signos de dólar.
    - **Formularios y procesos:** vuelven a funcionar el redimensionado de campos, las funciones async y los procesos con claves compuestas; se corrigen parámetros y validaciones.
    - **Interfaz:** se corrigen la reconexión tras un proxy HTTPS, la carga de páginas y menús, los avisos sin leer, las imágenes en Linux y Docker y varios controles de la skin 2026.
    - **Informes y tareas programadas:** los informes relacionados usan el registro y los filtros correctos, Crystal Reports funciona con autenticación de Windows y las agendas calculan bien fechas y horas.
    - **Aplicaciones sin conexión e integraciones:** se corrigen búsquedas, validaciones, valores predeterminados, conexiones externas, webhooks y sincronización; también se protegen los datos sensibles. [Más información](../../Help/OfflineApp/DesigningApp.md)

## Obsoleto

- **Actualizador:** Instala el Hosting Bundle de .NET 10 en tus servidores IIS antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **Despliegue:** Desde la 10.1 Flexygo usa jQuery 3 en lugar de jQuery 2.2.4: adapta el JavaScript y las plantillas de tu proyecto antes de actualizar, porque algunas cosas fallan desde el primer día. La vuelta a jQuery 2.2.4 desaparece en la 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Requisitos del sistema:** La base de datos de configuración requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md)
