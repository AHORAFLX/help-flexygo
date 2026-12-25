# Versión 10.1

Flexygo 10.1 mejora la gestión de actualizaciones, la supervisión de las aplicaciones y las herramientas para desarrollarlas y desplegarlas. También incorpora .NET 10 y refuerza la seguridad y el rendimiento.

## Lo más destacado

### Actualizaciones programadas

Programa una actualización para que se ejecute en segundo plano a la fecha y hora que elijas. Puedes revisar la acción, modificarla o cancelarla. Durante el proceso, la aplicación activa el modo mantenimiento y avisa a los administradores cuando termina.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Panel de salud y recursos

Consulta desde un único panel las alertas, recomendaciones, usuarios conectados y métricas de la aplicación, junto con sus ajustes y sugerencias de optimización. Los cambios quedan registrados y puedes deshacer los índices sugeridos. Está disponible para administradores y en el dashboard de la skin 2026.

![Panel de salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de salud](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y actualiza los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala .NET 10 Hosting Bundle en el servidor. Los productos creados con Flexygo también deben actualizarse con `flexygo-product update`.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: requisitos de .NET](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones

- **Comprobaciones previas:** consulta problemas de base de datos, permisos, cambios que se retirarán y sus posibles efectos antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Proceso de actualización:** el Actualizador puede actualizarse a sí mismo, completar preparaciones largas y guiar las actualizaciones en Docker hasta mostrar un resumen. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Preparación nocturna:** puedes preparar en segundo plano la siguiente versión cada noche y consultar el resultado de la tarea. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Comprobaciones más ágiles:** las actualizaciones revisan más rápido las tablas sin cambios de usuario y la copia de la configuración. [Más información](../../1Deployment/3Updater/UpdateFlow.md)

### Configuración y administración

- **Asistente de configuración:** completa valores, formatos, iconos y alternativas con datos de la página. [Más información](../../1Deployment/2ConfigWizard/Configuration.md)
- **Conexiones cifradas:** las cadenas de conexión permanecen cifradas durante la precarga de IIS. [Más información](../../1Deployment/2ConfigWizard/EncryptedSettings.md)
- **Panel de control:** filtra elementos por origen y objetos o colecciones por proyecto; en desarrollo, los cambios de configuración se aplican en la siguiente solicitud. [Más información](../../Help/Administration/ControlPanel.md)
- **Ajustes de la aplicación:** consulta y modifica ajustes desde su pantalla, configura el tiempo de espera de las llamadas y encuentra una explicación del atributo «encrypt». [Más información](../../Help/Administration/AppSettings.md)
- **Skin 2022:** los paneles de configuración y salud se adaptan a sus colores con un diseño claro. [Más información](../../Help/Administration/HealthPanel.md)

### Instalación y despliegue

- **Comprobación de disponibilidad:** el endpoint `/health` permite verificar si la aplicación y sus bases de datos están disponibles.
- **Recursos recomendados:** compara la instalación y el espacio disponible con las recomendaciones, y calcula los servidores adecuados según el uso previsto.
- **Exportación de productos:** al exportar un proyecto, elige si quieres incluir el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Docker:** la guía de actualización explica el uso de imágenes y la página de mantenimiento conserva las personalizaciones. [Más información](../../1Deployment/3Updater/DockerUpdate.md)

### Herramientas de desarrollo

- **Filtros de objetos:** crea y configura filtros desde el asistente, con las propiedades y los botones necesarios. [Más información](../../Help/Modules/ObjectFilters.md)
- **Diseño de módulos:** colócalos con el botón derecho o arrastrándolos, cambia su distribución y usa el atajo de teclado si tienes permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Accesos de desarrollo:** genera scripts desde el acceso rápido y configura los ajustes de una colección desde el banco de trabajo del objeto.
- **Creación de tablas:** selecciona el esquema al crear una tabla en una base de datos nueva.
- **C# 14:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar esta versión.
- **Exportación de proyectos:** consulta qué SDK de .NET se usará y recibe un aviso si es demasiado antiguo. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Integraciones e inteligencia artificial

- **Correo con Microsoft 365:** envía correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedimientos almacenados y JSON:** admite parámetros vacíos como NULL y claves numéricas o GUID al insertar o modificar objetos. [Más información](../../Help/Programming/CustomStored.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico. [Más información](../../Help/Connectors/SendinBlue.md)
- **Asistentes de IA:** consulta vistas de datos con parámetros y valida sus valores según el tipo declarado. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP y pantallas:** los asistentes conectados por MCP pueden trabajar con pantallas de Flexygo, con aprobación del usuario. [Más información](../../Help/AIAssistants/3Decisions.md)
- **MCP:** las aprobaciones de herramientas mejoran y puedes seguir el progreso de procesos largos. [Más información](../../Help/AIAssistants/3Decisions.md)

### Interfaz e informes

- **Skin 2026:** la búsqueda funciona en Usuarios, Roles, Facultades y Perfiles; también incorpora atajos para buscar, abrir favoritos y páginas recientes, navegar y trabajar con registros. [Más información](../../Help/Administration/Skin2026.md)
- **Menú:** en la skin 2026 puedes editarlo y administrarlo con el botón derecho; la selección al arrastrar es más precisa y «Importar» solo aparece si hay una configuración activa. [Más información](../../Help/Administration/Skin2026.md)
- **Formularios y listas:** los errores de validación muestran sus traducciones y la búsqueda distingue entre la página actual y todos los resultados.
- **Informes:** el diseñador ofrece más textos traducidos y puedes exportar varios informes o listados a Excel a la vez sin mezclar los archivos.
- **Inicio y avisos:** los avisos aparecen ordenados y las novedades de versión incluyen parches y versiones beta. [Más información](../../Help/Administration/AdminDashboard.md)
- **Conexión y menú lateral:** los avisos indican si WebSocket está bloqueado y quién activó el modo mantenimiento. [Más información](../../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md)
- **Kanban:** muestra «Sin resultados» si no existe el registro del tablero, en lugar de quedarse cargando. [Más información](../../Help/Modules/Kanban.md)
- **Skin 2026:** el recortador de imágenes y las vistas de esqueletos se adaptan al modo oscuro, y la navegación conserva mejor el contexto. [Más información](../../Help/Administration/Skin2026.md)
- **Agenda:** los campos de la leyenda que no son necesarios dejan de ser obligatorios. [Más información](../../Help/Modules/SchedulerCalendar.md)

### Funciones de la aplicación

- **Sincronización sin conexión:** recibe documentos e imágenes, conserva su categoría y aplica las eliminaciones realizadas en el dispositivo. [Más información](../../Help/Modules/DocAndImageManager.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Supervisión:** mejora los avisos sobre tareas de limpieza desactivadas y copias de seguridad antiguas. [Más información](../../Help/Administration/HealthPanel.md)
- **Parámetros de procesos:** los parámetros ocultos o bloqueados conservan sus valores y avisan si necesitan un registro que no está disponible.
- **Botones de proceso:** puedes dejar sin icono los botones genéricos.
- **Correos automáticos:** se identifican para evitar respuestas automáticas y tickets duplicados. [Más información](../../Help/Information/MailAccountsSettings.md)

### Rendimiento

- **Carga de páginas:** las páginas, los módulos y los procesos abren más rápido al reutilizar sus definiciones en memoria.
- **Configuración y pantallas:** varias partes de la aplicación cargan más rápido y la actualización de la base de datos muestra el avance por fases y tablas.
- **Instalaciones y actualizaciones:** cargan más rápido las traducciones, los datos estáticos y otros contenidos. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Diseñadores:** al iniciar sesión, pasan automáticamente al modo de desarrollo.

### Seguridad

- **Contenido de la aplicación:** los formularios, las listas y los campos de edición muestran el contenido de forma segura y eliminan código peligroso. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Instaladores:** ya no incluyen la configuración de pruebas con credenciales locales. [Más información](../../MoreInformation/4Security/SecureConfigurationGuide.md)
- **Firma de PDF:** queda protegida frente a una vulnerabilidad de seguridad.
- **Permisos de rol:** las restricciones de visibilidad y edición se aplican al consultar y guardar registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Configuración y Actualizador:** vuelven a respetarse los ajustes al acceder, actualizar y usar asistentes de IA; se corrigen el guardado, el acceso a la configuración y el envío de diagnósticos.
    - **Instalación y despliegue:** se corrigen el inicio en IIS, la localización de archivos tras actualizar, la detección y reutilización de bases de datos y el uso de orígenes de paquetes alternativos. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Acceso y seguridad:** vuelven a funcionar el inicio de sesión con Microsoft offline, los códigos SMS y la validación LDAP; se protegen los registros y se refuerzan las comprobaciones de acceso. [Más información](../../Help/Information/Security.md)
    - **Filtros, formularios y vistas:** se corrigen las zonas horarias, los valores con comillas o tildes, el redimensionado de campos, los parámetros vacíos y los recuentos de vistas.
    - **Desarrollo e integraciones:** vuelven a funcionar las plantillas de proyecto, los scripts de página, las aplicaciones offline, las conexiones MySQL y el manejo de registros en WebAPI, MCP y webhooks. [Más información](../../Help/Programming/WebAPI.md)
    - **Asistentes de IA:** respetan los filtros, permisos, idioma y esquema al consultar datos, y avisan cuando el servidor deja de estar disponible. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Interfaz y listas:** se corrigen avisos, reconexiones, páginas y menús tras inicios con mucha actividad, además de filtros, permisos, contenido, foco y exportaciones de listas y vistas.
    - **Informes, inicio y notificaciones:** los informes relacionados usan los filtros correctos, Crystal Reports funciona con autenticación de Windows y las tarjetas y avisos mantienen su contenido y aspecto.
    - **Procesos y tareas programadas:** se corrigen los parámetros de proceso, las claves compuestas, los cálculos de agenda y la detención de tareas al reiniciar o actualizar en IIS. [Más información](../../Help/Programming/DatabaseScriptJobs.md)
    - **WebAPI y MCP:** aplican los orígenes permitidos, ejecutan los procesos solo para el objeto correspondiente y muestran los errores reales en los registros. [Más información](../../Help/Programming/WebAPISecurity.md)

## Obsoleto

- **IIS:** instala .NET 10 Hosting Bundle en los servidores IIS antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** Flexygo 10.1 usa jQuery 3 en lugar de jQuery 2.2.4; adapta el JavaScript y las plantillas del proyecto. La posibilidad de volver a jQuery 2.2.4 desaparece en la versión 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** la base de datos de configuración requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md)
