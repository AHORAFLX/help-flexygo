# Versión 10.1

Flexygo 10.1 actualiza la plataforma a .NET 10 y facilita la gestión de actualizaciones, el control de la aplicación y el trabajo diario en la skin 2026. También incorpora mejoras para desplegar, desarrollar e integrar tus aplicaciones con más seguridad y agilidad.

## Lo más destacado

### Actualizaciones programadas

Programa una actualización para el día y la hora que elijas, consulta antes la vista previa del modo mantenimiento y cambia o cancela una actualización pendiente. Flexygo prepara la versión con antelación y la instala en segundo plano; los administradores reciben un aviso cuando termina o si no puede completarse.

![Actualizaciones programadas](../../docs_assets/images/Versions/Version10_1/scheduled-updates.png)

[Más información: gestión de versiones](../../1Deployment/3Updater/VersionManagement.md)

### Salud y recursos

Consulta en un único panel las alertas, recomendaciones, usuarios conectados, métricas y ajustes de la aplicación. También puedes revisar sugerencias para optimizarla, deshacer los índices propuestos y consultar los cambios registrados. El panel está disponible para administradores y desde el dashboard de la skin 2026.

![Salud y recursos](../../docs_assets/images/Versions/Version10_1/application-panel.png)

[Más información: salud y recursos](../../Help/Administration/HealthPanel.md)

### Actualización a .NET 10

Flexygo y sus paquetes de servidor y plugins del navegador pasan a .NET 10, con el objetivo de reducir vulnerabilidades. Antes de actualizar, instala el Hosting Bundle de .NET 10 en el servidor; los productos creados con Flexygo también deben actualizarse, y su compilación se detiene si detecta paquetes con vulnerabilidades críticas o altas.

![Actualización a .NET 10](../../docs_assets/images/Versions/Version10_1/net10-security.png)

[Más información: instalar .NET 10](../../1Deployment/3Updater/Net10Runtime.md)

## Otras novedades

### Actualizaciones

- **Comprobaciones previas:** consulta los problemas de la base de datos y los permisos necesarios antes de iniciar una actualización. [Más información](../../1Deployment/3Updater/UpdateFlow.md)
- **Avisos de retirada:** el asistente y las actualizaciones programadas señalan las funcionalidades que dejarán de estar disponibles y podrían afectar al proceso. [Más información](../../1Deployment/3Updater/UpgradeNotes.md)
- **Preparación y funcionamiento:** el Actualizador puede actualizarse a sí mismo, completar preparaciones más largas y dejar lista por la noche la siguiente versión; en Docker sigue los pasos del asistente y muestra un resumen. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Comprobaciones más rápidas:** las actualizaciones revisan antes las tablas sin cambios de usuario y la copia de la configuración; la ventana de cambio de versión también se cierra al restablecerse la conexión. [Más información](../../1Deployment/3Updater/UpdateFlow.md)

### Configuración y administración

- **Valores de configuración:** completa valores, formatos, iconos y alternativas usando datos de la página. [Más información](../../1Deployment/2ConfigWizard/Configuration.md)
- **Ajustes de la aplicación:** los administradores pueden consultar y modificar ajustes desde su pantalla; también puedes configurar cuánto duran las llamadas entre el frontend y el backend. [Más información](../../Help/Administration/AppSettings.md)
- **Panel de control:** filtra elementos por origen y objetos y colecciones por proyecto. En desarrollo, los cambios de configuración se aplican en la siguiente solicitud sin recargar la caché. [Más información](../../Help/Administration/ControlPanel.md)
- **Configuración segura:** las cadenas de conexión siguen cifradas durante la precarga de IIS, y la configuración de conexiones explica qué implica el atributo «encrypt». [Más información](../../1Deployment/2ConfigWizard/EncryptedSettings.md)
- **Avisos del sistema:** la supervisión mejora las alertas sobre tareas de limpieza desactivadas y copias de seguridad antiguas.

### Instalación y despliegue

- **Estado de la aplicación:** el endpoint `/health` permite comprobar si la aplicación y sus bases de datos están disponibles.
- **Recursos de despliegue:** el asesor de instalación compara la configuración y el espacio disponible con las recomendaciones de la calculadora, que ayuda a elegir servidores según el uso previsto.
- **Exportación de productos:** al exportar un proyecto como producto, puedes decidir si incluir el modelo de datos de su conexión. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)
- **Docker:** la documentación explica cómo actualizar mediante imágenes y cómo conservar las personalizaciones de la página de mantenimiento. [Más información](../../1Deployment/3Updater/DockerUpdate.md)
- **Instalaciones y actualizaciones:** se cargan más rápido las traducciones, los datos estáticos y otros contenidos.

