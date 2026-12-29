# Un parámetro de proceso no toma el valor que le paso

Si al lanzar un proceso aparece este error:

```
Parameter RequestId takes its value from the record ({{RequestId}}) and the process was run without a record
```

o el proceso se ejecuta con un valor distinto del que le has pasado, el parámetro está **oculto** o **bloqueado** y su valor lo decide el servidor.

Por seguridad, Flexygo **ignora el valor que llega desde el navegador** para esos parámetros, venga del formulario, de los valores por defecto de la página o de código como `flexygo.nav.execProcess` o `flexygo.Process.run`. El usuario no puede cambiar ese valor en el formulario, así que tampoco se acepta por otra vía.

## Cuándo decide el servidor

Un parámetro oculto o bloqueado toma el valor del servidor si su valor por defecto es uno de estos:

| Valor por defecto | Qué valor recibe el proceso |
|---|---|
| Un campo del registro, por ejemplo `{{RequestId}}` | El del registro sobre el que se lanza el proceso. Cuenta cualquier columna de la tabla del objeto, no solo las propiedades configuradas |
| El usuario o su contexto: `{{currentReference}}`, `{{currentRole}}`, `{{currentUserCultureId}}`, una variable de contexto… | El del usuario conectado |
| Una fecha: `{{currentDate}}`, `{{currentDateTime}}`… | La del servidor |
| Un valor fijo, por ejemplo `2`, en un parámetro **bloqueado** | Ese valor fijo |

En cualquier otro caso se usa el valor que llega:

- el parámetro es visible y no está bloqueado;
- no tiene valor por defecto;
- el valor por defecto lleva algún `{{…}}` que solo puede dar la página, porque no es campo del registro, ni del usuario, ni una fecha;
- es un valor fijo en un parámetro oculto pero no bloqueado.

Si el proceso se abre con su **formulario**, no cambia nada: el formulario enseña y envía el valor del servidor. Lo que cambia es lanzarlo **directamente** con valores: procesos con todos los parámetros ocultos que reciben los valores por defecto de la página, `execProcess` con parámetros, `flexygo.Process.run`, procesos encadenados, o `JSforParams` y `LoadProcessName` que cambian el valor de un parámetro oculto.

## Casos y cómo adaptarlos

### 1. Se lanza con objeto pero sin registro

Aparece el error de arriba: el valor por defecto es un campo del registro y no hay registro del que sacarlo. Por ejemplo, un botón con `objectname="MiObjeto"` y `objectwhere=""`.

- **Pásale el `objectWhere` del registro**. El parámetro toma su valor y no hace falta mandarlo:

    ```javascript
    // Antes: sin registro, el valor que se manda se ignora
    flexygo.nav.execProcess('MiProceso', 'MiObjeto', '', null, [{ key: 'RequestId', value: '929' }], 'current');

    // Después: con el registro sobre el que se ejecuta
    flexygo.nav.execProcess('MiProceso', 'MiObjeto', objectWhere, null, null, 'current');
    ```

- O **no le pases el objeto**, si el proceso no trabaja sobre un registro: sin objeto, el `{{Campo}}` se rellena con el valor que llega.

### 2. Se lanza sobre el registro, pero se manda otro valor del campo

El valor que mandas no se usa. **Desde la 10.1** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> el proceso no se ejecuta y un mensaje lo dice; en la 10.0 se ejecuta con el valor **actual** del registro, sin ningún aviso. Pasa, por ejemplo, con un cambio de estado: el parámetro `StatusId` está bloqueado con valor por defecto `{{StatusId}}`, y el código manda el estado nuevo.

- Si el parámetro trae un **valor nuevo**, su valor por defecto no puede ser el campo del registro. Déjalo **sin valor por defecto**, o usa un nombre que solo dé la página (`{{NewStatusId}}`) y pásalo con ese nombre en los valores por defecto.
- Si necesitas las dos cosas, el valor actual y el nuevo, usa **dos parámetros**: uno con `{{StatusId}}` y otro para el nuevo.

