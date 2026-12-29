# Mejoras de seguridad: qué adaptar al pasar a la 10.1 <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

!!! warning "Obligatorio revisarlo"
    Estos cambios pueden obligarte a adaptar tu producto o tu proyecto. Solo te afecta lo que uses.

Busca en cada tabla lo que notarás y qué hacer.

La columna **Desde** dice en qué versión entró cada cambio. Si tu aplicación ya está en esa versión o en una posterior, ya lo tienes. Si vienes de una versión anterior a la 10.0, mira también [qué revisar en cada versión](UpgradeNotes.md).

Pruébalo antes en un entorno de pruebas y **con un usuario normal**: a un administrador casi nunca se le aplican los permisos y ve más detalle en los errores.

## Procesos

| Qué notarás | Qué tienes que hacer | Desde |
|---|---|---|
| Un parámetro **oculto o bloqueado** toma el valor del registro, del usuario conectado o el que tiene configurado, aunque un botón o tu código mande otro | Revisa los botones y el JavaScript que mandan valores a esos parámetros. [Casos y cómo adaptarlos](../../MoreInformation/1FAQ/ProcessParamFromRecord.md) | 10.0.0.38 |
| Un proceso lanzado sin registro se para y dice qué parámetro lo necesita | Pásale el registro, o no le pases el objeto si no trabaja sobre uno. [Cómo hacerlo](../../MoreInformation/1FAQ/ProcessParamFromRecord.md#1-se-lanza-con-objeto-pero-sin-registro) | 10.0.0.42 |
| En el `SQLEnabled` de un proceso, lo que llega de la página cuenta como **un solo valor**, también si es una lista como `1,2,3` | Separa la lista en la consulta: `IN (SELECT value FROM STRING_SPLIT({{ids}}, ','))` | 10.0.0.38 |

## WebAPI e integraciones

| Qué notarás | Qué tienes que hacer | Desde |
|---|---|---|
| Un proceso pedido sobre un objeto en el que no está definido responde `400`. El usuario y el rol que lo ejecutan los pone el servidor | Llama a cada proceso con su objeto, o sin objeto si no tiene ninguno. [Procesos en la WebAPI](../../Help/Programming/WebAPISecurity.md#3-procesos-siempre-a-traves-de-su-objeto) | 10.0.0.40 |
| Si **Allowed Origins** no es `*`, lo que no esté en la lista recibe un `403`, también la app offline | Añade la dirección u origen de cada integración. Para la app offline, `http://localhost` (Android) y `capacitor://localhost` (iOS). [Orígenes permitidos](../../Help/Programming/WebAPISecurity.md#origins-101) | 10.0.0.60 |
| Un alta o una edición por la WebAPI que escribe un campo oculto o de solo lectura para el rol responde `403` y no guarda nada | Quita el campo de la llamada o da permiso al rol. [Campos que el rol no puede escribir](../../Help/Programming/WebAPISecurity.md#campos-no-permitidos) | 10.1 |
| El aviso de una decisión (`CallbackUrl`) no se envía a un servidor de la red interna | Añade su host a `DecisionCallbackAllowedHosts`. [Direcciones públicas e internas](../../Help/Programming/ApprovalsAndWebhooks.md#solo-a-direcciones-publicas) | 10.0.0.7 |
| El registro de la WebAPI no guarda los datos enviados en las llamadas correctas | Si los consultas o los reprocesas desde ahí, guárdalos en tu producto. [Registro de llamadas](../../Help/Programming/WebAPISecurity.md#origins-101) | 10.1 |

## Permisos

| Qué notarás | Qué tienes que hacer | Desde |
|---|---|---|
| `getView`, `getViewCount` y las plantillas que leen una vista de un objeto devuelven solo los registros que el rol puede listar. Sin ese permiso, salen vacías | Da al rol **Ver la colección** sobre ese objeto si tiene que ver los datos. [Permisos de objeto](../../Help/Administration/RolesAndPermissions/3Rules.md#objetos-ver-listar-crear-editar-borrar-imprimir) | 10.0.0.7 |
| El formulario de edición no se abre si el rol no puede ver el registro | Revisa la condición de **Ver** de los roles que editan. [Condiciones](../../Help/Administration/RolesAndPermissions/3Rules.md#condiciones-un-permiso-solo-para-algunos-registros) | 10.1 |
| Un objeto con **Can Print** (Puede imprimir) desmarcado en su ficha no ofrece imprimir ni informes a nadie, tampoco a los administradores. Exportar sigue igual | Márcalo en los objetos que se impriman. En una lista cuenta también el del objeto de sus registros | 10.1 |

## Pantallas, plantillas y HTML

| Qué notarás | Qué tienes que hacer | Desde |
|---|---|---|
| Una función entre llaves, como `{{miFuncion()}}`, guardada **dentro de un dato** se ve como texto | Escríbela en la plantilla, no en el dato | 10.0.0.35 |
| Las condiciones que tu código manda a listas, gráficos, kanban o planificadores tienen que ser una sola condición. Con `;`, `--` o paréntesis o comillas sin cerrar, sale un mensaje | Manda solo la condición, sin `AND` delante ni `ORDER BY` detrás | 10.0.0.38 |
| Un parámetro de vista con un valor de otro tipo da un error que dice cuál es y qué tipo espera | Manda un número, una fecha o un texto según el tipo del parámetro. [Parámetros de vista](../../Help/Programming/WebAPI.md#values-101) | 10.0.0.37 |
| Quien no es administrador ni diseñador ve un mensaje corto cuando falla la base de datos | Si tiene que leer un motivo, escríbelo tú en el procedimiento con `RAISERROR` o `THROW`. [Ejemplo](../../Help/Programming/CustomStored.md) | 10.0.0.38 |
| Los campos con editor HTML no conservan scripts, eventos como `onclick`, formularios, `svg` ni marcos que no sean de vídeo, como un mapa o un panel | Lleva ese contenido a un módulo de la página. [Limpieza de HTML](../../Help/Programming/Controls.md#html-101) | 10.1 |
| En los mensajes de validación, `<b>` o `<br>` se leen tal cual. Los popovers propios pierden sus botones y sus eventos | Quita las etiquetas de los mensajes y repasa tus popovers. [Qué cambia](JQuery3.md#2-que-cambia-y-como-se-arregla) | 10.1 |

## Acceso y configuración

| Qué notarás | Qué tienes que hacer | Desde |
|---|---|---|
| Las contraseñas y claves de `appsettings` se guardan cifradas con la llave de cada servidor. Copiadas tal cual a otro, la aplicación se para al arrancar y dice qué valor no puede leer | Lleva también la llave, o descifra antes de copiar. [Llevar la aplicación a otro servidor](../2ConfigWizard/EncryptedSettings.md#6-llevar-la-aplicacion-a-otro-servidor) | 10.0.0.7; la parada al arrancar, 10.0.0.78 |
| Crear una cuenta desde un formulario de registro propio responde `403` si el registro está apagado | Activa `UserRegistrationEnabled` si tu producto admite altas | 10.0.0.35 |
| Las conexiones a las bases de datos no salen en **Configuración de la aplicación** | Cámbialas en el `appsettings` del Backend. [Cambiar un valor cifrado](../2ConfigWizard/EncryptedSettings.md#cambiar-un-valor-cifrado-a-mano) | 10.1 |

Después de actualizar, [limpia los registros antiguos del Visor de eventos](../../MoreInformation/1FAQ/SecurityRecommendations.md#limpiar-visor): pueden contener contraseñas.

Si tu producto tiene su propia pantalla para poner la primera contraseña de un usuario, envía también la clave (token) del enlace del correo.
