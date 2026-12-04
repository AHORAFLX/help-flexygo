# Un parámetro de proceso no toma el valor que le paso

Si al lanzar un proceso aparece este error:

```
Parameter RequestId takes its value from the record ({{RequestId}}) and the process was run without a record
```

o el proceso se ejecuta con un valor distinto del que le has pasado, el parámetro cumple estas dos condiciones:

- está marcado como **oculto** o **bloqueado**;
- su valor por defecto sale del registro, por ejemplo `{{RequestId}}`.

Por seguridad, Flexygo da a esos parámetros el valor del registro sobre el que se lanza el proceso e **ignora el que llega desde el navegador**, ya sea desde el formulario o desde código como `flexygo.nav.execProcess`. El usuario no puede cambiar ese valor en el formulario, así que tampoco se acepta por otra vía.

Si el proceso se lanza **sin registro**, no hay de dónde sacar el valor, y Flexygo lo dice con el error de arriba en vez de mandar el parámetro vacío.

## Solución

Elige la que encaje con el uso del proceso:

1. **Lanzarlo sobre el registro.** Pasa el `objectWhere` del registro en vez de una cadena vacía. El parámetro toma el valor del registro y no hace falta mandarlo:

    ```javascript
    // Antes: sin registro, el valor que se manda se ignora
    flexygo.nav.execProcess('MiProceso', 'MiObjeto', '', null, [{ key: 'RequestId', value: '929' }], 'current');

    // Después: con el registro sobre el que se ejecuta
    flexygo.nav.execProcess('MiProceso', 'MiObjeto', objectWhere, null, null, 'current');
    ```

    `objectWhere` es el del registro, el mismo que usa la pantalla que lo muestra.

2. **Dejar el parámetro visible y sin bloquear**, si de verdad tiene que poder recibir un valor desde fuera. Entonces se usa el que llega.

3. **Separar los dos usos en dos procesos**: uno ligado al registro, con el valor por defecto `{{Campo}}`, y otro para lanzarlo directamente, sin ese valor por defecto.

!!! note
    Quitar el `{{Campo}}` del valor por defecto también hace que se acepte el valor que llega, pero entonces el formulario del proceso deja de rellenarlo desde el registro.