### 3. Se actúa en nombre de otro usuario o empleado

El usuario que mandas no se usa. **Desde la 10.1** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> el proceso no se ejecuta y un mensaje lo dice; en la 10.0 se ejecuta con el usuario **conectado**, sin ningún aviso. Pasa cuando el parámetro tiene `{{currentReference}}` como valor por defecto y el código manda otro, por ejemplo:

- un terminal de fichaje donde cada empleado teclea su código;
- un responsable que hace algo sobre la ficha de otro empleado.

Cómo adaptarlo:

- Quita `{{currentReference}}` del valor por defecto, o usa un nombre que solo dé la página (`{{EmployeeId}}`). Así se acepta el valor que llega.
- **Comprueba dentro del proceso** que el usuario conectado puede actuar sobre ese empleado, por ejemplo por su rol. Esa comprobación es del proceso.

### 4. Un valor fijo bloqueado que el llamador quiere cambiar

En un parámetro **bloqueado** con un valor fijo, por ejemplo `2`, no se usa otro valor que mandes. **Desde la 10.1** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> el proceso no se ejecuta y un mensaje lo dice; en la 10.0 se ejecuta con el valor **fijo**, sin ningún aviso.

- Si el llamador tiene que poder cambiarlo, **quita el bloqueo**. Un valor fijo en un parámetro oculto y no bloqueado acepta el que llega.
- Si tiene que verse en el formulario sin poder editarlo y aun así venir de fuera, usa un nombre que solo dé la página (`{{EstadoInicial}}`) en lugar del valor fijo.

### 5. `JSforParams` o `LoadProcessName` cambian un parámetro oculto o bloqueado

Si cambian el valor de un parámetro cuyo valor decide el servidor, el valor cambiado no se usa. **Desde la 10.1** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> el proceso no se ejecuta y un mensaje lo dice; en la 10.0 se ejecuta con el valor del **servidor**, sin ningún aviso.

- Aplica la misma regla: el parámetro que calcula el script no debe llevar de valor por defecto un campo del registro ni un dato del usuario. Déjalo sin valor por defecto o con un nombre que solo dé la página.
- O haz ese cálculo **dentro del proceso**, que es donde el valor no se puede manipular.

### 6. El campo del registro está vacío y la página manda un valor

Si el campo del registro está vacío, el valor por defecto que manda la página con el mismo nombre no se usa. **Desde la 10.1** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> el proceso no se ejecuta y un mensaje lo dice; en la 10.0 se ejecuta con el parámetro **vacío**, sin ningún aviso.

- Usa para el valor de la página un nombre que no sea campo del registro (`{{RequestIdFromPage}}`), o calcula el valor dentro del proceso.

### 7. Procesos encadenados

El segundo proceso de una cadena (`AfterExec`) se ejecuta sobre el mismo registro. Sus parámetros ocultos con `{{Campo}}` toman el valor del registro, no lo que haya calculado el primer proceso.

- Si el segundo necesita un valor calculado, que no lleve como valor por defecto el campo del registro (casos 2 y 5).

## Si un parámetro tiene que ir forzado para unos usuarios y libre para otros

La configuración del parámetro no puede expresar «forzado salvo para tal rol». Hay dos formas de resolverlo:

- **Dentro del proceso**: recibe el valor y comprueba quién lo manda.
- **Con dos procesos**: uno con el valor forzado y otro sin él, cada uno con su seguridad.

!!! note
    Quitar el `{{Campo}}` del valor por defecto hace que se acepte el valor que llega, pero entonces el formulario del proceso deja de rellenarlo desde el registro. Si el formulario lo necesita, usa un nombre que solo dé la página o un segundo parámetro.

!!! warning
    Quitar el valor por defecto no protege lo que el usuario elige: el proceso acepta el valor que le llegue. Eso se comprueba en el procedimiento, o con un proceso por botón que lleve el valor bloqueado y fijo y su propio permiso.
