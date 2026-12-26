# Versión 10.1

Flexygo 10.1 facilita las actualizaciones y reúne en un panel la salud, los recursos y la configuración de la aplicación. También actualiza la plataforma a .NET 10 y mejora la seguridad, el rendimiento y las herramientas de desarrollo.

## Lo más destacado

### Actualizaciones programadas

Programa, cambia o cancela una actualización desde la información de versión y revisa la acción antes de confirmarla. La versión se prepara de antemano y se instala a la hora prevista, aunque cierres la pantalla. Durante el proceso se activa el modo mantenimiento y, al terminar, la aplicación vuelve a estar disponible.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos

Consulta alertas, recomendaciones, usuarios conectados y métricas, junto con la configuración y sugerencias para optimizar la aplicación. Puedes revisar los cambios registrados y deshacer los índices sugeridos. El panel está disponible para administradores y también desde el dashboard de la skin 2026.

![Salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: salud de la aplicación](../../Help/Administration/HealthPanel.md)

### Flexygo sobre .NET 10

Flexygo y sus paquetes de servidor y plugins del navegador pasan a .NET 10 para reducir vulnerabilidades. Antes de actualizar, instala en el servidor el Hosting Bundle de .NET 10. Los productos creados con Flexygo también deben actualizarse con `flexygo-product update`.

