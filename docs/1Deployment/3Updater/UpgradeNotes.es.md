# Qué revisar en cada versión

Aquí está todo lo que hay que revisar antes de actualizar, **ordenado por versión**. Solo tienes que mirar esta página, aunque saltes varias versiones de una vez.

!!! info "Cómo usarla"
    Revisa las versiones **posteriores a la que tienes instalada**, hasta la que vas a instalar, incluida. Por ejemplo, de la 10.0 a la 10.1, solo **Versión 10.1**; de la 1.4 a la 10.1, **Versión 10.0** y **Versión 10.1**.

Además, dos **recomendaciones** que valen para cualquier versión y hacen que la actualización tarde menos: [sacar los documentos de la carpeta custom](DocumentsOutsideCustom.md) y [mantener al día las tablas de registros](LogTables.md).

## En cualquier actualización { #siempre }

| Qué revisar | Cuándo te afecta |
|---|---|
| [Prerrequisitos, permisos y comprobaciones de base de datos](VersionManagement.md#prerrequisitos) | Si el asistente muestra errores o avisos |
| [Avisos y funciones retiradas](VersionManagement.md#elementos-retirados) | Si vas a actualizar ahora o a programar la actualización |

## Versión 10.1 { #version-10-1 }

El detalle de cada punto está más abajo o en su guía.

| Qué revisar | Cuándo te afecta |
|---|---|
| **Obligatorio.** [.NET 10 en los servidores](Net10Runtime.md) | Siempre en servidores IIS, y si compilas un producto. En Docker no hace falta |
| **Obligatorio.** [Etiquetas `<i/>` y código jQuery propio](JQuery3.md) | Si tu producto tiene JavaScript, plantillas o HTML propios |
| **Obligatorio.** [Mejoras de seguridad que pueden pedir cambios](SecurityChanges.md) | Si tu producto tiene procesos, permisos, pantallas o integraciones propias |
| **Obligatorio.** [SQL Server 2017 o superior](#3-configuracion-y-despliegue) | Si el servidor SQL es anterior a SQL Server 2017 |
| [Librerías que ya no vienen](#librerias-retiradas) | Si tu código usa SheetJS, pdfmake, lodash u otra de la lista |
| [Configuración cambiada por SQL](#configuracion-por-sql) | Si algo tuyo escribe directamente en la base de configuración |
| [Campos ocultos o de solo lectura que escribe una integración](../../Help/Programming/WebAPISecurity.md#campos-no-permitidos) | Si una integración crea o modifica registros |
| [Procesos integrados con C# 14](#5-para-quien-desarrolla-producto) | Si tienes procesos integrados en C# |

## Versión 10.0 { #version-10-0 }

| Qué revisar | Cuándo te afecta |
|---|---|
| [Pasar a la versión actual reinstalando](#reinstalar-1x) | Si tu aplicación está en la 1.0, la 1.1 o la 1.2 |
| [Cómo se ven los avisos en una 1.3 o una 1.4](#version-anterior) | Si tu aplicación está en la 1.3 o la 1.4 |
| [Llamadas a procesos por la WebAPI](#1-integraciones-por-la-webapi) | Si tienes integraciones que ejecutan procesos con `/webapi/exec` |
| [Columnas que lee una integración](#solo-se-sirven-las-propiedades-definidas) | Si una integración lee columnas que no son propiedad del objeto |
| [Proxy inverso y bloqueo de IP](#bloqueo-de-ip-por-intentos-fallidos-de-token) | Si la aplicación está detrás de un proxy o un balanceador |
| [Páginas propias de administración](#seguridad-de-nodo-y-seguridad-de-pagina) | Si creaste páginas que solo debe ver un administrador |
| [Hojas, interfaz y logo propios](#4-pasar-un-perfil-de-flexy2022-a-skin2026) | Si vas a pasar usuarios de flexy2022 a skin2026 |
| [Código propio sobre calendarios, formularios o iconos](#5-para-quien-desarrolla-producto) | Si tu producto tiene JavaScript o CSS a medida |

---

## Si vienes de una versión anterior { #version-anterior }

Lo que pasa al pulsar **Actualizar** depende de la versión que tienes instalada:

| Versión instalada | Qué pasa al actualizar | Qué hacer |
|---|---|---|
| **1.0** | Sale una ventana con el título **Unknown Error**, sin ningún texto dentro | No se puede actualizar desde esta pantalla: [reinstala sobre tu base de datos](#reinstalar-1x) |
| **1.1 y 1.2** | Sale **Update failed**, con `install.map.json not found` en los detalles. **Retry** (Reintentar) da el mismo error | No se puede actualizar desde esta pantalla: [reinstala sobre tu base de datos](#reinstalar-1x) |
| **1.3 y 1.4** | El asistente se para **una vez**, con los [avisos](VersionManagement.md#elementos-retirados) en rojo y el título **Some checks have failed** | **No es un error**: léelos y pulsa **Retry** para seguir |

<figure markdown="span">
  ![Avisos de Flexygo en rojo en una aplicación 1.4, con el texto «Read them and click Retry to go on. It is not an error»](../../docs_assets/images/VersionManagement/notices-1x-retry.png)
  <figcaption>Una aplicación 1.4. Los avisos piden leerlos y pulsar <b>Retry</b>. La captura es de una versión previa de la 10.1.</figcaption>
</figure>

En la 1.3 y la 1.4, al pulsar **Retry** los avisos no se repiten. Si después queda algo en rojo, eso sí hay que resolverlo. Si lo dejas y vuelves pasada una hora, los avisos salen otra vez.

### Una 1.4 se queda en «Update in progress» { #update-in-progress }

A veces la ventana se queda en el mismo paso y no avanza, sin decir nada:

1. Si pasan unos minutos sin cambios, **recarga la página** y vuelve a **Version Management**.
2. Si tu versión sigue siendo la 1.4, lanza la actualización otra vez.
3. Si vuelve a pasar, comprueba que el servidor tiene el [Hosting Bundle de .NET 10](Net10Runtime.md).

Si un paso sale **en rojo**, púlsalo: ahí está el motivo. Con **Cancel** vuelves a la lista de versiones y la aplicación sigue en la que tenías.

### Si la actualización de una 1.3 falla { #fallo-1-3 }

La aplicación vuelve sola a la versión que tenía, pero la pantalla de la 1.3 no siempre lo explica bien:

| Qué ves | Qué hacer |
|---|---|
| La pestaña se queda **en blanco** | **Recarga la página**, inicia sesión y vuelve a **Version Management** |
| Un aviso rojo que desaparece a los pocos segundos | Ahí está el motivo; por ejemplo, una carpeta que otro programa tenía abierta. Ciérralo y lanza la actualización otra vez |
| **Object reference not set to an instance of an object** al comprobar los requisitos | Pulsa **Retry** |

### Pasar de la 1.0, la 1.1 o la 1.2 a la versión actual { #reinstalar-1x }

El actualizador de estas versiones busca un fichero que los paquetes actuales ya no llevan. Por eso falla antes de empezar: tu aplicación no cambia y sigue abriendo como antes. Repetirlo no sirve.

<figure markdown="span">
  ![Ventana «Update failed» en una aplicación 1.2, con «install.map.json not found at expected path» en los detalles y los botones Cancel y Retry](../../docs_assets/images/VersionManagement/update-failed-1x.png)
  <figcaption>Una aplicación 1.2. Pulsa <b>Cancel</b> para volver a la lista de versiones.</figcaption>
</figure>

Para pasar a la versión actual, instálala **en una carpeta nueva** con el instalador y dale tu base de datos. El asistente de configuración mira su versión y, si es anterior, te ofrece actualizarla.

!!! danger "No desinstales la aplicación antigua desde el instalador"
    **Desinstalar** [borra la base de datos de configuración](../1Installer/Uninstall.md#confirmacion) de esa aplicación. Es la misma que vas a usar en la nueva, así que las dejarías a las dos sin ella, también si lo haces cuando ya has terminado.

!!! warning "Ensáyalo primero con una copia"
    Haz todo el recorrido una vez con las bases de datos restauradas **con otro nombre**, y comprueba ahí tu aplicación. Después repítelo con las de verdad.

#### Antes de empezar

- **Si el producto es tuyo**, necesitas primero una versión hecha con Flexygo 10: el instalador instala los paquetes que tú publicas. Empieza por [actualizar tu producto](../../2ProductDevelopment/3ProductManagement.md); para pasar de la 1.2 tiene su [guía de migración](../../2ProductDevelopment/4Migration131.md).
- **Comprueba el servidor**: [SQL Server 2017 o posterior](../SystemRequirements.md) y el Hosting Bundle de .NET que pide la versión nueva.
- **Lee el resto de esta página** y [los cambios de seguridad](SecurityChanges.md). El instalador no enseña los avisos que enseña el actualizador.

#### Paso a paso

1. **Avisa a los usuarios y para la aplicación antigua** en IIS: su sitio, o los grupos de aplicaciones del Frontend y del Backend. No la vuelvas a arrancar sobre la base de datos ya actualizada.
2. **Haz las copias de seguridad**, y comprueba que se pueden restaurar:
    - la base de datos de configuración;
    - **todas** las bases de datos de datos del producto: el asistente puede actualizarlas directamente, sin hacer antes una copia;
    - las carpetas del Frontend y del Backend enteras, con su carpeta `conf`.
3. **Instala la versión nueva.** En el instalador, elige tu producto y entra en [Despliegue](../1Installer/Deployment.md). Pon un **directorio físico nuevo** y un sitio o directorio virtual que no use la aplicación antigua. Al terminar, pulsa **Abrir aplicación**.
4. **Dale tu base de datos de configuración.** En el [paso 2 del asistente](../2ConfigWizard/Configuration.md#2-base-de-datos-de-configuracion), escribe el servidor y el nombre de la base que usaba la aplicación antigua y pulsa **Comprobar**. Tiene que decir **Hay una actualización disponible**. Pulsa **Actualizar y usar**.
    - Si dice **Se creará**, el servidor o el nombre no son los tuyos: corrígelos y no sigas hasta que la encuentre.
    - Si la actualización falla, pulsa **Ver detalles**: ahí está el motivo.
5. **Dale las bases de datos de datos**, [una a una](../2ConfigWizard/Configuration.md#4-bases-de-datos-de-datos), también con su nombre de siempre. Termina con el correo.
6. **Copia lo que es tuyo** de las carpetas antiguas a las nuevas. Nada de esto está en la base de datos:
    - la carpeta `custom` del Frontend (dentro de `wwwroot`) y la del Backend;
    - los ficheros tuyos que tengas fuera de `custom`, como documentos o imágenes;
    - los cambios que hicieras en `web.config`;
    - los valores propios de `conf`. Escríbelos en los ficheros nuevos, sin sustituirlos por los antiguos.
7. **Reinicia la aplicación y entra** con tu usuario de siempre. Revisa la [lista de comprobación](#version-10-0), tus pantallas y tus datos.
8. **Cambia la dirección** cuando todo esté bien: pasa el sitio o el nombre que usan los usuarios y las integraciones a la aplicación nueva. Después corrige `FrontendEndpoint` en el `conf` del Backend y `BackendEndpoint` en el del Frontend, si su dirección ha cambiado ([qué es cada uno](../2ConfigWizard/AppSettingsReference.md)).

**Si algo sale mal**, para la aplicación nueva, restaura las copias de **todas** las bases de datos y arranca la antigua.

**Para retirar la antigua**, quita su sitio y sus grupos de aplicaciones en el Administrador de IIS y guarda sus carpetas hasta que no las necesites. Desde entonces, la aplicación se actualiza desde [Gestión de versiones](VersionManagement.md).

---

## 1. Integraciones por la WebAPI

### Los procesos de un objeto se llaman con su objeto

Un proceso definido sobre un objeto se ejecuta **siempre a través de ese objeto**: `POST /webapi/exec/{Proceso}/{Objeto}/{id}`, o `POST /webapi/exec/{Proceso}/{Objeto}?filter=…` para la colección. Llamado sin objeto, responde `400`; una colección sin `filter` también. Los procesos que no cuelgan de ningún objeto se llaman igual que antes.

Las negativas tienen ahora su estado (`403` por rol, `404` si el registro no existe, `409` si su estado no lo permite) en lugar de un `500` o de un `200` con el error dentro. El detalle y la tabla de «antes y ahora» están en [Seguridad de la WebAPI](../../Help/Programming/WebAPISecurity.md).

!!! warning "Si generas el cliente desde el OpenAPI"
    El OpenAPI de cada token solo anuncia lo que su rol puede ver o ejecutar, la paginación es desde 0 y las operaciones tienen nombre propio. **Regenera el cliente** tras actualizar.

### Solo se sirven las propiedades definidas

El ajuste **`WebAPI_OnlyDefinedProperties`** viene **activado** (también si falta en la tabla de ajustes): la WebAPI y el servidor MCP devuelven solo las **propiedades definidas** del objeto y sus claves, en listas, registros, esquemas de alta y OpenAPI. Antes devolvían todas las columnas de la tabla, fueran propiedad o no.

Si una integración lee una columna que no es propiedad, defínela como propiedad del objeto o, si no hay más remedio, pon el ajuste a `false`.

### Bloqueo de IP por intentos fallidos de token

**50 intentos fallidos de `POST /token` en 60 segundos** desde la misma dirección la bloquean, **en toda la aplicación** (también la pantalla de entrada) y **sin fecha de fin**: sigue bloqueada hasta que un administrador quita la fila en **IP Lockouts**. Cuentan el usuario que no existe, la contraseña mala y el `refresh_token` inválido. Cada fallo queda en el log de la WebAPI.

| Ajuste | Por defecto | `0` |
|---|---|---|
| `WebAPI_MaxFailedTokenAttempts` | `50` | apaga el bloqueo |
| `WebAPI_FailedTokenInterval` | `60` (segundos) | apaga el bloqueo |

!!! danger "Detrás de un proxy, declara el proxy"
    Si la aplicación está detrás de un proxy inverso o un balanceador que no está en `ForwardedHeaders:KnownProxies`, todas las peticiones llegan con **la IP del proxy**: una integración con la contraseña caducada bloquea a **todos los usuarios**. Configúralo como se explica en [Despliegue tras un proxy inverso](../6ReverseProxy/index.md).

    Y si el Frontend y el Backend están en máquinas distintas, los dos necesitan la misma `JwtSettings:SecretKey`: el Frontend firma con ella la IP real del cliente.

### Otros cambios que nota un integrador

- **Filtros validados.** Un `filter` con comentarios (`--`), `;` o paréntesis o comillas sin cerrar responde `400`. El filtro de colección de un rol se aplica siempre a las filas; si no puede aplicarse, la petición falla en lugar de servirse sin filtro.
- **Fechas.** Las altas y ediciones por la WebAPI leen y escriben la fecha tal como está en la base, sin conversión de zona horaria. `GET /webapi/context` dice la zona del servidor (`serverTimeZone`, `serverUtcOffset`). Revisa los clientes que compensaban la zona.
- **Procesos *OnChange*.** En un alta por la WebAPI, el proceso de cambio de una propiedad se ejecuta aunque la propiedad no tenga dependientes.
- **Campos ocultos o de solo lectura.** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> Un alta o una edición que escribe un campo que el rol no puede ver o cambiar responde `403` y no guarda nada. [Cómo se ve y cómo se corrige](../../Help/Programming/WebAPISecurity.md#campos-no-permitidos).
- **Licencia.** Las operaciones de datos de la WebAPI exigen una licencia válida.

---

## 2. Seguridad y accesos

### Seguridad de nodo y seguridad de página

La seguridad de un **nodo** del menú solo decide si se **ve el acceso**: la página que abre sigue abriéndose escribiendo su dirección. Para que una página propia de administración no la vea nadie más, pon también **seguridad de página** (`allUsers` sin permiso). Administradores y diseñadores se saltan esa comprobación.

### Pantallas solo para administradores

**Cambiar perfil** del menú de usuario solo lo ven los administradores, y el modo desarrollo, los roles diseñadores. La búsqueda global en objetos del sistema (objetos, páginas, procesos…) solo se ofrece a administradores y diseñadores: lo que deba buscar un usuario normal se configura en sus búsquedas.

### Seguridad de procesos

Una regla de objeto y proceso sobre un objeto al que el proceso **no está vinculado** deja de aplicarse: se usa la regla general del proceso.

Las reglas **generales** son nuevas: se ponen por proceso (por rol, usuario o facultad) y protegen también los procesos que no cuelgan de ningún objeto. Sin reglas generales, cada proceso se comporta como antes.

### Otros cambios

- **Los cambios de rol y permisos** se aplican en unos segundos, sin que el usuario vuelva a entrar.
- **El proceso de después de entrar** (`AfterLoginProcess`) se ejecuta una sola vez y, si falla, el usuario entra igualmente y ve el error. Si contabas con él para impedir la entrada, revísalo.
- **Bloqueo de cuenta**: se configura con `UserLockoutMaxFailedAttempts` y `UserLockoutMinutes` (5 y 5). La propiedad `LockoutEndDateUtc` del usuario pasa a llamarse **`LockoutEnd`**: cámbiala en plantillas o código propio.
- **Avisos en vivo de altas y cambios**: un objeto con `InsertTriggerEvent`, `UpdateTriggerEvent` o `DeleteTriggerEvent` activos **empieza a avisar**; antes esas columnas no tenían efecto.
- **Una condición de seguridad de módulo que falla** ya no deja la página en blanco: el módulo se oculta y el error queda en el log.

---

## 3. Configuración y despliegue

| Qué | Ahora | Qué hacer |
|---|---|---|
| Servidor SQL | El requisito mínimo es **SQL Server 2017** o superior | Actualiza el servidor SQL antes de actualizar la aplicación. Ver [Requisitos del sistema](../SystemRequirements.md) |
| .NET de los servidores | Desde la 10.1, Flexygo funciona sobre **.NET 10** | Instala el Hosting Bundle de .NET 10 antes de actualizar. Ver [Instalar .NET 10 antes de actualizar a la 10.1](Net10Runtime.md) |
| Fichero de configuración | Se carga `appsettings.{Environment}.json`; `appsettings.Development.json` no se publica | Comprueba en qué fichero está tu configuración |
| Paquetes del actualizador | En `C:\ProgramData\Flexygo\Packages` (manda `FLEXYGO_PACKAGES_ROOT` si existe) | Permisos y espacio en la ruta nueva |
| Modo mantenimiento | Se activa desde el panel de la aplicación y deja fuera a todos salvo al administrador que lo activó. Se retiran los procesos de sistema `EnableMaintenanceMode` y `DisableMaintenanceMode` | Si los llamabas desde un botón o una integración, usa el panel |
| Tamaño de subida | Hasta 2 GB en Kestrel, IIS y `web.config` | Revisa el límite del proxy, si lo hay (en nginx, `client_max_body_size`) |
| Recursos estáticos | Comprimidos y con caché larga; la dirección cambia con el contenido | Revisa la caché de un CDN o proxy |
| Novedades en la pantalla de entrada | Se consultan a un servicio externo | Sin salida a internet, pon `DisableNews` a `true` |

**Tareas programadas nuevas.** La actualización añade tres tareas que se ponen en marcha solas:

- **Envío de webhooks** (`flxWebhookDispatcher`, cada minuto): envía los avisos a sistemas externos que estén pendientes y reintenta los que fallaron. Solo hace algo si has configurado webhooks de salida.
- **Escalado de tareas** (`flxTaskEscalation`, cada 5 minutos): las tareas de aprobación que pasan de su plazo se escalan a la persona indicada; si no indican a nadie, caducan.
- **Vigilancia de salud** (`HealthWatch`, cada 15 minutos): revisa lo mismo que el panel de salud (máquina, SQL Server, bases de datos, copias de seguridad, Frontend…) y, si algo está en alarma o en advertencia, avisa a los administradores en la campana. Las alarmas, además, por correo, si hay una cuenta de correo configurada. Cada aviso se manda una sola vez y no se repite hasta pasada una semana.

Revisa que la cuenta de correo esté configurada si quieres recibir las alarmas.

### La configuración no se cambia por SQL <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #configuracion-por-sql }

**No cambies la configuración escribiendo directamente en su base de datos.** Páginas, módulos, procesos, objetos y ajustes se cambian desde las pantallas de Flexygo.

Desde la 10.1 <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>, Flexygo guarda esa configuración en la memoria del servidor para responder más rápido. Un cambio hecho por SQL, a mano o desde un proceso propio, queda en la base de datos pero **no se ve en la aplicación**, ni siquiera al recargar la página con F5.

Si aun así alguien lo ha hecho, un administrador tiene que recargar la caché del servidor:

- **Skin 2026:** **Quick access** → **Reload cache**.
- **Flexy 2022:** menú de herramientas → **Reload Cache**.

Revisa si tu producto tiene procesos o tareas que escriban en las tablas de configuración.

---

## 4. Pasar un perfil de flexy2022 a skin2026

Actualizar **no cambia la piel** de nadie: cada usuario sigue con su perfil. Las **instalaciones nuevas** empiezan en skin2026, y un usuario nuevo hereda la piel de quien lo crea. Cuando decidas pasar un perfil a skin2026, revisa esto:

1. **Hojas propias.** Las hojas que diste de alta para la piel flexy2022 en **Skins_Css** no se cargan en skin2026, y no hay aviso. Lo que deba verse en las dos pieles va a **Plugins** como CSS (tipo `1`).
2. **Interfaz propio.** skin2026 usa sus propios menús (*Main Menu 2026*, *Work Area 2026*) y no tiene logo ni script propios. Lo cómodo es crear un interfaz 2026 copiado del de fábrica y llevar a él tus **nodos**, tu **logo**, tu **script** (las funciones globales que llaman tus plantillas) y tu **estilo**.
3. **Logo.** Con el lateral plegado, skin2026 busca junto a tu logo un `<nombre>-mini.<ext>`; si no lo encuentra, usa el logo reducido. La variante oscura se busca como `<nombre>-dark.<ext>`.
4. **CSS anidado.** Una hoja propia con anidamiento (`&`) funciona, pero se sirve **sin minificar**. Si importa el peso, escríbela sin anidar.

### Lo que también cambia en flexy2022

Algunas piezas se arreglaron en las dos pieles y ahora traen de serie lo que quizá ya te habías hecho a mano en tus hojas. Si ves un borde o un efecto duplicado, **quita tu parche**:

| Pieza | Qué cambió |
|---|---|
| Easy info | Estructura común de tarjeta; la tarjeta se pide con `mode="card"` en los parámetros del módulo, y los valores se muestran como texto (el HTML que devuelva el SQL ya no se interpreta). Ver [Easy info](../../Help/Modules/EasyInfo.md#0-al-actualizar-un-producto) |
| Calendarios | FullCalendar 6, con un aspecto parecido al anterior. Ver [Calendarios con FullCalendar 6](../../Help/Modules/SchedulerCalendarV10.md) |
| Listas | Agrupar por cualquier columna; la columna de acciones sigue delante |
| Fichas por defecto | Arriba, la tarjeta de decisión pendiente, solo cuando el registro tiene alguna |

!!! danger "Easy info: el HTML que devuelve el SQL ya no se interpreta"
    Los valores de un easy info se escriben como **texto**. Si el SQL de un easy info existente devuelve HTML (etiquetas, estilos, iconos), ahora se verá el código en lugar del formato, y la tarjeta puede quedar rota. Revisa los SQL de tus easy info antes de actualizar: qué cambia y qué hacer, en [Easy info · Al actualizar un producto](../../Help/Modules/EasyInfo.md#0-al-actualizar-un-producto).

---

## 5. Para quien desarrolla producto

- **Avisa a quien usa tu producto** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>: los avisos de Flexygo les llegan solos, así que no hace falta repetirlos. Avisa en tus notas de lo que cambia o se retira en **tu** producto. [Cómo hacerlo](../../2ProductDevelopment/3ProductManagement.md#avisar-dep).
- **Calendarios**: pasan a FullCalendar 6. Qué cambia y cómo migrar el código propio, con ejemplos, en [Calendarios con FullCalendar 6](../../Help/Modules/SchedulerCalendarV10.md#0-al-actualizar-un-producto).
- **Gráficas:** el módulo con ECharts es el que se recomienda a partir de ahora. Pasa a él tus gráficas siguiendo [Gráficas con ECharts](../../Help/Modules/ECharts.md#0-al-actualizar-un-producto); el módulo antiguo puede retirarse en una versión futura.
- **C# 14 en procesos y vistas** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>: los procesos integrados (código C# guardado en la configuración) se compilan con C# 14; antes, con C# 10. Las vistas que se recompilan en tiempo de ejecución también usan C# 14; antes, C# 12. Lo que ya compilaba sigue compilando, con una excepción: en C# 14, `field` dentro del `get` o el `set` de una propiedad es el campo interno de esa propiedad. Si tu proceso lee ahí un miembro propio llamado `field`, ya no compila y el error (CS9258) dice que escribas `this.field` o `@field`. Cámbialo así y vuelve a guardar el proceso.

| Qué | Antes | Ahora | Qué hacer |
|---|---|---|---|
| Formularios (solo código propio que toque su rejilla) | gridstack 0.2.5 (`data-gs-*`, `$(…).gridstack()`) | gridstack 12 (`gs-x`, `gs-y`, `gs-w`, `gs-h`, `GridStack.init`). Los formularios configurados se adaptan solos; por debajo de 768 px pasan a una columna | Si tu código toca la rejilla del formulario, busca `data-gs-`, `.gridstack(` y `gridstack-flexygo` |
| Font Awesome | 4.5 | 7 con compatibilidad v4: `fa fa-*` sigue funcionando | Revisa el CSS que ajusta anchos de icono (ahora tienen ancho fijo) |
| `flexygo.debug` | Llegaba a todos | Solo a diseñadores | Comprueba que existe antes de usarlo: `if (flexygo.debug && flexygo.debug.isDevelopMode())` |

### Librerías que ya no vienen <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #librerias-retiradas }

Si tu código usa alguna de estas librerías, inclúyela en tu producto, en una versión sin vulnerabilidades conocidas:

| Dónde | Ya no vienen | Qué hacer |
|---|---|---|
| Navegador | SheetJS (`XLSX`), pdfmake, jsPDF-AutoTable, lodash, mxGraph y Swagger UI | Añade la librería a tu producto y dala de alta en **Plugins** |
| Navegador | pdf.js solo se carga al firmar un PDF | Si la usas en otra pantalla, añade tu copia y dala de alta en **Plugins** |
| Paquetes de .NET | `Ardalis.ApiEndpoints`, `Abp.Web.Common`, `System.ServiceModel.Duplex`, `System.ServiceModel.Federation`, `System.ServiceModel.NetTcp` y `System.ServiceModel.Security` | Añade la referencia al proyecto que lo usa |

---

## 6. Exportar como proyecto

**Exportar como proyecto** (nuevo, solo para administradores) genera desde la aplicación instalada un zip con todo lo necesario para seguir desarrollándola como proyecto: configuración, ficheros estáticos y DLL viajan siempre.

- **Carpeta `custom`:** eliges qué carpetas y ficheros se incluyen, viendo el tamaño de cada uno. Salen desmarcados de entrada los repositorios de documentos e imágenes, las carpetas que la aplicación escribe mientras funciona y todo lo que pase de 100 MB.
- **Espacio en disco:** el zip se escribe en el disco del servidor, y antes se comprueba que haya sitio.

Revisa la selección de `custom` antes de pulsar **Export**. La guía completa está en [Exportar la aplicación como proyecto](../../2ProductDevelopment/8ExportProject/2Reference.md).