### Desarrollo y configuración de objetos

- **Filtros de objetos:** créalos y configúralos desde el asistente de objetos, con las propiedades y los botones necesarios. [Más información](../../Help/Modules/ObjectFilters.md)
- **Tablas:** el asistente permite elegir el esquema al crear una tabla en una base de datos nueva.
- **Menús y colecciones:** gestiona los nodos del menú de la skin 2026 con el botón derecho y configura colecciones desde el banco de trabajo del objeto. [Más información](../../Help/Administration/Skin2026.md)
- **Scripts y procesos:** genera scripts desde el acceso rápido, usa C# 14 en procesos integrados y vistas recompiladas, y haz que los scripts respeten la cultura del usuario y esperen a que terminen los procesos.
- **Diseño de páginas:** coloca módulos con el botón derecho o arrastrándolos, y cambia la distribución desde una barra más clara. El atajo Ctrl+Mayús+M ya no abre esta opción sin permiso de diseño. [Más información](../../Help/Modules/ModuleManagement.md)
- **Exportación de proyectos:** consulta qué SDK de .NET se usará y recibe un aviso si es demasiado antiguo. [Más información](../../2ProductDevelopment/8ExportProject/2Reference.md)

### Interfaz y navegación

- **Skin 2026:** el buscador funciona en las pestañas Usuarios, Roles, Facultades y Perfiles; además, incorpora atajos para buscar, consultar favoritos y páginas recientes, navegar y trabajar con registros. [Más información](../../Help/Administration/Skin2026.md)
- **Diseñadores:** las marcas del editor de recorridos siguen al elemento seleccionado al desplazarte por la página, y los diseñadores entran automáticamente en modo de desarrollo al iniciar sesión.
- **Listas y kanban:** la búsqueda distingue entre filtrar la página actual y buscar en todos los resultados; los kanban muestran «Sin resultados» si no existe el registro del tablero. [Más información](../../Help/Modules/Kanban.md)
- **Menú lateral:** solo muestra Importar si hay una configuración de importación activa; al arrastrar, solo selecciona el menú si el gesto empieza sobre el mismo elemento.
- **Avisos y versiones:** los avisos de inicio aparecen ordenados y la información de actualización incluye parches y versiones beta. Los avisos también indican si WebSocket está bloqueado y quién ha activado el mantenimiento.
- **jQuery:** Flexygo pasa a jQuery 3 e indica qué código antiguo debes adaptar. [Más información](../../1Deployment/3Updater/JQuery3.md)

### Integraciones e inteligencia artificial

- **Correo con Microsoft 365:** envía los correos de la aplicación sin usar la contraseña de un usuario; los correos automáticos también se identifican para evitar respuestas automáticas y tickets duplicados. [Más información](../../1Deployment/2ConfigWizard/Microsoft365Mail.md)
- **Procedimientos y datos:** los procedimientos almacenados aceptan parámetros vacíos como NULL, y los objetos guardados con procedimientos JSON admiten claves numéricas y GUID al insertar o modificar registros. [Más información](../../Help/Programming/CustomStored.md)
- **Brevo:** añade o quita contactos de una lista indicando solo su correo electrónico.
- **Asistentes de IA:** consultan vistas de datos con parámetros y validan sus valores según el tipo declarado. Con MCP también pueden trabajar con pantallas de Flexygo, previa aprobación del usuario. [Más información](../../Help/AIAssistants/2Reference.md)
- **MCP:** mejora la aprobación de herramientas y permite seguir el progreso de procesos largos. [Más información](../../Help/AIAssistants/3Decisions.md)

### Seguridad y rendimiento

- **Protección de contenido:** el contenido de formularios, campos de edición y registros queda protegido frente a la ejecución de código peligroso.
- **Instaladores:** ya no incluyen la configuración de pruebas con credenciales locales.
- **Documentos PDF:** la firma queda protegida frente a una vulnerabilidad de seguridad.
- **Permisos de rol:** se respetan al consultar registros y guardar cambios. [Más información](../../Help/Administration/RolesAndPermissions/1Overview.md)
- **Carga de páginas:** páginas, módulos y procesos se abren más rápido al reutilizar sus definiciones en memoria. La configuración y varias pantallas también cargan antes, y la actualización de la base de datos muestra el avance de sus fases y tablas.

