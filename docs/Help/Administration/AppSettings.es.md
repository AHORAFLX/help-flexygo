# Configuración de la aplicación <span class="fh-version-tag" title="Disponible desde la versión 10">10.0+</span>

Desde **Configuración de la aplicación**, los administradores pueden consultar y cambiar los ajustes de red, correo, registro y tareas del Backend y del Frontend.

**Conexiones de base de datos** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

La pantalla solo ofrece los ajustes admitidos. Desde la 10.1 <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>, ni esta pantalla ni su servicio muestran o aceptan conexiones de base de datos. Para comprobar si una base responde, abre [Salud y recursos](HealthPanel.md). Las contraseñas de correo se muestran únicamente como configuradas o sin configurar.

<figure markdown="span">
  ![Pestaña Backend con Red, Trazas, Correo y Tareas programadas](../../docs_assets/images/AppSettings/backend-es.png)
  <figcaption>Pestaña Backend con Red, Trazas, Correo y Tareas programadas</figcaption>
</figure>

---

## 1. Dónde está y quién la ve

- En el **panel de control**, área **Entorno** → **Configuración de la aplicación**. En la skin flexy2022: *Admin Work Area > Environment > Application configuration*.
- Desde la versión 10.1 <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>, también en el [panel de la aplicación](HealthPanel.md) (**Salud y recursos**), pestaña **Configuración**. Es la misma pantalla.

<figure markdown="span">
  ![El área Entorno del panel de control, con la herramienta Configuración de la aplicación](../../docs_assets/images/AppSettings/environment-es.png)
  <figcaption>El área Entorno del panel de control</figcaption>
</figure>

Es una pantalla de **administradores**. El Backend y el Frontend solo responden a un usuario con rol de administrador; a cualquier otro le rechazan la petición, tanto para leer como para guardar.

---

## 2. Qué enseña

Tiene dos pestañas, **Backend** y **Frontend**, una por proceso. Cada una enseña su propio `appsettings.json` agrupado en tarjetas. Lo que tienen los dos procesos (la red y las trazas) sale primero y en el mismo sitio; después, lo propio de cada uno.

**Backend**

| Tarjeta | Campos | Clave del `appsettings.json` |
|---|---|---|
| **Red** | Dirección del frontend, Hosts permitidos, Orígenes de la API, Depurar el actualizador | `FrontendEndpoint`, `AllowedHosts`, `WebApiOrigins`, `DebugUpdater` |
| **Trazas** | Nivel por defecto, Nivel de ASP.NET Core, y los mismos dos para el Visor de eventos | `Logging:LogLevel:Default`, `Logging:LogLevel:Microsoft.AspNetCore`, `Logging:EventLog:LogLevel:…` |
| **Correo** | El correo del sistema. Elige [OAuth con Microsoft](../../1Deployment/2ConfigWizard/Microsoft365Mail.md), con buzón y aplicación de Entra, o configura remitente, servidor SMTP, puerto, SSL, usuario y contraseña | `MailSettings:AuthMode` y los campos del método elegido |
| **Tareas programadas** | Tareas cron, Trabajos de script | `DisableCronJobs`, `DisableScriptJobs` |

