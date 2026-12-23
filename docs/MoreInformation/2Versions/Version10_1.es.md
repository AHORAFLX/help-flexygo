# Versión 10.1

Antes de actualizar desde la 10.0 solo tienes que preparar dos cosas:

1. **[Instala .NET 10](../../1Deployment/3Updater/Net10Runtime.md)** en los servidores. Sin él, la 10.1 no arranca. Con Docker no hace falta: las imágenes ya lo llevan.
    - Si compilas tu propio producto, instala además el [SDK de .NET 10](../../1Deployment/3Updater/Net10Runtime.md#sdk-10) donde se compila.
2. **[Adapta tu código a jQuery 3](../../1Deployment/3Updater/JQuery3.md)** si tu producto tiene JavaScript o plantillas propias.

Con eso, actualiza desde [Gestión de versiones](../../1Deployment/3Updater/VersionManagement.md). El actualizador hace las copias y, si algo falla, vuelve a la versión anterior. Con Docker se actualiza [como siempre](../../1Deployment/3Updater/DockerUpdate.md).

Al actualizar desde la 10.0 verás un aviso con las [funciones que retira la 10.1](../../1Deployment/3Updater/VersionManagement.md#elementos-retirados). Si tu producto usa alguna función poco habitual, mira también [qué cambia al actualizar](../../1Deployment/3Updater/UpgradeNotes.md).

## Problemas que te puedes encontrar en el servidor { #server-101 }

Para quien administra el servidor. **No son pasos previos**: si tu 10.0 ya funciona bien en ese servidor, normalmente no tienes que tocar nada. Son los dos problemas más habituales y cómo dejarlos resueltos de primeras.

!!! warning "Hay un proxy delante y no deja pasar WebSockets"
    **Qué se nota:** la aplicación abre desde fuera, pero los avisos en tiempo real no llegan o se pierde la conexión, y dentro del servidor funciona bien.

    **Qué hacer:** permitir WebSockets en el proxy (Apache, nginx, IIS con ARR o un WAF). La guía trae [cómo comprobarlo y la configuración de cada proxy](../../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md), también si el IIS va por `https`.

!!! warning "IIS no deja pasar PUT y DELETE, o bloquea la aplicación"
    **Qué se nota:** la aplicación no abre y da **500.19** con el código **0x80070021**, o abre pero editar y borrar por la WebAPI da **405**.

    **Qué hacer:** permitir en IIS las secciones `modules` y `handlers`, y quitar WebDAV de la aplicación. La guía explica [cómo hacerlo para tu sitio o para todo el servidor](../../1Deployment/IisWebDav.md).

## Lo más destacado

### Salud y recursos { #health-101 }

En **Administración → Entorno → Salud y recursos**, abre una alerta para ver qué base o tarea necesita atención. Por ejemplo, si la última copia completa supera las 30 horas, comprueba cuándo terminó la última ejecución. Si una limpieza está desactivada, revisa qué filas quedan pendientes.

![Avisos de una copia antigua y una tarea desactivada](../../docs_assets/images/HealthPanel/backup-cleanup-es.png)

Si una operación dejaría menos del 15 % de espacio libre, revisa el alcance propuesto o libera espacio. Tanto este panel como el de configuración se adaptan también a la skin 2022.

Ve directo a lo que buscas:

- [Alarmas y avisos](../../Help/Administration/HealthPanel.md#salud) de la máquina, SQL Server y las copias de seguridad
- [Métricas](../../Help/Administration/HealthPanel.md#metricas): en qué se va el tiempo
- [Bloqueos, consultas lentas e índices](../../Help/Administration/HealthPanel.md#investigar)
- [Usuarios conectados](../../Help/Administration/HealthPanel.md#usuarios)
- [Calculadora de recursos](../../Help/Administration/HealthPanel.md#calculadora): qué servidor necesitas

### Programar una actualización { #schedule-101 }

Con la 10.1 ya instalada, puedes dejar programadas las actualizaciones siguientes:

1. En **Gestión de versiones**, elige la versión de destino y pulsa [**Programar actualización**](../../1Deployment/3Updater/VersionManagement.md#programar). Revisa la fecha y la hora. Después, una banda avisa de cuándo empieza: con **Gestionar** puedes cambiar la hora o cancelar la programación.
2. Lee los [elementos retirados](../../1Deployment/3Updater/VersionManagement.md#elementos-retirados) y su versión de retirada antes de confirmar.
3. Al llegar la hora, el actualizador comprueba los [prerrequisitos](../../1Deployment/3Updater/VersionManagement.md#prerrequisitos). Comprueba los permisos del actualizador y consulta los registros afectados antes de aplicar una corrección de base de datos.

![Versión de destino, fecha y funciones retiradas al programar](../../docs_assets/images/VersionManagement/removed-schedule-es.png)

La versión se prepara en segundo plano. Al empezar se activa el mantenimiento. Un error de prerrequisitos detiene el intento. Si solo hay avisos o persisten bloqueos tras los reintentos, quien programó la actualización tiene **10 minutos** para hacerse cargo. [Consultar el flujo, los avisos y la cancelación](../../1Deployment/3Updater/UpdateFlow.md).

En la misma ventana puedes [cerrar la aplicación a una hora](../../1Deployment/3Updater/VersionManagement.md#mantenimiento), [cambiar lo que leen los usuarios](../../1Deployment/3Updater/VersionManagement.md#pantalla-usuarios) y ver en el [historial](../../1Deployment/3Updater/VersionManagement.md#historial) qué se hizo y cuánto tardó.

### .NET 10 y compatibilidad del producto { #net-101 }

Ejecuta `dotnet --list-runtimes` en cada servidor de frontend y backend. Busca **Microsoft.AspNetCore.App 10.0.x**. En IIS, revisa el [Hosting Bundle de .NET 10](../../1Deployment/3Updater/Net10Runtime.md) antes de lanzar el actualizador.

Si la comprobación solo encuentra versiones anteriores, la actualización se detiene. Instala el runtime que falta y pulsa **Reintentar**. En el ejemplo, el frontend tiene las versiones 8 y 9.

![El actualizador bloquea la actualización porque falta .NET 10 en el frontend](../../docs_assets/images/Versions/Version10_1/runtime-es.png)

La 10.1 renueva las dependencias del servidor, incluida la biblioteca criptográfica, y los complementos del navegador. También protege la firma de PDF. Si personalizas la interfaz, revisa los avisos de **jQuery Migrate** en la consola y cierra las etiquetas de tus plantillas, por ejemplo `<i></i>`. Flexygo sirve jQuery 3.8.0. La vuelta de emergencia a 2.2.4 desaparece en 10.2. [Adaptar el proyecto a jQuery 3](../../1Deployment/3Updater/JQuery3.md).

## Instalación, actualización y despliegue { #install-101 }

- **Bases de datos.** El [asistente](../../1Deployment/2ConfigWizard/Configuration.md) distingue entre una base ausente y un fallo de acceso. Puedes reutilizar una configuración existente, y las bases de datos ya configuradas salen como hechas. Si no se puede leer el origen de paquetes, el asistente te deja indicar otro. Comprueba el destino validado antes de desplegar el modelo sobre una base existente, por ejemplo la de un ERP.
- **Progreso.** Sigue las fases y tablas de la actualización. Se acelera la comprobación de la copia de configuración y se omite la comparación detallada en tablas sin cambios de usuario. También se agilizan la carga de traducciones, datos estáticos, configuración y pantallas.
- **Preparación.** [UpdaterWarmup](../../1Deployment/3Updater/UpdateFlow.md) prepara la siguiente versión a la 1:00 y registra el resultado. Su descripción está disponible en alemán, catalán, español, francés, italiano y portugués. El actualizador puede actualizarse a sí mismo y completar preparaciones largas sin el tiempo de espera habitual.
- **Configuración del actualizador.** Consultarla completa requiere una sesión de administrador o el token de servicio. Solo ese token permite intercambiar el origen de paquetes y sus opciones entre aplicaciones. Los instaladores omiten la configuración de pruebas.
- **Docker.** Con Docker se actualiza [como siempre](../../1Deployment/3Updater/DockerUpdate.md). La página de mantenimiento conserva el diseño corporativo e indica que se recarga sola.
- **IIS.** La aplicación encuentra los archivos después de actualizar y arranca con opciones ASP.NET heredadas como la suplantación. Las tareas se detienen al reiniciar o actualizar. Si una no arranca, consulta el registro. [Diagnóstico de despliegue](../../4Troubleshooting/1Deployment.md).
- **Supervisión.** Consulta [`/health`](../../1Deployment/Architecture.md) incluso durante el mantenimiento. El estado 200 indica que responden frontend, backend y ambas bases. Un 503 identifica el componente con problemas. La reconexión también funciona tras un proxy HTTPS.
- **Productos.** Al [exportar](../../2ProductDevelopment/8ExportProject/2Reference.md), comprueba la ruta y la versión del SDK y decide si incluyes el modelo de la conexión del producto. La base del ERP no se puede seleccionar. Se corrige el inicio del frontend de la plantilla 10.1. Los procesos integrados y las vistas recompiladas en ejecución admiten C# 14.

## Configuración y acceso { #settings-101 }

- **Ajustes.** Los administradores pueden [consultar y cambiar la configuración](../../Help/Administration/AppSettings.md). Guardar vuelve a ser inmediato con la caché desactivada. Las conexiones se editan fuera de ese panel. Si el archivo de configuración es de solo lectura, Flexygo arranca y explica a los administradores cómo resolverlo. Revisa [qué hace `encrypt`](../../1Deployment/2ConfigWizard/EncryptedSettings.md) en el archivo de configuración.
- **Diagnóstico.** En el grupo Sistema, `BackendCallTimeoutSeconds` cambia el límite de las llamadas al backend en segundos, sin reiniciar. Sin valor válido se aplican 10 minutos. La telemetría vuelve a enviar los registros de diagnóstico y de producto.
- **Correo.** El correo del sistema, el que envía la propia aplicación, admite ahora [OAuth con Microsoft](../../1Deployment/2ConfigWizard/Microsoft365Mail.md), además de usuario y contraseña. Los avisos automáticos de seguridad y menciones se identifican para evitar respuestas automáticas y tickets duplicados. Usa [`AutoSubmitted`](../../Help/Information/MailAccountsSettings.md) en `SendTemplateMail` para tus propios avisos.
- **Inicio.** El aviso de recopilación de datos, el origen, la visita y las novedades aparecen por orden. Si cierras la visita, abre las novedades en la fila de versión, incluidos parches y betas. Las tarjetas de Salud, Versión y Licencia conservan el contenido mientras se actualizan.
- **Identificación.** La aplicación offline permite iniciar sesión con Microsoft sin abrir la aplicación web. LDAP valida la contraseña en el directorio. En [verificación en dos pasos](../../Help/Information/MFA.md), confirma el móvil para recibir códigos por SMS. Si falla el envío, vuelve a solicitarlo.
- **Cuentas y avisos.** Solo se pide el usuario si varias cuentas comparten correo. Al crear un usuario, el mensaje dice qué dato falla. Los avisos distinguen entre acceso denegado y página o módulo inexistente. Se conservan las preferencias y se corrigen los títulos de altas, los adjuntos de la bandeja de salida y los ajustes ausentes de módulos y procesos.

## Diseño de aplicaciones { #design-101 }

- **Panel de control.** [Filtra por origen y proyecto](../../Help/Administration/ControlPanel.md), selecciona el esquema de una tabla nueva y configura la colección desde el objeto. Sustituye los marcadores de campo antes de guardar una descripción. También puedes generar scripts desde el acceso rápido.
- **Configuración en vivo.** En `Development`, activa [`FlexygoDev:LiveConfig:Enabled=true`](../../Help/Administration/ControlPanel.md#live-101) para aplicar los cambios detectados del diseñador o de SQL en la siguiente petición. La opción viene desactivada. Guardar datos no vacía la caché de configuración.
- **Valores de página.** Los [formatos](../../Help/Templates/Formats.md), iconos, alternativas, `switch` e `isnull` se resuelven al completar valores de listas y menús. `fromnow` y `tonow` conservan la hora entre zonas. Búsquedas, filtros y condiciones aceptan comillas, tildes y llaves.
- **Formularios.** [Crea un filtro en el asistente de objetos](../../Help/Modules/ObjectFilters.md#wizard-101) y elige sus propiedades y botones. Puedes redimensionar campos tras añadirlos, eliminarlos o moverlos entre pestañas. Los errores muestran el mensaje de validación traducido que corresponda.
- **Scripts.** Puedes reabrir páginas con `let` o `const`, [esperar un proceso](../../Help/Programming/CommonFunctions.md#await-101), ocultar sus mensajes y localizar un módulo por nombre. Los scripts y el editor de tablas respetan la cultura del usuario al presentar números y fechas.
- **Skin 2026.** El diseñador entra en modo de desarrollo al iniciar sesión. Usa el botón derecho para editar el menú o [colocar módulos](../../Help/Administration/Skin2026.md#placement-101). También puedes arrastrarlos y cambiar la distribución. **Ctrl+Mayús+M** requiere permiso de diseño. En el editor de recorridos, las marcas siguen el desplazamiento, muestran el identificador de módulo y señalan dónde se insertará el paso.

## Integraciones y datos { #integrate-101 }

- **WebAPI.** Al crear registros por WebAPI, [omite las propiedades](../../Help/Programming/WebAPI.md#values-101) que deban recibir su valor predeterminado. Las vistas admiten parámetros vacíos y calculan los recuentos con subconsultas, ordenación propia y filtros de módulo.
- **Bases de datos.** Los [parámetros vacíos de procedimientos](../../Help/Programming/CustomStored.md#null-101) llegan como `NULL` por nombre o por posición. Se pueden recargar durante la llamada y los errores ocultan la contraseña de conexión. Los [procedimientos JSON](../../Help/Programming/UpdateTypes.md#keys-101) aceptan claves numéricas y GUID al insertar o modificar. Para MySQL usa 8.0 o posterior. Se corrige la primera consulta en 8.4.
- **Webhooks y correo.** Los [webhooks](../3DidYouKnow/Webhooks.md#signed-101) conservan la solicitud firmada y los archivos originales. La respuesta incluye el resultado y los avisos o errores, con las trazas y rutas ocultas para invitados. En [Brevo](../../Help/Connectors/SendinBlue.md), añade o quita contactos de una lista con su correo electrónico.

## Navegación y trabajo diario { #ui-101 }

- **Menú y búsqueda.** Prueba los [atajos de la skin 2026](../../Help/Information/KeyboardShortcuts.md) y busca en Usuarios, Roles, Facultades y Perfiles. Un arrastre solo selecciona el elemento en el que empieza. Importar aparece cuando hay una configuración de importación activa.
- **Rendimiento.** Páginas, módulos y procesos reutilizan definiciones en memoria. Recargar la caché o cambiar de idioma ya no espera al servidor de licencias. Tras un inicio con mucha actividad, menús y vistas siguen disponibles. En la skin 2026, al volver se conserva la posición y al recargar un módulo sigue visible el contenido anterior. Se resaltan los cambios de fila y el botón confirma el guardado.
- **Aspecto.** El distintivo cuenta todos los avisos sin leer y la skin 2022 recupera su estilo de notificaciones. Se eliminan columnas duplicadas de módulos y vuelven las imágenes de cinco diseños en Linux y Docker. En la skin 2026, el recortador y las vistas de esqueletos respetan el modo oscuro.
- **Edición.** Vuelven a funcionar los botones de conversación y el editor de tareas cron. Se pueden guardar formularios aunque falle una dependencia. La lista editable guarda la fila antes de cambiar de página. Los fallos de lectura o recuento muestran un error y solo administradores y diseñadores ven el SQL.

## Listas, calendarios y mapas { #lists-101 }

- **Alcance de la búsqueda.** En la skin 2026, la búsqueda rápida filtra la página cargada. Abre los filtros para buscar en todas. Las acciones combinan el filtro de módulo y el adicional. **Seleccionar todo** incluye todas las páginas. Los visores identifican al usuario conectado. Al desactivar **Can Print** se ocultan la impresión y los informes incluso para administradores. La exportación sigue disponible.
- **Valores de lista.** Las listas y vistas conservan los signos de dólar y las exportaciones tratan los valores como texto. En la skin 2026, los controles dependientes aparecen al cargar, reciben los datos de la fila y mantienen el foco. Pulsa **Esc** para restaurar el valor anterior.
- **Condiciones.** Las condiciones adicionales se validan antes de aplicarlas a listas, gráficos, kanban, planificadores y registros. Un [kanban](../../Help/Modules/Kanban.md) sin registro de tablero muestra «Sin resultados».
- **Agenda y línea de tiempo.** Se corrigen las fechas y se muestra la hora de fin de los eventos de día completo. Puedes dejar vacíos los campos opcionales de la leyenda. En la línea de tiempo, toca dos veces para actualizar un elemento. Puedes enfocar eventos sin fecha de fin.
- **Mapas.** Elige [Google, mapas abiertos o selección automática](../../Help/Modules/Maps.md). Si falta la clave de Google o se rechaza, la opción automática puede usar MapLibre con OpenFreeMap.

## Informes y procesos { #reports-101 }

- **Informes.** El diseñador amplía las traducciones en alemán, catalán, español, francés, italiano y portugués. Los informes relacionados respetan el registro y sus filtros. Se pueden exportar informes y listados a Excel a la vez sin mezclar los archivos. Crystal Reports funciona con autenticación de Windows en la base de datos.
- **Procesos.** Comprueba los [parámetros del registro](../1FAQ/ProcessParamFromRecord.md). Los ocultos o bloqueados conservan los valores configurados. Si falta un registro necesario, el aviso identifica el parámetro. Las listas filtradas admiten claves compuestas sin identificador único. Se traducen las descripciones de «Dónde se ejecuta» y puedes dejar un botón genérico sin icono.

## Permisos, seguridad y diagnóstico { #security-101 }

- **Registros.** La WebAPI registra el código real de error, oculta datos sensibles y omite el contenido enviado en llamadas correctas. También se oculta la contraseña del certificado. La configuración inicial se conserva al reiniciar.
- **Llamadas externas.** Usa Scalar para consultar la WebAPI. La ruta antigua de Swagger UI ya no está disponible. [Revisa los orígenes permitidos](../../Help/Programming/WebAPISecurity.md#origins-101) en la WebAPI. Se respetan los permisos de lectura y edición del rol. Los procesos solo se ejecutan sobre su objeto y la identidad procede del servidor.
- **Contenido.** [`SanitizeHtmlEdit`](../../Help/Programming/Controls.md#html-101) está activo de forma predeterminada y limpia el contenido de los campos al guardarlos y mostrarlos. Revisa los textos de ayuda emergentes personalizados. Los mensajes de validación muestran etiquetas como `<b>` literalmente. Las listas y vistas presentan los nombres y correos como texto.
