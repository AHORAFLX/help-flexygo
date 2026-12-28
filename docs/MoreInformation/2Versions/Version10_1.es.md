# Versión 10.1

Flexygo 10.1 mejora la gestión de actualizaciones y añade un panel para consultar la salud y los recursos de la aplicación. También actualiza la plataforma y amplía las opciones de configuración, desarrollo e integración.

## Lo más destacado

### Actualizaciones programadas

Programa, modifica o cancela una actualización desde la información de versión, y revisa la acción antes de confirmarla. La instalación se ejecuta a la hora prevista sin dejar abierta la pantalla; durante el proceso, el modo mantenimiento muestra un único aviso y se desactiva al terminar.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos

Consulta en un mismo panel las alertas, recomendaciones, usuarios conectados, métricas y ajustes de la aplicación. Puedes revisar sugerencias para optimizarla, deshacer los índices propuestos y consultar los cambios registrados. Está disponible para administradores y desde el dashboard de la skin 2026.

![Salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: panel de la aplicación](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo pasa a .NET 10 y actualiza los paquetes del servidor y los plugins del navegador para reducir vulnerabilidades. Antes de actualizar, instala el Hosting Bundle de .NET 10 en el servidor. Los productos creados con Flexygo también deben actualizarse.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: instalar .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones y despliegue

- **Comprobaciones previas:** consulta los problemas de base de datos, los permisos necesarios y las funciones que se retirarán antes de actualizar. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Actualizador:** puede actualizarse a sí mismo; las tareas de preparación pueden terminar aunque superen el tiempo de espera habitual. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Docker:** el proceso de actualización sigue un asistente y termina con un resumen; la preparación nocturna deja lista la siguiente versión. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Comprobación de disponibilidad:** el endpoint `/health` permite verificar si la aplicación y sus bases de datos responden.
- **Recursos de despliegue:** el asesor compara la configuración y el espacio disponibles con las recomendaciones de la calculadora de recursos.
- **Exportación de proyectos:** al exportar como producto, puedes decidir si incluyes el modelo de datos de la conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Configuración y administración

- **Configuración dinámica:** completa valores, formatos, iconos y alternativas con datos de la página.
- **Ajustes de la aplicación:** los administradores pueden consultarlos y modificarlos desde su pantalla de configuración. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra elementos por origen, y objetos y colecciones por proyecto. [Más información](../../Help/Administration/ControlPanel.md)
- **Cambios en desarrollo:** los cambios de configuración se aplican en la siguiente solicitud, sin recargar la caché.
- **Ajustes de conexión:** las cadenas permanecen cifradas durante la precarga de IIS y la configuración explica el atributo `encrypt`. [Más información](../../1Deployment/2ConfigWizard/EncryptedSettings.md)

### Herramientas de desarrollo

- **Filtros de objetos:** créalos y configúralos desde el asistente de objetos, con sus propiedades y botones. [Más información](../../Help/Modules/ObjectFilters.md)
- **Creación de tablas:** el asistente permite elegir el esquema al crear una tabla en una base de datos nueva.
- **Menús de la skin 2026:** gestiona los nodos con el botón derecho y genera scripts desde el acceso rápido. [Más información](../../Help/Administration/Skin2026.md)
- **Procesos y vistas:** los procesos integrados y las vistas recompiladas en tiempo de ejecución pueden usar C# 14.
- **Colecciones:** configúralas desde el banco de trabajo del objeto.
- **Colocación de módulos:** puedes usar el botón derecho o arrastrar los módulos, y cambiar su distribución desde una barra más clara. [Más información](../../Help/Modules/ModuleManagement.md)

### Seguridad y acceso

- **Verificación en dos pasos:** protege el inicio de sesión con una app de autenticación. [Más información](../../Help/Information/MFA.md)
- **Protección de contenido:** formularios, tooltips, popovers, registros y campos de edición evitan ejecutar código incluido en el contenido.
- **Permisos de visibilidad:** se respetan al consultar y guardar registros, también desde formularios y llamadas. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Instaladores:** dejan de incluir la configuración de pruebas con credenciales locales; también se protege la firma de documentos PDF.

### Integraciones e inteligencia artificial

- **Correo con Microsoft 365:** envía correos de la aplicación sin usar la contraseña de un usuario. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Asistentes de IA:** pueden trabajar con las pantallas de Flexygo mediante MCP, con aprobación del usuario, y consultar vistas con parámetros. [Más información](../../Help/AIAssistants/2Reference.md)
- **Procedimientos JSON:** admiten claves numéricas y GUID al insertar o modificar objetos; los parámetros vacíos pueden recibirse como NULL. [Más información](../../MoreInformation/3DidYouKnow/JSONCrudProcedures.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico.
- **MCP:** las aprobaciones de herramientas mejoran y puedes seguir el progreso de procesos largos. [Más información](../../Help/AIAssistants/3Decisions.md)

### Interfaz y aplicaciones sin conexión

- **Atajos de la skin 2026:** nuevos accesos para buscar, consultar favoritos y páginas recientes, navegar y trabajar con registros. [Más información](../../Help/Information/KeyboardShortcuts.md)
- **Búsqueda de usuarios y permisos:** el buscador de la skin 2026 también funciona en Usuarios, Roles, Facultades y Perfiles. [Más información](../../Help/Administration/Skin2026.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Sincronización sin conexión:** descarga documentos e imágenes, conserva los recursos propios de cada aplicación y los campos que no se han recibido. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Inicio de sesión:** los cambios de configuración aplican sus valores a parámetros ocultos o bloqueados de los procesos.

### Rendimiento e informes

- **Carga de la aplicación:** páginas, módulos y procesos se abren más rápido al reutilizar sus definiciones en memoria.
- **Instalación y actualizaciones:** cargan más rápido las traducciones, los datos estáticos y otros contenidos; la actualización de base de datos muestra el avance por fases y tablas.
- **Exportación de informes:** exporta informes y listados a Excel al mismo tiempo sin mezclar los archivos.
- **Diseñador de informes:** ofrece más textos traducidos en español, catalán, francés, italiano, portugués y alemán.

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizaciones:** la página ofrece versiones posteriores a la instalada y el proceso espera a que terminen las partes web y del servidor. [Más información](../../1Deployment/3Updater/VersionManagement.md)
    - **Configuración:** vuelven a funcionar el guardado inmediato, el arranque con ajustes de solo lectura y el envío de datos de diagnóstico. [Más información](../../Help/Administration/AppSettings.md)
    - **Instalación y despliegue:** los asistentes reconocen las bases de datos existentes y las que faltan; Flexygo inicia correctamente en IIS y Docker. [Más información](../../1Deployment/1Installer/Introduction.md)
    - **Filtros y vistas:** vuelven a admitir correctamente valores vacíos, fechas con zonas horarias distintas y textos con comillas, tildes o llaves. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Formularios y listas:** se corrigen el redimensionado de campos, los filtros y permisos de impresión, los valores dependientes y la presentación de ciertos contenidos.
    - **Desarrollo y procesos:** vuelven a ejecutarse los scripts async y generadores, y los proyectos de la plantilla 10.1 inician correctamente.
    - **Informes y tareas:** se corrigen los informes relacionados y los informes Crystal Reports con autenticación de Windows; las agendas y tareas programadas funcionan correctamente.
    - **Inicio de sesión:** se corrigen el acceso sin conexión con Microsoft, la verificación por SMS y la comprobación de contraseñas mediante LDAP.
    - **Integraciones y asistentes de IA:** se corrigen los permisos, filtros y valores predeterminados en MCP, WebAPI y webhooks, además de las conexiones externas. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Seguridad y navegación:** se corrigen problemas de permisos, sesiones, orígenes permitidos, contenido sensible y reconexión a través de un proxy HTTPS. [Más información](../../Help/Programming/WebAPISecurity.md)

## Obsoleto

- **IIS:** instala el Hosting Bundle de .NET 10 en el servidor antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **jQuery:** Flexygo 10.1 usa jQuery 3 en lugar de jQuery 2.2.4; adapta el JavaScript y las plantillas del proyecto a jQuery 3 antes de actualizar. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **SQL Server:** la base de datos de configuración requiere SQL Server 2017 o posterior; actualiza el servidor si usas una versión anterior. [Más información](../../1Deployment/SystemRequirements.md)
