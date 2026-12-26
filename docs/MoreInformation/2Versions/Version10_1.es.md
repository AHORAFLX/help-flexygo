# Versión 10.1

Flexygo 10.1 facilita la gestión de actualizaciones y da más visibilidad al estado y la configuración de tus aplicaciones. También actualiza la plataforma a .NET 10 y reúne mejoras para el despliegue, el desarrollo, la seguridad y el trabajo diario.

## Lo más destacado

### Actualizaciones programadas

Programa, cambia o cancela una actualización desde la información de versión, y revisa la acción antes de confirmarla. La versión se prepara con antelación y se instala a la hora prevista, aunque cierres la pantalla; durante el proceso se activa el modo mantenimiento y, al terminar, la aplicación vuelve a estar disponible.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos

Consulta en un único panel las alertas, recomendaciones, personas conectadas, métricas y ajustes de la aplicación. También puedes revisar sugerencias para optimizarla, deshacer los índices propuestos y ver los cambios registrados. Está disponible para administradores y desde el dashboard de la skin 2026.

![Salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de salud](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y renueva los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala .NET 10 Hosting Bundle en el servidor. Los productos creados con Flexygo también deben actualizarse con `flexygo-product update`.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: requisitos de .NET](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones e instalación

- **Antes de actualizar:** consulta los problemas de base de datos, los permisos necesarios, las funciones que se retiran y los avisos posibles. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo y completar tareas de preparación aunque superen el tiempo de espera habitual. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** la actualización sigue un asistente y termina con un resumen; la guía explica cómo actualizar con imágenes y conservar las personalizaciones de mantenimiento. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Preparación en segundo plano:** deja lista cada noche la siguiente versión para acelerar las actualizaciones. [Más información](../../1Deployment/3Updater/VersionManagement.md)
- **Instalación y actualización:** cargan más rápido las traducciones, los datos estáticos y otros contenidos.

### Administración y configuración

- **Configuración desde la página:** completa valores, formatos, iconos y alternativas con datos de la propia página.
- **Ajustes de la aplicación:** los administradores pueden consultarlos y modificarlos desde su pantalla de configuración. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra elementos por origen, y objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Cambios de configuración:** en desarrollo se aplican en la siguiente solicitud, sin recargar la caché; también puedes ajustar cuánto duran las llamadas entre frontend y backend. [Más información](../../1Deployment/2ConfigWizard/AppSettingsReference.md)
- **Conexiones cifradas:** las cadenas de conexión siguen cifradas durante la precarga de IIS, y la configuración explica el atributo «encrypt». [Más información](../../1Deployment/2ConfigWizard/EncryptedSettings.md)

### Despliegue y correo

- **Correo con Microsoft 365:** envía correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Comprobación de disponibilidad:** el endpoint `/health` permite verificar si la aplicación y sus bases de datos están disponibles.
- **Asesor de instalación:** compara la configuración y el espacio disponible con las recomendaciones de la calculadora de recursos.
- **Recursos del despliegue:** calcula los servidores recomendados según las características de uso.
- **Exportar un proyecto:** al convertirlo en producto, puedes decidir si incluyes el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Desarrollo y diseño

- **Filtros:** crea y configura filtros desde el asistente de objetos, con las propiedades y los botones necesarios. [Más información](../../Help/Modules/ObjectFilters.md)
- **Crear tablas:** el asistente permite elegir el esquema al crear una tabla en una base de datos nueva.
- **Menús en la skin 2026:** gestiona sus nodos con el botón derecho. [Más información](../../Help/Administration/Skin2026.md)
- **Acceso rápido:** genera scripts desde este acceso, igual que desde el panel de control. [Más información](../../Help/Administration/ControlPanel.md)
- **C# 14:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar esta versión.
- **Colecciones:** configúralas desde el banco de trabajo del objeto.

### Integraciones y aplicaciones sin conexión

- **Procedimientos y objetos JSON:** admiten parámetros vacíos como `NULL` y claves numéricas o GUID al guardar registros. [Más información](../../Help/Programming/CustomStored.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico.
- **Sincronización sin conexión:** descarga documentos e imágenes y conserva los recursos propios de cada aplicación. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Campos sin conexión:** la sincronización conserva los campos que no se han recibido y los campos ocultos al enviar cambios. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Asistentes de IA:** consultan vistas de datos con parámetros y validan sus valores; los conectados por MCP pueden trabajar con pantallas de Flexygo si el usuario lo aprueba. [Más información](../../Help/AIAssistants/2Reference.md)

### Interfaz y experiencia de uso

- **Búsqueda en la skin 2026:** funciona en las pestañas Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Atajos de la skin 2026:** agilizan la búsqueda, el acceso a favoritos y páginas recientes, la navegación y el trabajo con registros. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Mapas:** elige Google, mapas abiertos o selección automática, sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Avisos del sistema:** la supervisión señala las tareas de limpieza desactivadas y las copias de seguridad antiguas.
- **Parámetros de procesos:** los parámetros ocultos o bloqueados aceptan valores configurados y comprueban si pueden obtenerlos.
- **Protección de contenido:** se protege frente a código peligroso el contenido de formularios, campos de edición y registros.

### Experiencia para desarrolladores

- **SDK de .NET:** al exportar un proyecto, puedes consultar qué SDK se usará y recibir un aviso si es demasiado antiguo. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Cambios del diseñador y MCP:** se aplican en la siguiente solicitud, sin vaciar la caché al guardar datos. [Más información](../../2ProductDevelopment/MCP/4Tools.md)
- **Scripts:** respetan la cultura del usuario y permiten esperar a que terminen los procesos.
- **Editor de recorridos:** las marcas siguen al elemento seleccionado al desplazarte por la página.
- **Colocación de módulos:** usa el botón derecho o arrastra los módulos, y cambia la distribución desde una barra más clara. [Más información](../../Help/Modules/ModuleManagement.md)

### Rendimiento, informes y compatibilidad

- **Diseñador de informes:** amplía los textos traducidos al español, catalán, francés, italiano, portugués y alemán.
- **Exportación a Excel:** puedes exportar informes y listados a la vez sin que se mezclen los archivos.
- **Páginas, módulos y procesos:** abren más rápido al reutilizar sus definiciones en memoria.
- **Carga y actualización:** la configuración y varias pantallas cargan más rápido; la actualización de la base de datos muestra el avance de sus fases y tablas.
- **Correo automático:** los mensajes se identifican para evitar respuestas automáticas y tickets duplicados.
- **Listas y kanban:** la búsqueda distingue entre la página actual y todos los resultados, y el kanban indica cuando no hay registros para el tablero. [Más información](../../Help/Modules/Kanban.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizador:** ofrece solo versiones posteriores, espera a que terminen los pasos web y del servidor, y recupera correctamente la conexión y el acceso a su configuración. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
    - **Configuración:** se corrigen el acceso a los ajustes, el guardado, la telemetría, el arranque con ajustes de solo lectura y el uso de conexiones y marcadores. [Más información](../../Help/Administration/AppSettings.md)
    - **Instalación y despliegue:** los asistentes reconocen las bases de datos existentes o ausentes, permiten continuar con otro origen de paquetes y Flexygo vuelve a arrancar tras actualizar en IIS. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Inicio de sesión y seguridad:** se corrigen el acceso con Microsoft sin conexión, los códigos SMS y LDAP; se respetan permisos, se protegen datos y se cierran vulnerabilidades conocidas. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
    - **WebAPI, MCP e integraciones:** se aplican los orígenes permitidos y los permisos, se limita la ejecución de procesos a sus objetos y se corrigen búsquedas, conexiones y webhooks. [Más información](../../Help/Programming/WebAPISecurity.md)
    - **Inteligencia artificial:** los filtros, esquemas, totales y cálculos respetan permisos e idioma, y los asistentes informan cuando la aplicación se reinicia o deja de estar disponible. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Filtros y vistas:** vuelven a funcionar los valores con comillas, tildes o llaves, las fechas con zonas horarias distintas y los parámetros vacíos; también se corrigen recuentos y ordenaciones. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Formularios, listas y registros:** se corrigen el redimensionado, los valores dependientes, los filtros y permisos de impresión, las exportaciones y varios fallos de visualización y edición. [Más información](../../Help/Modules/Modules.md)
    - **Interfaz y procesos:** se recuperan la reconexión tras un proxy HTTPS, la navegación tras inicios con mucha actividad, la ejecución de scripts y la gestión correcta de tareas programadas.
    - **Informes, inicio y skins:** se corrigen los informes relacionados y Crystal Reports, el contenido de las tarjetas de inicio y la presentación de imágenes y notificaciones en distintas skins.

## Obsoleto

- **jQuery:** Flexygo 10.1 usa jQuery 3 en lugar de jQuery 2.2.4. Adapta el JavaScript y las plantillas de tu proyecto; la opción de volver a jQuery 2.2.4 desaparece en la versión 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** la base de datos de configuración requiere SQL Server 2017 o posterior; actualiza las versiones anteriores. [Más información](../../1Deployment/SystemRequirements.md)
- **Actualizador:** Instala el Hosting Bundle de .NET 10 en tus servidores IIS antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
