# Versión 10.1

Flexygo 10.1 facilita las actualizaciones y reúne la salud, las métricas y la configuración de la aplicación en un solo panel. También actualiza la plataforma a .NET 10 y mejora el despliegue, las herramientas de desarrollo y la seguridad.

## Lo más destacado

### Actualizaciones programadas

Programa una actualización para que se ejecute en segundo plano a la hora que elijas, y cámbiala o cancélala antes de que empiece. Al comenzar, se activa el modo mantenimiento; al terminar, la aplicación vuelve a estar disponible. Los administradores reciben avisos y pueden revisar una vista previa.

[Más información: flujo de actualización](../../1Deployment/3Updater/UpdateFlow.md)

### Salud y recursos

Consulta alertas, recomendaciones, usuarios conectados, métricas y ajustes desde un único panel. También puedes revisar sugerencias para optimizar la aplicación, deshacer los índices recomendados y consultar los cambios registrados. Está disponible para administradores y desde el dashboard de la skin 2026.

[Más información: panel de salud](../../Help/Administration/HealthPanel.md)

### Flexygo sobre .NET 10

Flexygo pasa a .NET 10 y deja de usar paquetes de servidor con vulnerabilidades conocidas. Antes de actualizar, instala en el servidor el Hosting Bundle de .NET 10; los productos creados con Flexygo también deben actualizarse con `flexygo-product update`. Las compilaciones se detendrán si detectan paquetes con vulnerabilidades críticas o altas.

[Más información: requisitos de .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones e instalación

- **Antes de actualizar:** consulta los problemas de base de datos, los permisos necesarios y las funcionalidades que se retirarán. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Preparación:** el Actualizador puede actualizarse a sí mismo, completar tareas largas y preparar cada noche la siguiente versión. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** sigue un asistente para actualizar y consulta un resumen del resultado al terminar. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Comprobaciones más rápidas:** las actualizaciones revisan antes las tablas sin cambios de usuario y la copia de configuración. [Más información](../../1Deployment/3Updater/UpdateFlow.md)

### Configuración y correo

- **Valores y formatos:** completa valores de página, listas y menús, y aplica formatos a los datos desde la configuración. [Más información](../../Help/Templates/Formats.md)
- **Ajustes de la aplicación:** los administradores pueden consultar y modificar los ajustes desde su pantalla; en desarrollo, los cambios se aplican en la siguiente solicitud. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** separa los elementos por origen y los objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Correo con Microsoft 365:** envía correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)

### Despliegue y productos

- **Estado de la aplicación:** el endpoint `/health` permite comprobar si la aplicación y sus bases de datos están disponibles. [Más información](../../1Deployment/Architecture.md)
- **Recursos de despliegue:** el asesor de instalación compara la configuración y el espacio disponible con las recomendaciones de la calculadora de recursos. [Más información](../../1Deployment/SystemRequirements.md)
- **Tamaño del despliegue:** calcula los servidores recomendados según las características de uso. [Más información](../../1Deployment/SystemRequirements.md)
- **Exportar un producto:** elige si quieres incluir el modelo de datos de la conexión del proyecto. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Herramientas de desarrollo

- **Filtros:** créalos y configúralos desde el asistente de objetos. [Más información](../../Help/Modules/ObjectFilters.md)
- **Tablas:** selecciona el esquema al crear una tabla en una base de datos nueva.
- **Módulos:** colócalos con el botón derecho o arrastrándolos, y cambia su distribución; el atajo Ctrl+Mayús+M requiere permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Scripts y colecciones:** genera scripts desde el acceso rápido y configura colecciones desde el banco de trabajo del objeto.
- **C# 14:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar esta versión.

### Integraciones e inteligencia artificial