### Datos, informes y aplicaciones offline

- **Sincronización offline:** la sincronización sin conexión recibe documentos e imágenes, conserva su categoría y aplica las eliminaciones hechas en el dispositivo. [Más información](../../Help/OfflineApp/ReturnDataProcess.md)
- **Mapas:** elige Google, mapas abiertos o selección automática para mostrar mapas sin depender de una clave de Google. [Más información](../../Help/Modules/Maps.md)
- **Informes:** el diseñador ofrece más textos traducidos y puedes exportar informes y listados a Excel a la vez sin mezclar los archivos.
- **Procesos:** los parámetros ocultos o bloqueados admiten valores configurados y comprueban si pueden obtenerlos; los botones genéricos también pueden dejarse sin icono.
- **Validación de formularios:** los errores muestran sus traducciones en vez de limitarse al mensaje de campo obligatorio. [Más información](../../Help/Programming/FormValidators.md)

## Correcciones

??? note "Ver las correcciones de esta versión"

    - **Actualizador e instalación:** las actualizaciones esperan a que terminen las partes web y de servidor; se corrigen la reconexión, la carga de archivos tras actualizar y varios pasos del asistente, incluida la detección y reutilización de bases de datos.
    - **Configuración:** se corrigen el acceso a los ajustes, el guardado con la caché desactivada, el arranque con ajustes de solo lectura, la telemetría y la gestión de conexiones de bases de datos. [Más información](../../Help/Administration/AppSettings.md)
    - **Inicio de sesión y seguridad:** vuelven a funcionar la validación LDAP, los códigos SMS y el acceso con Microsoft en la aplicación offline. Se corrigen permisos, protección de datos, sesiones bloqueadas y vulnerabilidades; la WebAPI y MCP respetan los orígenes permitidos y los procesos definidos para cada objeto. [Más información](../../Help/Administration/RolesAndPermissions/4WebAPIMCP.md)
    - **Integraciones e IA:** se corrigen las búsquedas y validaciones offline, los valores predeterminados al crear registros y las solicitudes firmadas de webhooks. Los asistentes respetan filtros, permisos e idioma, y avisan cuando el servidor deja de estar disponible. [Más información](../../Help/AIAssistants/2Reference.md)
    - **Filtros, vistas y formularios:** vuelven a funcionar los filtros con fechas, comillas, tildes o llaves, los parámetros vacíos y los recuentos de vistas. También se corrigen el redimensionado de campos y las condiciones de listas, gráficos, kanban, planificadores y registros. [Más información](../../Help/Modules/ObjectFilters.md)
    - **Interfaz y listas:** se corrigen la reconexión tras un proxy HTTPS, el inicio con mucha actividad, los avisos sin leer, las columnas duplicadas y varios fallos de listas y vistas. También vuelven a mostrarse imágenes de diseños en Linux y Docker.
    - **Desarrollo y procesos:** vuelven a ejecutarse las funciones async y generadoras de scripts, y arrancan los proyectos de la plantilla 10.1. También se corrigen procesos sobre objetos con claves compuestas y las confirmaciones al sobrescribir datos mediante MCP. [Más información](../../2ProductDevelopment/MCP/4Tools.md)
    - **Informes y tareas programadas:** los informes relacionados usan el registro y los filtros adecuados, Crystal Reports funciona con autenticación de Windows y las agendas y tareas calculan fechas y finalizan correctamente al reiniciar o actualizar IIS.
    - **Registros y otros elementos:** se corrigen los valores de listas con dependencias, las exportaciones, la línea de tiempo, las notificaciones de la skin 2022 y varios fallos de seguridad, filtros, formularios y vistas.

## Obsoleto

- **Actualizador:** Instala el Hosting Bundle de .NET 10 en tus servidores IIS antes de actualizar a Flexygo 10.1. [Más información](../../1Deployment/3Updater/Net10Runtime.md)
- **Despliegue:** Desde la 10.1 Flexygo usa jQuery 3 en lugar de jQuery 2.2.4: adapta el JavaScript y las plantillas de tu proyecto antes de actualizar, porque algunas cosas fallan desde el primer día. La vuelta a jQuery 2.2.4 desaparece en la 10.2. [Más información](../../1Deployment/3Updater/JQuery3.md)
- **Requisitos del sistema:** La base de datos de configuración requiere SQL Server 2017 o posterior. [Más información](../../1Deployment/SystemRequirements.md)