Para enviar el correo del sistema con OAuth, sigue la guía [OAuth con Microsoft para el correo del sistema](../../1Deployment/2ConfigWizard/Microsoft365Mail.md#settings-oauth). En la tarjeta **Correo**, la opción se llama **Microsoft 365 (OAuth2)**.

**Frontend**

| Tarjeta | Campos | Clave del `appsettings.json` |
|---|---|---|
| **Red** | Dirección del backend, Hosts permitidos, Orígenes de la API, Depurar el actualizador | `BackendEndpoint`, `AllowedHosts`, `WebApiOrigins`, `DebugUpdater` |
| **Trazas** | Los mismos cuatro niveles que en el Backend | `Logging:…` |
| **Acceso** | Autenticación de Windows | `EnableWindowsAuth` |

<figure markdown="span">
  ![La pestaña Frontend de la configuración de la aplicación](../../docs_assets/images/AppSettings/frontend.png)
  <figcaption>La pestaña Frontend: red, trazas y acceso</figcaption>
</figure>

Algunos detalles de cómo se leen los valores:

- **Las contraseñas** no se enseñan nunca: solo si están **Configurada** o **Sin configurar**. El valor no llega al navegador ni siquiera al editar.
- **Tareas cron** y **Trabajos de script** se enseñan al derecho: el fichero guarda `DisableCronJobs` y `DisableScriptJobs`, y la pantalla dice si las tareas **se ejecutan**. El interruptor encendido significa que las tareas están en marcha.
- Un `*` en **Hosts permitidos** u **Orígenes de la API** lleva la marca **todos**: se acepta cualquiera.
- El valor enseñado es **el que usa el proceso**, no solo el del fichero. Si una variable de entorno lo sustituye (lo normal en Docker), la pantalla enseña ese valor con la marca **entorno**.

### Las marcas de cada fila

| Marca | Qué quiere decir |
|---|---|
| **reinicio** | Cambiarla exige reiniciar el proceso para que tenga efecto (`DisableCronJobs`, `EnableWindowsAuth`) |
| **pendiente de reinicio** | Se ha guardado un valor nuevo, pero el proceso sigue con el que tenía al arrancar (sección 5) |
| **próximo arranque** | Solo decide qué hace el proceso la próxima vez que arranque (`DisableScriptJobs`): nunca queda pendiente |
| **entorno** | El valor viene de una variable de entorno, que manda sobre el fichero. No se puede cambiar desde aquí |
| **falla** | Se ha comprobado y no funciona. Al pasar el ratón por encima se ve el motivo y la hora de la comprobación |

---

## 3. Las comprobaciones

Al abrir la pestaña **Backend**, la aplicación prueba los valores que pueden estar mal sin que el proceso lo note:

- **la dirección del frontend**, con la misma llamada que hace el actualizador;
- **la cuenta de correo**, si está configurada, iniciando sesión en el servidor SMTP **sin enviar nada**.

Cada prueba espera como mucho 3 segundos (10 la del correo, porque Office 365 responde despacio a propósito cuando la contraseña es incorrecta). Arriba sale **Comprobado a las hh:mm** y, si algo falla, **X de N comprobaciones fallan**; cada fila que falla lleva la marca **falla** con el motivo. **Comprobar ahora** repite todas las pruebas en ese momento.

La aplicación recuerda cada resultado junto con el valor que probó: un valor que no ha cambiado no se vuelve a probar, y uno que ha cambiado (desde esta pantalla, a mano en el fichero o con una variable de entorno) se prueba de nuevo él solo. La pestaña **Frontend** no tiene comprobaciones.

---

## 4. Cambiar un valor

1. Pulsa **Editar** en la tarjeta. Se edita una tarjeta cada vez.
2. Cambia los campos. Cada uno usa el control que le corresponde:
    - un interruptor para los sí/no;
    - una lista para los niveles de traza (`Trace`, `Debug`, `Information`, `Warning`, `Error`, `Critical`, `None`), para que una errata no impida arrancar el proceso;
    - un campo de contraseña que aparece relleno con puntos si ya hay una. Si no lo tocas, se mantiene la actual; si escribes otra, se sustituye.
3. Pulsa **Comprobar** o **Guardar**:
    - Al cambiar el correo o la dirección del frontend o del backend, pulsa **Comprobar**. Si la prueba es correcta, pulsa **Guardar**.
    - En cualquier otro caso el botón es directamente **Guardar**, que comprueba lo mismo antes de escribir.

Si un valor no sirve, el motivo sale debajo del campo y no se guarda nada. La pantalla avisa cuando:

- falta un valor obligatorio, como el servidor SMTP al utilizar ese método de envío,
- una dirección no empieza por `http://` o `https://`;
- el puerto no está entre 1 y 65535, o el remitente no es una dirección de correo válida;
- el servidor de correo rechaza la cuenta o la dirección indicada no responde. Revisa el motivo que aparece en la tarjeta.

### Qué hace al guardar

- **El servidor vuelve a comprobarlo todo** antes de escribir; no se fía de lo que haya comprobado la pantalla.
- **Solo escribe si todos los valores nuevos funcionan.** Antes deja una copia del fichero al lado, con la extensión `.bak`.
- Escribe en `conf/appsettings.<Entorno>.json` del proceso si existe (por ejemplo, `appsettings.Production.json`) y, si no, en `conf/appsettings.json`.
- Si el fichero tiene los secretos cifrados, las contraseñas nuevas se guardan cifradas. Ver [Cifrado de los appsettings](../../1Deployment/2ConfigWizard/EncryptedSettings.md).
- Al guardar el correo se marca como configurado (`MailSettings:Configured`), igual que en el asistente de configuración.
- La dirección del backend se acepta con o sin la `/` final y con o sin `api/backend/`, como en el asistente.
- El registro del proceso apunta **quién cambió qué claves**, nunca sus valores.

---

## 5. Cuándo se aplica un cambio

El correo, los orígenes de la API, las direcciones del frontend y del backend y los niveles de traza se aplican **al momento**, sin reiniciar.

Solo dos claves necesitan reiniciar el proceso, porque se leen al arrancar: **Tareas cron** (`DisableCronJobs`, en el Backend) y **Autenticación de Windows** (`EnableWindowsAuth`, en el Frontend). Llevan la marca **reinicio**. Cuando se guarda un valor nuevo de alguna de ellas, la fila pasa a **pendiente de reinicio** y arriba aparece el aviso **Hay cambios guardados que se aplican al reiniciar este proceso**.

<figure markdown="span">
  ![El aviso de cambios pendientes de reinicio con el botón Reiniciar ahora](../../docs_assets/images/AppSettings/pendiente.png)
  <figcaption>Un cambio guardado que espera a que se reinicie el Backend</figcaption>
</figure>

<figure markdown="span">
  ![La tarjeta Tareas programadas con las marcas pendiente de reinicio y próximo arranque](../../docs_assets/images/AppSettings/tareas.png)
  <figcaption>Tareas cron apagada, pendiente de reinicio. Trabajos de script solo afecta al próximo arranque</figcaption>
</figure>

- Si la aplicación está alojada en **IIS**, el aviso trae el botón **Reiniciar ahora**. Tras confirmarlo, el proceso se reinicia, la pantalla indica que se está reiniciando y se recarga sola cuando el proceso vuelve a responder. Quien esté usando la aplicación esperará unos segundos.
- En **Docker**, como servicio o con Kestrel, el aviso dice que hay que reiniciarlo desde allí.

El aviso no se pierde al recargar la página: el proceso compara esas claves con las que tenía al arrancar.

**Trabajos de script** (`DisableScriptJobs`) es distinto: solo decide si los [trabajos de script de base de datos](../Programming/DatabaseScriptJobs.md) se ejecutan en el próximo arranque, así que lleva la marca **próximo arranque** y nunca queda pendiente.

---

## 6. Lo que no se cambia desde aquí

- **El tiempo máximo de las llamadas al Backend.** No es una clave del `appsettings`, sino el ajuste **BackendCallTimeoutSeconds** de la aplicación; ver [Una operación larga se corta a los 10 minutos](../../4Troubleshooting/1Deployment.md).
- **Las conexiones de configuración y de datos**. Para configurar una base durante la instalación, sigue los [pasos del asistente](../../1Deployment/2ConfigWizard/Configuration.md).
- **Lo que viene de una variable de entorno.** El fichero no tendría efecto, porque la variable manda. Hay que cambiar la variable (por ejemplo, en el `docker-compose` o en la configuración del contenedor).
- **Las claves que no están en la lista**, que ni se enseñan ni se pueden escribir: `Kestrel`, `ProjectName` (con la base de datos en marcha manda la tabla de ajustes), `DatabaseNuget`, `JwtSettings`, `DataProtection` y las opcionales `ForwardedHeaders` y `HttpsRedirection`. Se editan en el fichero; ver [Referencia: appsettings.json](../../1Deployment/2ConfigWizard/AppSettingsReference.md).