- **Procedimientos almacenados:** admite parámetros vacíos como NULL y claves numéricas o GUID en operaciones con procedimientos JSON. [Más información](../../Help/Programming/CustomStored.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico.
- **Asistentes de IA:** consulta vistas de datos con parámetros y valida sus valores según el tipo declarado. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP y pantallas:** los asistentes pueden trabajar con pantallas de Flexygo si el usuario lo aprueba. [Más información](../../Help/AIAssistants/2Reference.md)

### Interfaz y experiencia de uso

- **Atajos de la skin 2026:** busca, navega, trabaja con registros y accede a opciones de diseño mediante el teclado. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Búsqueda de administración:** el cuadro de búsqueda de la skin 2026 funciona en Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Diseño de menús:** en la skin 2026 puedes editar y administrar el menú con el botón derecho. [Más información](../../Help/Administration/Skin2026.md)
- **Búsqueda en listas:** distingue entre filtrar la página actual y buscar en todos los resultados; los kanban indican cuando no hay resultados. [Más información](../../Help/Modules/Kanban.md)

### Rendimiento e informes

- **Carga más rápida:** páginas, módulos, procesos, ajustes y varias pantallas reutilizan información para abrirse antes.
- **Actualización de base de datos:** muestra el avance de sus fases y tablas. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Exportaciones a Excel:** puedes exportar informes y listados a la vez sin que se mezclen los archivos.
- **Informes:** el diseñador ofrece más textos traducidos en español, catalán, francés, italiano, portugués y alemán.

### Seguridad y compatibilidad

- **Contenido protegido:** formularios, registros, listas y popovers evitan que se ejecute código no deseado. [Más información](../../MoreInformation/4Security/SecureDevelopmentGuide.md)
- **Roles:** las restricciones de visibilidad y edición también se aplican al consultar y guardar registros. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Instaladores:** dejan de incluir la configuración de pruebas con credenciales locales. [Más información](../../MoreInformation/4Security/SecureConfigurationGuide.md)
- **Skin 2026:** el recortador de imágenes y las vistas de esqueletos se adaptan al modo oscuro, y la navegación conserva mejor el contexto. [Más información](../../Help/Administration/Skin2026.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Instalación y despliegue:** la aplicación encuentra sus archivos tras actualizarse, inicia en IIS con ajustes ASP.NET heredados y reutiliza bases de datos existentes. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Configuración:** se corrigen la visualización de descripciones, el guardado de ajustes, la telemetría y el tratamiento de conexiones. [Más información](../../Help/Administration/AppSettings.md)
    - **Filtros, formularios y vistas:** vuelven a funcionar con fechas, zonas horarias, caracteres especiales, parámetros vacíos y cambios en el diseñador.
    - **Herramientas y procesos:** se corrigen el inicio de proyectos, los scripts, las confirmaciones MCP y la ejecución de procesos con claves compuestas. [Más información](../../Help/Programming/Events.md)
    - **Inicio de sesión:** vuelven a funcionar el acceso con Microsoft sin conexión, los códigos SMS y la validación de contraseñas LDAP.
    - **Integraciones e IA:** se corrigen los valores predeterminados, webhooks, conexiones MySQL y consultas MCP, respetando filtros, permisos y sesiones. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Seguridad:** se corrigen vulnerabilidades y controles de acceso en registros, Swagger UI, WebAPI y MCP. [Más información](../../Help/Programming/WebAPISecurity.md)
    - **Interfaz y listas:** se recuperan la reconexión tras un proxy HTTPS, la carga de páginas y menús, los avisos y la visualización de datos.
    - **Informes y agenda:** se corrigen los informes relacionados, Crystal Reports con autenticación de Windows, las fechas y las tareas programadas. [Más información](../../Help/Modules/SchedulerCalendar.md)

## Obsoleto

- **jQuery 2.2.4:** se retirará en Flexygo 10.2; adapta tus proyectos a jQuery 3 antes de actualizar. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Diseñador GIPE:** deja de estar disponible; gestiona los flujos de trabajo desde la página de edición genérica.
