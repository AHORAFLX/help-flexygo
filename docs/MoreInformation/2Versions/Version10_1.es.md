# Versión 10.1

Flexygo 10.1 renueva la actualización y el despliegue, y añade más herramientas para administrar, desarrollar e integrar tus aplicaciones. También refuerza la seguridad y mejora la experiencia en la skin 2026 y en las aplicaciones sin conexión.

## Lo más destacado

### Actualizaciones programadas

Programa, cambia o cancela una actualización desde la información de versión, y revisa la acción antes de confirmarla. Flexygo prepara la versión y la instala a la hora prevista en segundo plano; durante el proceso activa el modo mantenimiento y avisa a los administradores al terminar.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos

Consulta en un solo panel las alertas, recomendaciones, usuarios conectados, métricas y ajustes de la aplicación. También puedes revisar sugerencias para optimizarla, deshacer los índices recomendados y ver los cambios registrados. Está disponible para administradores y desde el dashboard de la skin 2026.

![Salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de salud](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y renueva los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala el Hosting Bundle de .NET 10 en el servidor; los productos creados con Flexygo también deben actualizarse y no podrán compilarse si usan paquetes con vulnerabilidades críticas o altas.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: requisitos de .NET](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualización y despliegue

- **Comprobaciones previas:** consulta los problemas de la base de datos, los permisos necesarios, las funciones que se retirarán y los avisos antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo; las tareas de preparación pueden continuar aunque superen el tiempo de espera habitual. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** la actualización se realiza con un asistente que termina con un resumen; la guía de versiones explica el uso de imágenes y la página de mantenimiento conserva tus personalizaciones. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Comprobación de disponibilidad:** el endpoint `/health` permite verificar si la aplicación y sus bases de datos están disponibles.
- **Planificación del despliegue:** el asesor de instalación compara el entorno con las recomendaciones de recursos, y la calculadora estima los servidores necesarios según el uso previsto.
- **Exportación de productos:** al exportar un proyecto, puedes decidir si incluyes el modelo de datos de su conexión y consultar qué SDK de .NET se usará. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Administración y configuración

- **Ajustes de la aplicación:** los administradores pueden consultarlos y modificarlos desde su pantalla; en desarrollo, los cambios se aplican en la siguiente solicitud. [Más información](../../Help/Administration/AppSettings.md)
- **Configuración:** completa valores, formatos, iconos y alternativas con datos de la página, y ajusta cuánto pueden durar las llamadas del frontend al backend. [Más información](../../1Deployment/2ConfigWizard/Configuration.md)
- **Panel de control:** filtra los elementos por origen y los objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Correo del sistema:** envía correos mediante Microsoft 365 sin utilizar la contraseña de un usuario; los correos automáticos se identifican para evitar respuestas automáticas y tickets duplicados. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Herramientas de desarrollo

- **Filtros de objetos:** créalos y configúralos desde el asistente de objetos, con las propiedades y los botones necesarios. [Más información](../../Help/Modules/ObjectFilters.md)
- **Tablas:** al crear una tabla en una base de datos nueva, el asistente permite seleccionar el esquema.
- **Scripts:** genéralos desde el acceso rápido; respetan la cultura del usuario y permiten esperar a que terminen los procesos.
- **C# 14:** los procesos integrados y las vistas recompiladas durante la ejecución pueden utilizarlo.
- **Colecciones:** puedes configurarlas desde el banco de trabajo del objeto.
- **Menús de la skin 2026:** gestiona sus nodos con el botón derecho y utiliza los nuevos atajos para buscar, navegar y consultar favoritos y páginas recientes. [Más información](../../Help/Information/KeyboardShortcuts.md)

### Integraciones e inteligencia artificial

- **Microsoft 365:** configura el envío de correo de la aplicación sin depender de la contraseña de una cuenta de usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Asistentes de IA:** pueden consultar vistas de datos con parámetros y validar los valores según el tipo declarado. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP y pantallas:** los asistentes pueden trabajar con pantallas de Flexygo si el usuario aprueba la acción. [Más información](../../Help/AIAssistants/3Decisions.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico. [Más información](../../Help/Connectors/SendinBlue.md)
- **Procedimientos y datos JSON:** admiten parámetros vacíos como NULL y claves numéricas o GUID al insertar y modificar objetos. [Más información](../../Help/Programming/CustomStored.md)

### Interfaz y experiencia de uso

- **Búsqueda en la skin 2026:** funciona en las pestañas Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Navegación:** la skin 2026 incorpora atajos para buscar, ver favoritos y páginas recientes, navegar y trabajar con registros. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Colocación de módulos:** puedes usar el botón derecho o arrastrar, y cambiar la distribución desde una barra más clara. [Más información](../../Help/Modules/ModuleManagement.md)
- **Desarrollo:** los diseñadores entran automáticamente en modo de desarrollo al iniciar sesión; los cambios del diseñador y MCP se aplican en la siguiente solicitud. [Más información](../../Help/Administration/Skin2026.md)
- **Listas y kanban:** la búsqueda permite distinguir entre filtrar la página actual y buscar en todos los resultados; los kanban muestran «Sin resultados» si falta el registro del tablero. [Más información](../../Help/Modules/Kanban.md)

### Aplicaciones sin conexión y mapas

- **Sincronización sin conexión:** descarga documentos e imágenes, conserva los recursos propios de cada aplicación y mantiene los campos que no se han recibido. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Procesos:** los parámetros ocultos o bloqueados pueden usar valores configurados y comprobar si pueden obtenerlos.

### Seguridad

- **Autenticación en dos factores:** protege el inicio de sesión con una app de autenticación. [Más información](../../Help/Information/MFA.md)
- **Protección de contenido:** formularios, tooltips, popovers, registros y campos de edición protegen su contenido para que no ejecute código. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Permisos de visibilidad:** se respetan al consultar y guardar registros, también desde formularios y llamadas. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Instaladores:** ya no incluyen la configuración de pruebas con credenciales locales; la firma de documentos PDF también queda protegida frente a una vulnerabilidad. [Más información](../../MoreInformation/4Security/VulnerabilityManagement.md)

### Rendimiento e informes

- **Carga de páginas:** las páginas, los módulos y los procesos abren más rápido al reutilizar sus definiciones en memoria.
- **Actualización de bases de datos:** la configuración y varias pantallas cargan más rápido, y se muestra el avance de las fases y tablas. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Informes:** el diseño requiere el permiso correspondiente y la licencia Report Designer; puedes exportar informes y listados a Excel a la vez sin mezclar los archivos.

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizador:** vuelve a ofrecer solo versiones posteriores, espera a que terminen las partes web y servidor y conserva el acceso y la conexión durante el proceso. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
    - **Configuración y despliegue:** se corrigen el guardado de ajustes, la carga de archivos tras actualizar, el inicio en IIS con ajustes heredados y la detección de bases de datos durante la instalación. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Inicio de sesión y seguridad:** vuelven a funcionar el acceso con LDAP y Microsoft en la app sin conexión, los códigos SMS y la renovación de sesión; también se corrigen permisos y protecciones. [Más información](../../Help/Information/MFA.md)
    - **WebAPI, MCP e integraciones:** se aplican los orígenes permitidos y los permisos de cada usuario, se limita la ejecución de procesos al objeto correspondiente y se corrigen conexiones y webhooks. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Asistentes de IA:** vuelven a respetar filtros, ordenación, permisos, idioma y esquemas; también informan cuando se puede volver a intentarlo tras un reinicio o una caída. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Interfaz:** se corrigen la reconexión tras un proxy HTTPS, la carga después de un inicio intenso, las imágenes en Linux y Docker y varios avisos, menús y vistas.
    - **Formularios, listas y filtros:** vuelven a funcionar el redimensionado, los valores dependientes y la exportación; se validan las condiciones y se admiten valores con comillas, tildes o llaves. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Procesos, vistas y agendas:** se corrigen los parámetros vacíos, las claves compuestas, los recuentos y filtros de vistas, y el cálculo de fechas y horas. [Más información](../../Help/Modules/SchedulerCalendar.md)
    - **Informes:** vuelven a utilizar el registro y los filtros correctos los informes relacionados, y se pueden generar informes de Crystal Reports con autenticación de Windows.
    - **Instalación y productos:** se corrigen la selección de un origen alternativo de paquetes, la reutilización de bases de datos existentes y el inicio del frontend de proyectos creados con la plantilla 10.1. [Más información](../../1Deployment/1Installer/Introduction.md)

## Obsoleto

- **IIS:** instala el Hosting Bundle de .NET 10 en los servidores antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** Flexygo 10.1 usa jQuery 3 en lugar de jQuery 2.2.4. Adapta el JavaScript y las plantillas de tu proyecto; la opción de volver a jQuery 2.2.4 desaparece en la versión 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** la base de datos de configuración requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md)