![Flexygo sobre .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: instalación de .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones e instalación

- **Comprobaciones previas:** consulta los problemas de base de datos, los permisos necesarios y las funciones que se retirarán antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo y completar tareas de preparación que superen el tiempo de espera habitual. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** sigue el asistente de actualización y consulta un resumen del resultado al finalizar. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Preparación nocturna:** Flexygo deja lista en segundo plano la siguiente versión para acelerar las actualizaciones. [Más información](../../1Deployment/3Updater/VersionManagement.md)

### Configuración y administración

- **Valores de configuración:** completa valores, formatos, iconos y alternativas con datos de la página. [Más información](../../1Deployment/2ConfigWizard/Configuration.md)
- **Ajustes de la aplicación:** los administradores pueden consultarlos y modificarlos desde su pantalla de configuración. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra elementos por origen, y objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Tiempo de espera:** define en los ajustes de la aplicación cuánto pueden durar las llamadas del frontend al backend. [Más información](../../Help/Administration/AppSettings.md)

### Despliegue y desarrollo

- **Estado del servicio:** el endpoint `/health` permite comprobar si la aplicación y sus bases de datos están disponibles. [Más información](../../1Deployment/Architecture.md)
- **Recursos del despliegue:** el asesor de instalación compara la configuración y el espacio disponible con las recomendaciones de la calculadora de recursos. [Más información](../../1Deployment/1Installer/PrepareEnvironment.md)
- **Calculadora de recursos:** calcula los servidores recomendados para un despliegue según sus características de uso. [Más información](../../1Deployment/Architecture.md)
- **Exportación de producto:** elige si quieres incluir el modelo de datos de la conexión al exportar un proyecto como producto. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Herramientas de desarrollo:** crea filtros desde el asistente de objetos y elige el esquema al crear tablas en una base de datos nueva. [Más información](../../Help/Modules/ObjectFilters.md)

### Integraciones e inteligencia artificial

- **Microsoft 365:** envía los correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Asistentes de IA:** consulta vistas de datos con parámetros y valida los valores según el tipo declarado. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP:** los asistentes conectados pueden trabajar con pantallas de Flexygo si el usuario lo aprueba. [Más información](../../Help/AIAssistants/3Decisions.md)
- **Conector Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico. [Más información](../../Help/Connectors/SendinBlue.md)

### Interfaz y herramientas

- **Menú de la skin 2026:** gestiona sus nodos con el botón derecho y consulta nuevos atajos para navegar y trabajar con registros. [Más información](../../Help/Administration/Skin2026.md)
- **Permisos de diseño:** el atajo Ctrl+Mayús+M ya no abre la colocación de módulos si no tienes permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Scripts:** genéralos desde el acceso rápido, igual que desde el panel de control. [Más información](../../Help/Programming/DatabaseScriptJobs.md)
- **C# 14:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usarlo. [Más información](../../2ProductDevelopment/2Template.md)

### Datos y aplicaciones sin conexión

- **Sincronización sin conexión:** descarga documentos e imágenes y conserva los recursos propios de cada aplicación. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Sincronización de registros:** conserva los campos que no se han recibido desde aplicaciones sin conexión. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Colecciones:** configúralas desde el banco de trabajo del objeto. [Más información](../../Help/Administration/ControlPanel.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)

### Seguridad y procesos

- **Protección de contenido:** formularios, tooltips, popovers, registros y campos de edición evitan que el contenido ejecute código. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Parámetros de procesos:** los parámetros ocultos o bloqueados admiten valores configurados y comprueban si pueden obtenerlos. [Más información](../../Help/Programming/Events.md)
- **Procedimientos almacenados:** los parámetros vacíos se aceptan como NULL y se evitan errores al actualizar parámetros o mostrar contraseñas de conexión. [Más información](../../Help/Programming/CustomStored.md)

### Rendimiento y experiencia

- **Carga de páginas:** páginas, módulos y procesos abren más rápido al reutilizar sus definiciones en memoria.
- **Actualización de base de datos:** la configuración y varias pantallas cargan más rápido, y puedes seguir el avance de las fases y tablas. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Informes:** exporta informes y listados a Excel a la vez sin que se mezclen los archivos.
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados.
- **Supervisión:** mejora los avisos sobre tareas de limpieza desactivadas y copias de seguridad antiguas.

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualización y despliegue:** se corrigen la selección de versiones, la espera de las tareas web y de servidor, la conexión tras actualizar y el inicio en IIS, Docker y otros entornos.
    - **Configuración:** vuelven a funcionar el acceso, el guardado de ajustes, la telemetría y la lectura de configuración; también se aclaran los errores al crear usuarios.
    - **Instalación:** los asistentes reconocen bases de datos existentes o ausentes, permiten indicar otro origen de paquetes y continúan el despliegue sobre bases de datos existentes.
    - **Filtros y formularios:** se corrigen las fechas según la zona horaria, los valores con comillas, tildes o llaves y el redimensionado de campos.
    - **Desarrollo e informes:** vuelven a ejecutarse las funciones async y generadoras; se corrigen proyectos 10.1, informes relacionados y Crystal Reports con autenticación de Windows.
    - **Acceso:** se corrigen el inicio de sesión sin conexión con Microsoft, los códigos SMS, la validación LDAP y varios problemas de conexión y reconexión.
    - **Integraciones e IA:** WebAPI, MCP y webhooks respetan permisos, orígenes y procesos; se corrigen búsquedas, valores predeterminados, filtros y avisos de disponibilidad. [Más información](../../Help/Programming/WebAPISecurity.md)
    - **Interfaz y listas:** se corrigen la reconexión tras mucha actividad, los avisos sin leer, las columnas duplicadas, los filtros, las exportaciones y las vistas de listas y gráficos.
    - **Seguridad:** se refuerzan los permisos de visibilidad, la protección de datos sensibles, las cuentas bloqueadas y el acceso a Swagger; se corrigen vulnerabilidades conocidas. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Procesos, agendas y vistas:** se corrigen la ejecución con claves compuestas, el cálculo de fechas y horas, el cierre de tareas y los parámetros y recuentos de vistas.

## Obsoleto

- **IIS:** antes de actualizar a Flexygo 10.1, instala en el servidor el Hosting Bundle de .NET 10. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** Flexygo 10.1 usa jQuery 3 en lugar de jQuery 2.2.4. Adapta el JavaScript y las plantillas del proyecto; la opción de volver a jQuery 2.2.4 desaparece en la versión 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** la base de datos de configuración requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md)
