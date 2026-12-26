# Versión 10.1

Flexygo 10.1 facilita las actualizaciones y reúne en un panel el estado y los recursos de la aplicación. También renueva la base tecnológica y mejora las herramientas de configuración, desarrollo y uso diario.

## Lo más destacado

### Actualizaciones programadas

Programa, cambia o cancela una actualización para que se ejecute automáticamente. Puedes elegir el día y la hora y consultar la vista previa del modo mantenimiento. La preparación se realiza en segundo plano y los administradores reciben avisos cuando termina o si no puede completarse.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Panel de salud y recursos

Consulta alertas, recomendaciones, usuarios conectados, métricas y ajustes de la aplicación desde un único panel. También puedes revisar sugerencias de optimización, deshacer los índices propuestos y consultar los cambios registrados. Está disponible para administradores y desde el dashboard de la skin 2026.

![Panel de salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de salud](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y renueva los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala .NET 10 Hosting Bundle en el servidor. Los productos creados con Flexygo también deben actualizarse con `flexygo-product update`.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: requisitos de .NET](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Instalación y despliegue

- **Comprobaciones previas:** el actualizador revisa problemas de la base de datos, permisos y funcionalidades que se retirarán antes de empezar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Docker:** las actualizaciones siguen los pasos del asistente y terminan con un resumen; la guía de versiones explica el proceso con imágenes. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Preparación de versiones:** el actualizador puede actualizarse a sí mismo y dejar lista en segundo plano la siguiente versión. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Disponibilidad:** el endpoint `/health` permite comprobar si la aplicación y sus bases de datos responden.
- **Planificación del despliegue:** compara el entorno con las recomendaciones de recursos y calcula los servidores adecuados según el uso previsto.
- **Exportación de proyectos:** al exportar como producto, eliges si incluir el modelo de datos de la conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Compatibilidad:** antes de actualizar a 10.1, instala .NET 10 Hosting Bundle, adapta el código a jQuery 3 y usa SQL Server 2017 o posterior para la base de configuración. [Más información](../../1Deployment/3Updater/Net10Runtime.md)

### Configuración y administración

- **Valores de página:** completa valores, formatos, iconos y alternativas de configuración con datos de la página.
- **Ajustes de la aplicación:** los administradores pueden consultar y modificar los ajustes desde su pantalla de configuración. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra los elementos por origen y los objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Cambios de configuración:** durante el desarrollo, los cambios se aplican en la siguiente solicitud; también puedes definir cuánto duran las llamadas entre frontend y backend. [Más información](../../Help/Administration/AppSettings.md)
- **Conexiones cifradas:** las cadenas de conexión siguen cifradas durante la precarga de IIS, y la configuración explica el atributo «encrypt». [Más información](../../1Deployment/2ConfigWizard/EncryptedSettings.md)
- **Skin 2022:** los paneles de configuración y salud usan un diseño claro adaptado a sus colores. [Más información](../../Help/Administration/HealthPanel.md)

### Herramientas de desarrollo

- **Filtros de objetos:** créalos y configúralos desde el asistente, con sus propiedades y botones. [Más información](../../Help/Modules/ObjectFilters.md)
- **Asistentes y acceso rápido:** selecciona el esquema al crear una tabla y genera scripts desde el acceso rápido.
- **Menús de la skin 2026:** gestiona sus nodos con el botón derecho; el atajo de colocación de módulos requiere permiso de diseño. [Más información](../../Help/Administration/Skin2026.md)
- **Colecciones:** configúralas desde el banco de trabajo del objeto.
- **C# 14:** los procesos integrados y las vistas recompiladas durante la ejecución pueden usar esta versión.
- **Diseñador:** los módulos se pueden colocar con el botón derecho o arrastrándolos, y puedes cambiar la distribución desde una barra más clara. [Más información](../../Help/Modules/ModuleManagement.md)
- **Exportación de proyectos:** consulta qué SDK de .NET se usará y recibe un aviso si es demasiado antiguo. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Scripts y recorridos:** los scripts respetan la cultura del usuario y pueden esperar a que terminen los procesos; las marcas del editor siguen al elemento seleccionado.

### Integraciones e inteligencia artificial

- **Correo con Microsoft 365:** envía correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedimientos almacenados:** los parámetros vacíos se reciben como NULL y se evitan errores al actualizarlos o mostrar contraseñas de conexión. [Más información](../../Help/Programming/CustomStored.md)
- **Procedimientos JSON:** las claves numéricas y GUID funcionan al insertar o modificar objetos guardados con estos procedimientos. [Más información](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico. [Más información](../../Help/Connectors/SendinBlue.md)
- **Asistentes de IA:** consultan vistas de datos con parámetros y validan los valores según el tipo indicado. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP:** los asistentes conectados pueden trabajar con pantallas de Flexygo con aprobación del usuario; las aprobaciones y los procesos largos muestran mejor su progreso. [Más información](../../Help/AIAssistants/3Decisions.md)

### Interfaz y navegación

- **Búsqueda de administración:** el cuadro de búsqueda funciona en las pestañas Usuarios, Roles, Facultades y Perfiles de la skin 2026. [Más información](../../Help/Administration/Skin2026.md)
- **Atajos de la skin 2026:** nuevos accesos permiten buscar, consultar favoritos y páginas recientes, navegar y trabajar con registros. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Avisos:** informan si WebSocket está bloqueado y quién ha activado el modo mantenimiento.
- **Navegación:** el menú selecciona un elemento solo si el arrastre empieza sobre él; Importar aparece únicamente cuando hay una configuración activa.
- **jQuery 3:** Flexygo usa esta versión e indica qué código antiguo debes adaptar. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Skin 2026:** mejora la navegación y conserva mejor el contexto al actualizar o volver a una página; el recortador de imágenes y los esqueletos se adaptan al modo oscuro. [Más información](../../Help/Administration/Skin2026.md)

### Datos, formularios e informes

- **Sincronización sin conexión:** recibe documentos e imágenes, conserva su categoría y aplica las eliminaciones hechas en el dispositivo. [Más información](../../Help/Modules/DocAndImageManager.md)
- **Formularios sin conexión:** conservan los campos ocultos al enviar cambios, y los errores de validación muestran sus traducciones. [Más información](../../Help/OfflineApp/DesigningApp.md)
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados; el kanban informa cuando no hay resultados. [Más información](../../Help/Modules/Kanban.md)
- **Exportación a Excel:** puedes exportar informes y listados a la vez sin que se mezclen los archivos.
- **Informes:** el diseñador ofrece más textos traducidos en español, catalán, francés, italiano, portugués y alemán.
- **Agenda:** los campos opcionales de la leyenda dejan de ser obligatorios. [Más información](../../Help/Modules/SchedulerCalendar.md)

### Seguridad y rendimiento

- **Protección de contenido:** formularios, campos de edición y registros evitan la ejecución de código peligroso. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Instaladores:** dejan de incluir la configuración de pruebas con credenciales locales.
- **Permisos de roles:** se respetan al consultar registros y guardar cambios. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Carga y respuesta:** páginas, módulos y procesos abren más rápido al reutilizar sus definiciones en memoria.
- **Actualización de la base de datos:** se muestra el avance de sus fases y tablas, junto con mejoras de carga en la configuración y otras pantallas. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Supervisión:** mejora los avisos sobre tareas de limpieza desactivadas y copias de seguridad antiguas. [Más información](../../Help/Administration/HealthPanel.md)

### Mapas y procesos

- **Mapas:** elige Google, mapas abiertos o selección automática, sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Parámetros de procesos:** los parámetros ocultos o bloqueados admiten valores configurados y comprueban si pueden obtenerlos.
- **Botones de proceso:** los botones genéricos pueden dejarse sin icono.
- **Correo automático:** los mensajes se identifican para evitar respuestas automáticas y tickets duplicados.

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizaciones:** la aplicación espera a que terminen las partes web y de servidor, evita avisos de conexión tras actualizar y limita el acceso a la configuración compartida. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
    - **Configuración:** se corrigen el acceso a los ajustes, el guardado con la caché desactivada, el arranque con ajustes de solo lectura y la gestión de conexiones y diagnósticos. [Más información](../../Help/Administration/AppSettings.md)
    - **Instalación y despliegue:** los asistentes reconocen bases de datos existentes o ausentes, permiten continuar con otro origen de paquetes y Flexygo vuelve a encontrar sus archivos y arrancar en IIS. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Inicio de sesión y seguridad:** vuelven a funcionar la validación LDAP, los códigos SMS y el acceso Microsoft sin conexión; se respetan los permisos y se corrigen vulnerabilidades y accesos indebidos. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
    - **Filtros, formularios y vistas:** se corrigen zonas horarias, valores especiales, redimensionado de campos, parámetros vacíos y cálculos de resultados. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Desarrollo y MCP:** vuelven a funcionar scripts async y generadores, proyectos de la plantilla 10.1 y confirmaciones antes de sobrescribir registros. [Más información](../../2ProductDevelopment/MCP/2Usage.md)
    - **Integraciones e IA:** se corrigen permisos, filtros, valores predeterminados, conexiones externas, solicitudes firmadas y avisos cuando el servidor no está disponible. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Interfaz, listas y gráficos:** se corrigen la reconexión tras proxy, columnas duplicadas, imágenes en Linux y Docker, filtros de impresión, signos de dólar y controles dependientes. [Más información](../../Help/Administration/Skin2026.md)
    - **Informes, procesos y tareas:** se corrigen informes relacionados y Crystal Reports, procesos en listas filtradas y fechas y paradas de tareas programadas. [Más información](../../Help/Reporting/Newsandversionnotes.md)
    - **WebAPI y vistas:** se aplican los orígenes permitidos y los procesos solo se ejecutan sobre sus objetos; se corrigen los errores registrados y las consultas con subconsultas, ordenaciones y filtros. [Más información](../../Help/Programming/WebAPISecurity.md)

## Obsoleto

- **Actualizador:** Instala el Hosting Bundle de .NET 10 en tus servidores IIS antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **Despliegue:** Desde la 10.1 Flexygo usa jQuery 3 en lugar de jQuery 2.2.4: adapta el JavaScript y las plantillas de tu proyecto antes de actualizar, porque algunas cosas fallan desde el primer día. La vuelta a jQuery 2.2.4 desaparece en la 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Requisitos del sistema:** La base de datos de configuración requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md)
