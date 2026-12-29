# OAuth con Microsoft para el correo del sistema <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

!!! info "Novedad en la versión 10.1"

    Puedes limitar el envío a un único buzón. Además, los administradores reciben avisos si el secreto de la aplicación está a punto de caducar o si Microsoft lo rechaza.

    ![Novedad en la versión 10.1](../../docs_assets/images/Microsoft365Mail/microsoft365-mail.png)

El **correo del sistema** es el que envía la propia aplicación: recuperar la contraseña, los avisos a los administradores, la cola de correo y las plantillas que no usan la cuenta de un usuario. Se configura una sola vez, en la sección `MailSettings` del `appsettings` del Backend.

Hasta la 10.0 solo admitía un servidor SMTP con usuario y contraseña. Desde la 10.1 admite también **OAuth**, de momento **solo con Microsoft**: registras una aplicación en Microsoft Entra y Flexygo envía desde un único buzón de Microsoft 365 a través de **Microsoft Graph**. Si no lo activas, el correo sigue saliendo por SMTP como antes.

!!! info "No son las cuentas de correo de los usuarios"
    Las cuentas propias de un usuario o de un perfil se configuran aparte: ver [Ajustes de cuenta de email](../../Help/Information/MailAccountsSettings.md) y, para las del correo web, [Cuentas de correo con OAuth](../../MoreInformation/3DidYouKnow/OAuthMailAccounts.md).

En las pantallas de Flexygo, esta opción se llama **Microsoft 365 (OAuth2)**. Se elige en el [asistente de configuración](#wizard-oauth) al instalar o, si la aplicación ya está instalada, en [Entorno > Configuración de la aplicación](#settings-oauth).

Esta página va de principio a fin. La puede seguir alguien que nunca ha entrado en el portal de Microsoft: cada paso dice dónde pulsar y qué copiar, y cada decisión enlaza la página oficial de Microsoft que la respalda.

!!! note "Nombres de los menús"
    Los menús de Microsoft se dan en inglés, tal como salen en la documentación oficial, que se consultó el **16-dic-2026** (las fuentes y sus fechas están al final). Si tu portal está en español, verás la traducción de esos nombres.

---

## 1. Elige cómo dar el permiso de envío

Hay dos maneras de dar permiso a la aplicación para enviar. Todo lo demás es igual en las dos.

!!! danger "Antes de elegir: la opción 1 da acceso a todos los buzones de la organización"
    Con la opción 1, quien tenga el identificador de la aplicación y el secreto puede **enviar en nombre de cualquier persona de la empresa**. Si además das el permiso para adjuntos grandes, también puede **leer, cambiar y borrar el correo de todos**. La opción 2 lo limita a **un solo buzón**, a cambio de unas órdenes de PowerShell que se ejecutan una vez.

| | [**Opción 1: todo con pantallas**](#option-1) | [**Opción 2: un solo buzón**](#option-2) |
|---|---|---|
| Dónde se da el permiso | En Entra: permisos de Microsoft Graph (sección 6) | En Exchange Online: RBAC for Applications (sección 7) |
| Qué buzones puede usar la aplicación | **Todos los de la organización** | **Solo el buzón de Flexygo** |
| Quién lo hace y cómo | Un **Privileged Role Administrator**, con pantallas | Un **administrador de Exchange**, con PowerShell, una vez |
| Probada con Flexygo | Sí | Sí |

**La pega de la opción 1.** Los permisos de Microsoft Graph que se dan en Entra valen para toda la organización:

- **`Mail.Send`** deja a la aplicación **enviar como cualquier buzón de la organización**, no solo como el de Flexygo. Flexygo solo usa el buzón que pongas, pero quien tenga el identificador de la aplicación y el secreto puede enviar en nombre de cualquiera, también fuera de Flexygo. Microsoft lo describe así: *Allows the app to send mail as any user without a signed-in user* ([Mail.Send](https://learn.microsoft.com/en-us/graph/permissions-reference#mailsend)).
- **`Mail.ReadWrite`**, que solo hace falta para los adjuntos grandes, deja además **leer, cambiar y borrar el correo de todos los buzones**: *Allows the app to create, read, update, and delete mail in all mailboxes without a signed-in user* ([Mail.ReadWrite](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite)).

**La pega de la opción 2.** Hace falta un administrador de Exchange y ejecutar unas órdenes de PowerShell una vez. Microsoft no tiene pantallas para esto. A cambio, Microsoft dice que con RBAC for Applications el permiso se limita a los buzones que elijas, y que sustituye a las antiguas Application Access Policies ([RBAC for Applications in Exchange Online](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#overview)).

!!! warning "No mezcles las dos"
    Los permisos de Entra y los de Exchange **se suman**. Si das `Mail.Send` en Entra y además lo limitas en Exchange, la aplicación sigue pudiendo usar todos los buzones: el límite no sirve de nada. Microsoft lo explica en su [pregunta frecuente](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#why-does-my-application-still-have-access-to-mailboxes-that-arent-granted-by-the-scope-i-used-in-exchange-online-application-rbac): *the assigned permissions are a union operation on the permissions from Microsoft Entra ID and the permissions assigned in Exchange Online RBAC*.

Los pasos de las secciones 2 a 5 son los mismos en las dos opciones. Después haz **solo** la sección 6 o **solo** la 7.

---

## 2. Qué se necesita y quién lo hace

| Qué | Quién lo hace (rol mínimo que pide Microsoft) | Dónde |
|---|---|---|
| Un **buzón de Exchange Online** que será el remitente, y su nombre de inicio de sesión (UPN) | Administrador de Microsoft 365 | **Entra ID** > **Users** |
| Registrar la aplicación y crear el secreto (secciones 3 y 4) | **Application Developer** ([Register an app](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app)) | [Microsoft Entra admin center](https://entra.microsoft.com) |
| Opción 1: conceder los permisos de Microsoft Graph (sección 6) | **Privileged Role Administrator**. *Cloud Application Administrator* y *Application Administrator* **no pueden** con los permisos de aplicación de Microsoft Graph ([Grant tenant-wide admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent#prerequisites)) | Microsoft Entra admin center |
| Opción 2: limitar la aplicación a un buzón (sección 7) | Miembro del grupo de roles **Organization Management** de Exchange, o **Exchange Administrator** en Entra ([Requirements](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#requirements)) | Exchange Online PowerShell |
| Subir el tamaño máximo del buzón, si hay adjuntos grandes (sección 8) | Un administrador de Exchange | Exchange admin center o PowerShell |
| Poner los datos en Flexygo y probar (sección 5) | Un administrador de Flexygo | **Configuración de la aplicación** o el asistente de configuración |

Además:

- El **Backend** de Flexygo necesita salida HTTPS a `login.microsoftonline.com` y `graph.microsoft.com`. Para los adjuntos grandes, también a `outlook.office.com`, que es donde Microsoft sube los ficheros por partes ([Attach large files](https://learn.microsoft.com/en-us/graph/outlook-large-attachments#step-1-create-an-upload-session)).
- Los permisos que usa Flexygo, los dos **de aplicación** (sin un usuario conectado):

| Permiso | ¿Hace falta? | Para qué |
|---|---|---|
| `Mail.Send` | **Siempre** | Enviar cualquier correo |
| `Mail.ReadWrite` | **Solo para adjuntos grandes** (más de unos 2,2 MB en total; ver sección 8) | Crear un borrador en el buzón, subirle los adjuntos por partes y enviarlo. Microsoft pide este permiso para subir adjuntos por partes ([Attach large files · Permissions](https://learn.microsoft.com/en-us/graph/outlook-large-attachments#permissions)) |
| `Application.Read.All` | No. Opcional, en las dos opciones | Que Flexygo lea solo la fecha de caducidad del secreto (sección 4). Permite leer **todas** las aplicaciones registradas en la organización. Se concede en Entra y lo concede un **Privileged Role Administrator** |

**Sin `Mail.ReadWrite`** los correos normales salen igual. Un correo con adjuntos grandes falla al primer paso, sin crear nada en el buzón, y Flexygo pide ese permiso en el mensaje de error. Salud no lo trata como una cuenta averiada.

Apunta aquí los datos a medida que los consigas. Los necesitarás en la sección 5:

| Dato | Lo sacas en | Casilla de Flexygo |
|---|---|---|
| Tenant ID | Paso 3.9 | **Id. de inquilino** |
| Application (client) ID | Paso 3.8 | **Id. de aplicación** |
| Valor del secreto | Paso 4.6 | **Secreto de cliente** |
| Fecha de caducidad del secreto | Paso 4.7 | **Caducidad del secreto (opcional)** |
| UPN del buzón | Paso 3.10 | **Buzón (UPN)** |

---

## 3. Registrar la aplicación en Microsoft Entra

1. Abre el [Microsoft Entra admin center](https://entra.microsoft.com) e inicia sesión como **Application Developer** o superior.
2. Si tienes acceso a más de un inquilino (*tenant*: una organización de Microsoft 365), pulsa el icono **Settings** del menú de arriba y cambia al inquilino donde está el buzón.
3. Ve a **Entra ID** > **App registrations** y pulsa **New registration**.
4. En **Name** escribe un nombre que se entienda, por ejemplo `Flexygo Mail - <nombre de la instalación>`. Se puede cambiar después.
5. En **Supported account types** elige **Single tenant only - <tu inquilino>**.
6. Si aparece **Redirect URI (optional)**, déjalo vacío: Flexygo no lo usa.
7. Pulsa **Register**.

8. Se abre la página **Overview** de la aplicación. Copia **Application (client) ID**: es el **Id. de aplicación**.

9. Ve a **Entra ID** > **Overview** > **Properties**. Baja hasta **Tenant ID** y cópialo: es el **Id. de inquilino** ([How to find your tenant ID](https://learn.microsoft.com/en-us/entra/fundamentals/how-to-find-tenant)). Flexygo admite también un dominio verificado del inquilino (por ejemplo `empresa.com`) en lugar del identificador.
10. Busca el buzón que va a enviar: **Entra ID** > **Users**, y entra en ese usuario. Copia su **User principal name** (UPN): es el **Buzón (UPN)**. Usa el UPN y no un alias, porque Microsoft Graph localiza el buzón por su identificador o por su UPN ([user: sendMail](https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0)).

---

## 4. El secreto y su caducidad

1. En **Entra ID** > **App registrations**, abre tu aplicación.
2. Pulsa **Certificates & secrets** > **Client secrets** > **New client secret**.
3. En la descripción, pon para qué es, por ejemplo `Flexygo <instalación> 2026-12`.
4. Elige la caducidad. Como máximo son **24 meses** y Microsoft recomienda **menos de 12** ([Add and manage app credentials](https://learn.microsoft.com/en-us/entra/identity-platform/how-to-add-credentials)).
5. Pulsa **Add**.
6. Copia enseguida la columna **Value**: es el **Secreto de cliente**. **No se vuelve a enseñar** al salir de la página. No copies **Secret ID**, que no sirve para entrar.
7. Apunta la fecha de la columna **Expires**: es la **Caducidad del secreto**.

!!! note "Secreto o certificado"
    Microsoft recomienda un certificado en lugar de un secreto para producción. Flexygo 10.1 solo admite el secreto de cliente.

**Cómo avisa Flexygo de la caducidad.** **Salud** avisa a los administradores, en la campana y por correo, cuando faltan **30, 7 y 1 días**. La fecha sale de uno de estos sitios:

1. Si la aplicación tiene **Application.Read.All** (sección 6, paso 7, en las dos opciones), Flexygo la lee de Microsoft una vez al día. Esta fecha manda.
2. Si no, la fecha que pongas en **Caducidad del secreto (opcional)**.
3. Si no hay ninguna de las dos, solo avisa cuando Microsoft rechaza el secreto o el permiso. Entonces el correo ya no sale, y el aviso solo llega por la campana.

**Cómo renovarlo sin cortar el correo:**

1. Crea un secreto nuevo antes de que caduque el actual (pasos 1 a 7).
2. En Flexygo, cambia **Secreto de cliente** y **Caducidad del secreto** (sección 5, vía B) y pulsa **Comprobar** y **Guardar**.
3. Haz una prueba de envío.
4. Cuando todo funcione con el nuevo, borra el secreto antiguo en **Certificates & secrets**.

**Dónde se guarda.** En la clave `MailSettings:ClientSecret` del `appsettings` del Backend. En IIS y en un contenedor de producción se guarda cifrada, igual que `MailSettings:Password` (ver [Cifrado de los appsettings](EncryptedSettings.md)). La pantalla de Flexygo no la enseña nunca: solo dice si está **Configurada**.

---

## 5. Qué va en cada casilla de Flexygo y cómo probar

Puedes rellenar las casillas y pulsar **Comprobar** ya: comprueba el inquilino, la aplicación y el secreto. **Enviar prueba** solo funciona después de dar el permiso con la opción que hayas elegido (sección 6 o 7).

| Casilla | Qué poner | Clave del `appsettings` del Backend |
|---|---|---|
| **Autenticación** | **Microsoft 365 (OAuth2)** | `MailSettings:AuthMode` = `Microsoft365` |
| **Id. de inquilino** | Tenant ID (paso 3.9) o un dominio verificado | `MailSettings:TenantId` |
| **Id. de aplicación** | Application (client) ID (paso 3.8) | `MailSettings:ClientId` |
| **Secreto de cliente** | El **Value** del secreto (paso 4.6) | `MailSettings:ClientSecret` |
| **Caducidad del secreto (opcional)** | La fecha **Expires** (paso 4.7) | `MailSettings:ClientSecretExpiry` |
| **Buzón (UPN)** | El UPN del buzón (paso 3.10) | `MailSettings:UserName` |

En este modo no se usan **Remitente**, **Servidor**, **Puerto**, **SSL** ni **Contraseña**, y la pantalla los oculta. Todo sale desde el buzón: aunque una plantilla indique otro remitente, se mantiene el nombre visible, pero la dirección es la del buzón. Exchange guarda una copia en la carpeta **Enviados** del buzón.

### Vía A: al instalar, en el asistente de configuración { #wizard-oauth }

1. En el paso **Correo saliente**, elige la pestaña **Microsoft 365 (OAuth2)**.
2. Rellena **Id. de inquilino**, **Id. de aplicación**, **Secreto de cliente**, **Caducidad del secreto (opcional)** y **Buzón (UPN)**. El buzón también se asigna como correo de los usuarios admin y guest.
3. En **Destinatario de prueba** pon tu dirección y pulsa **Enviar prueba**. Se prueban los datos escritos, antes de guardarlos.
4. Si la prueba va bien, pulsa **Guardar y terminar**.

    ![El paso Correo saliente del asistente, con la pestaña Microsoft 365 (OAuth2)](../../docs_assets/images/Microsoft365Mail/wizard-oauth-es.png)

### Vía B: en una aplicación ya instalada { #settings-oauth }

1. Entra en Flexygo como administrador y abre **Configuración de la aplicación**: en el **panel de control**, área **Entorno**. En la skin flexy2022: *Admin Work Area > Environment > Application configuration*. También está en **Salud y recursos**, pestaña **Configuración**. Más detalles en [Configuración de la aplicación](../../Help/Administration/AppSettings.md).

    ![Panel de control, área Entorno, con Configuración de la aplicación señalada](../../docs_assets/images/AppSettings/environment-es.png)

2. En la pestaña **Backend**, busca la tarjeta **Correo** y pulsa **Editar**.
3. En **Autenticación**, elige **Microsoft 365 (OAuth2)**. Aparecen las casillas de Microsoft 365 y la ayuda plegable **Configuración de Microsoft 365 y avisos de caducidad**.

    ![Configuración de la aplicación, pestaña Backend: la tarjeta Correo en edición, con Microsoft 365 (OAuth2) elegido y sus casillas](../../docs_assets/images/Microsoft365Mail/settings-card-es.png)

4. Rellena las casillas de la tabla de arriba.
5. Pulsa **Comprobar**. Flexygo pide un token a Entra **sin enviar nada**. Comprueba el inquilino, la aplicación y el secreto, pero **no** el permiso de envío ni el buzón. Si todo está bien, sale **Los valores funcionan. Ya puedes guardarlos.** y el botón cambia a **Guardar**.
6. Pulsa **Guardar**. El correo queda marcado como configurado.
7. Con la tarjeta ya guardada, en **Destinatario de prueba** sale tu correo. Cámbialo si quieres y pulsa **Enviar prueba**. Esta prueba usa los datos guardados y envía de verdad por Microsoft Graph, así que comprueba el permiso y el buzón.

### Qué tiene que pasar

- Debajo del botón aparece: **El servidor ha aceptado el correo de prueba. La entrega está pendiente.** Detrás va una de estas dos frases:
    - **La cuenta también puede enviar adjuntos grandes (Mail.ReadWrite).**
    - **Los correos de hasta 4 MB salen con Mail.Send. Para adjuntos más grandes, concede también el permiso de aplicación Mail.ReadWrite de Microsoft Graph.**
- En tu bandeja llega **Prueba de correo de Flexygo**, con el texto *Este mensaje comprueba el correo saliente de Flexygo.*
- En **Enviados** del buzón de Flexygo queda la copia.

«Aceptado» quiere decir que Microsoft ha recogido el mensaje. Después, Exchange lo procesa y lo entrega, y todavía puede devolver un informe de no entrega al buzón.

Con la opción 2, la segunda frase puede decir que falta `Mail.ReadWrite` aunque lo hayas dado en Exchange. Ese texto solo mira los permisos concedidos en Entra y es informativo: el envío de adjuntos grandes funciona igual.

### Por fichero (Docker o sin pantalla)

Las mismas claves, en el `appsettings` del **Backend**:

```json
"MailSettings": {
  "Configured": true,
  "AuthMode": "Microsoft365",
  "TenantId": "<Tenant ID>",
  "ClientId": "<Application (client) ID>",
  "ClientSecret": "<Value del secreto>",
  "ClientSecretExpiry": "2027-06-30",
  "UserName": "<UPN del buzón>"
}
```

En un contenedor, el secreto puede ir en la variable de entorno `MailSettings__ClientSecret`. Sin `AuthMode`, o con `Basic`, Flexygo sigue usando SMTP con usuario y contraseña, como antes.

---

## 6. Opción 1: permisos de Microsoft Graph en Entra { #option-1 }

Todo se hace en pantallas del Microsoft Entra admin center ([Configure app access to web APIs](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-configure-app-access-web-apis)). El paso 6 lo tiene que hacer un **Privileged Role Administrator**.

1. En el Microsoft Entra admin center, ve a **Entra ID** > **App registrations** y abre tu aplicación.
2. Pulsa **API permissions** > **Add a permission** > **Microsoft Graph** > **Application permissions**. Elige **Application permissions**, no *Delegated permissions*.
3. En **Select permissions**, despliega **Mail** y marca **Mail.Send**.

    !!! danger "Mail.Send vale para todos los buzones"
        Con este permiso, la aplicación puede **enviar como cualquier buzón de la organización**, no solo como el de Flexygo. Quien tenga el Id. de aplicación y el secreto puede enviar correo en nombre de cualquier persona de la empresa. Microsoft: *Send mail as any user* ([Mail.Send](https://learn.microsoft.com/en-us/graph/permissions-reference#mailsend)). Si no quieres esto, usa la opción 2.

4. Solo si vas a enviar adjuntos grandes (sección 8), marca también **Mail.ReadWrite** en la misma lista.

    !!! danger "Mail.ReadWrite deja leer, cambiar y borrar el correo de todos los buzones"
        Con este permiso, la aplicación puede **leer, cambiar y borrar el correo de todos los buzones de la organización**. Flexygo solo lo usa para subir adjuntos grandes al buzón de Flexygo, pero el permiso vale para todos. Microsoft: *Read and write mail in all mailboxes* ([Mail.ReadWrite](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite)). Si no envías adjuntos de más de unos 2 MB, no lo marques.

5. Pulsa **Add permissions**.
6. De vuelta en **API permissions**, pulsa **Grant admin consent for <tu inquilino>** y confirma con **Yes**. Hace falta el rol **Privileged Role Administrator** ([Grant tenant-wide admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent#prerequisites)). Si el botón sale desactivado, tu cuenta no tiene ese rol o no hay permisos configurados.
7. Opcional, en las dos opciones, para que Flexygo lea solo la caducidad del secreto: pulsa otra vez **Add a permission** > **Microsoft Graph** > **Application permissions**, busca **Application.Read.All**, márcalo, pulsa **Add permissions** y vuelve a pulsar **Grant admin consent**. Con la opción 2, de esta sección haz solo el paso 1 y este.
8. Pulsa **Refresh**. En la columna **Status**, cada permiso debe decir **Granted for <tu inquilino>**.

`User.Read` (delegado) aparece solo al registrar la aplicación. Flexygo no lo usa. Puedes dejarlo.

Si cambias los permisos más adelante, hay que volver a pulsar **Grant admin consent**: sin ese paso, el cambio no vale.

Ahora haz la prueba de envío de la sección 5.

---

## 7. Opción 2: un solo buzón con Exchange Online { #option-2 }

!!! success "Probada con Flexygo"
    Probada con envíos reales: con el buzón autorizado el correo sale, también con adjuntos; con otro buzón de la organización Microsoft responde **403** y no se envía nada.

Con esta opción, en Entra **no se concede** ni `Mail.Send` ni `Mail.ReadWrite`. El permiso se da en Exchange Online, limitado al buzón de Flexygo ([RBAC for Applications in Exchange Online](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac)).

`User.Read` (delegado), que Entra añade al registrar la aplicación, puede quedarse: Flexygo no lo usa.

### Cómo queda enlazado el buzón

Son tres piezas, y cada una es una orden de PowerShell:

1. **La aplicación se da de alta en Exchange.** Exchange no ve por sí solo las aplicaciones de Entra. La orden `New-ServicePrincipal` crea en Exchange una referencia a tu aplicación de Entra; no crea otra aplicación ([Service Principals](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#service-principals)).
2. **Se crea un ámbito que contiene solo ese buzón.** Un ámbito es un filtro sobre los buzones. Aquí el filtro es «el buzón cuyo nombre de inicio de sesión es este», así que solo entra uno ([Management Scopes](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#management-scopes)).
3. **Se da el permiso a la aplicación dentro de ese ámbito.** Es el rol `Application Mail.Send` y, si hay adjuntos grandes, también `Application Mail.ReadWrite` ([Role Assignments](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#role-assignments)). Fuera del ámbito, la aplicación no puede nada.

Con `Application Mail.ReadWrite`, la aplicación puede leer, cambiar y borrar el correo **de ese buzón**, no de los demás. Así que no uses como buzón de Flexygo el de una persona: usa uno dedicado al envío.

### Quién y desde dónde

- **Quién:** un miembro de **Organization Management** en Exchange, o un **Exchange Administrator** de Entra ([Requirements](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#requirements)).
- **Desde dónde:** desde cualquier PC con internet, con la cuenta de quien es administrador de Exchange. Sirve Windows PowerShell 5.1, que ya trae Windows, o PowerShell 7 en Windows, macOS o Linux ([Supported operating systems](https://learn.microsoft.com/en-us/powershell/exchange/exchange-online-powershell-v2#supported-operating-systems-for-the-exchange-online-powershell-module)).
- **No** hace falta hacerlo en el servidor de Flexygo ni en Azure: lo que se configura se queda guardado en Exchange Online, no en el equipo desde el que se lanza.

### Pasos

1. **Solo si antes diste los permisos con la opción 1:** en **Entra ID** > **App registrations** > tu aplicación > **API permissions**, pulsa los tres puntos de **Mail.Send** > **Revoke admin consent** > **Yes, remove**. Haz lo mismo con **Mail.ReadWrite** si lo diste. Sin este paso, la aplicación sigue pudiendo usar todos los buzones ([Grant tenant-wide admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent)).
2. Ve a **Entra ID** > **Enterprise apps** > **All applications**, busca tu aplicación y ábrela. Copia **Application ID** y **Object ID** de esa página. **No uses los de App registrations**: el Object ID es distinto. Microsoft lo avisa: *Don't use the IDs from the App Registrations page* ([New Service Principal](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#new-service-principal)).

3. Abre PowerShell **sin** «Ejecutar como administrador» e instala el módulo de Exchange Online solo para tu usuario. `-Scope CurrentUser` no necesita permisos de administrador en el PC ([Install and update the module](https://learn.microsoft.com/en-us/powershell/exchange/exchange-online-powershell-v2#install-and-update-the-exchange-online-powershell-module)):

    ```powershell
    Install-Module -Name ExchangeOnlineManagement -Scope CurrentUser
    ```

    Si pregunta si confías en el repositorio **PSGallery**, responde `Y`. Si ya lo tenías instalado, salta este paso.

    - Si da un error de **PowerShellGet**, actualízalo como dice Microsoft en [Installing PowerShellGet](https://learn.microsoft.com/en-us/powershell/gallery/powershellget/install-powershellget), cierra PowerShell, ábrelo y repite.
    - Si al conectar sale *running scripts is disabled on this system*, permite los scripts firmados solo para tu usuario y repite ([Set the execution policy](https://learn.microsoft.com/en-us/powershell/exchange/exchange-online-powershell-v2#set-the-powershell-execution-policy-to-remotesigned) y [Set-ExecutionPolicy · CurrentUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy#example-4-set-the-scope-for-an-execution-policy)):

        ```powershell
        Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
        ```

4. Conéctate con tu cuenta de administrador de Exchange. Se abre una ventana o el navegador para iniciar sesión ([Connect to Exchange Online PowerShell](https://learn.microsoft.com/en-us/powershell/exchange/connect-to-exchange-online-powershell)):

    ```powershell
    Import-Module ExchangeOnlineManagement
    Connect-ExchangeOnline -UserPrincipalName <tu-cuenta-de-administrador>
    ```

5. Comprueba si tu organización necesita un paso previo que Microsoft pide una sola vez en algunos inquilinos:

    ```powershell
    (Get-OrganizationConfig).IsDehydrated
    ```

    - `False`: no hagas nada y sigue.
    - `True`: ejecuta una vez `Enable-OrganizationCustomization`. Microsoft dice que puede hacer falta antes de crear una asignación de rol (la orden `New-ManagementRoleAssignment` del paso 6), que basta una vez por organización y que, si se repite, da error ([Enable-OrganizationCustomization](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/enable-organizationcustomization)). Para `New-ManagementScope`, la documentación **no** lo menciona. Si alguna orden del paso 6 te pide `Enable-OrganizationCustomization`, ejecútalo y repite esa orden.

6. Ejecuta lo siguiente, cambiando los tres valores de arriba por los tuyos:

    ```powershell
    $appId    = '<Application ID de Enterprise apps>'
    $objectId = '<Object ID de Enterprise apps>'
    $mailbox  = '<UPN del buzón de Flexygo>'

    New-ServicePrincipal -AppId $appId -ObjectId $objectId -DisplayName 'Flexygo Mail'
    New-ManagementScope -Name 'Flexygo Mailbox' -RecipientRestrictionFilter "UserPrincipalName -eq '$mailbox'"
    New-ManagementRoleAssignment -Name 'Flexygo Mail.Send' -App $objectId -Role 'Application Mail.Send' -CustomResourceScope 'Flexygo Mailbox'
    ```

    Las órdenes y el filtro por `UserPrincipalName` están en [New-ServicePrincipal](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/new-serviceprincipal), [New-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/new-managementscope), [Filterable properties](https://learn.microsoft.com/en-us/powershell/exchange/recipientfilter-properties#userprincipalname) y [New-ManagementRoleAssignment](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/new-managementroleassignment). Si en tu organización ya existe un ámbito o una asignación con ese nombre, usa otro nombre en todas las órdenes.

7. Solo si vas a enviar adjuntos grandes:

    ```powershell
    New-ManagementRoleAssignment -Name 'Flexygo Mail.ReadWrite' -App $objectId -Role 'Application Mail.ReadWrite' -CustomResourceScope 'Flexygo Mailbox'
    ```

8. Comprueba el resultado con el buzón de Flexygo y con otro cualquiera de la organización ([Test-ServicePrincipalAuthorization](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/test-serviceprincipalauthorization)):

    ```powershell
    Test-ServicePrincipalAuthorization -Identity $objectId -Resource $mailbox | Format-Table
    Test-ServicePrincipalAuthorization -Identity $objectId -Resource '<otro buzón>' | Format-Table
    ```

    La columna **InScope** debe decir `True` en cada rol con el buzón de Flexygo, y `False` con el otro.

    !!! warning "Si sale `False` también con el buzón de Flexygo"
        Lo más probable es que el filtro del ámbito haya quedado vacío: por ejemplo, si la variable `$mailbox` no tenía valor al crear el ámbito (otra ventana de PowerShell). Míralo:

        ```powershell
        Get-ManagementScope -Identity 'Flexygo Mailbox' | Format-List Name,RecipientFilter
        ```

        Si `RecipientFilter` no lleva el buzón de Flexygo, corrígelo y repite la comprobación ([Set-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-managementscope)):

        ```powershell
        Set-ManagementScope -Identity 'Flexygo Mailbox' -RecipientRestrictionFilter "UserPrincipalName -eq '<UPN del buzón de Flexygo>'"
        ```

9. Cierra la sesión:

    ```powershell
    Disconnect-ExchangeOnline
    ```

10. Si quieres que Flexygo lea solo la caducidad del secreto, haz el paso 7 de la sección 6 (solo `Application.Read.All`). Después, la prueba de envío de la sección 5.

!!! warning "Dos cosas que la prueba no dice"
    - `Test-ServicePrincipalAuthorization` **no tiene en cuenta los permisos de Entra** ([Testing Authorization](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#testing-authorization)). Revisa también en **API permissions** que `Mail.Send` y `Mail.ReadWrite` no aparezcan como concedidos.
    - Los cambios tardan en aplicarse **entre 30 minutos y 2 horas**: Exchange guarda en caché los permisos de la aplicación. La orden de prueba no usa esa caché, así que puede decir `True` antes de que Flexygo pueda enviar ([Limitations](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#limitations)).

### Si cambias de buzón

Se cambia el filtro del ámbito. El cambio vale para todas las asignaciones que usan ese ámbito ([Set-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-managementscope)):

```powershell
Set-ManagementScope -Identity 'Flexygo Mailbox' -RecipientRestrictionFilter "UserPrincipalName -eq '<UPN del buzón nuevo>'"
```

Después repite la comprobación del paso 8 con el buzón nuevo y el antiguo, espera hasta 2 horas, cambia **Buzón (UPN)** en Flexygo (sección 5) y haz una prueba de envío.

### Cómo se quita

Conectado como en los pasos 3 y 4. Cada orden `Remove-` pide confirmación: responde `Y` ([Remove-ManagementRoleAssignment](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/remove-managementroleassignment), [Remove-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/remove-managementscope), [Remove Service Principal](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#remove-service-principal)):

```powershell
Remove-ManagementRoleAssignment -Identity 'Flexygo Mail.Send'
Remove-ManagementRoleAssignment -Identity 'Flexygo Mail.ReadWrite'   # solo si la creaste
Remove-ManagementScope -Identity 'Flexygo Mailbox'
Remove-ServicePrincipal -Identity '<Object ID de Enterprise apps>'
```

Si además borras la aplicación en Entra, Exchange quita solo sus asignaciones, pero **no** el ámbito: bórralo con `Remove-ManagementScope` ([pregunta frecuente](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac#if-i-delete-a-service-principal-in-microsoft-entra-what-happens-in-exchange)).

---

## 8. Adjuntos grandes

!!! info "¿Qué tamaño puedo enviar?"
    Normalmente, hasta **35 MB** por mensaje. Es el límite habitual de los buzones de Microsoft 365 y es el mismo con las dos opciones de permiso. El administrador de Exchange de tu empresa puede cambiarlo, hasta un máximo de **150 MB**. También cuenta el límite del buzón que recibe el correo.

Hacen falta dos cosas: el permiso `Mail.ReadWrite` (sección 6, paso 4, o sección 7, paso 7) y que el buzón admita mensajes de ese tamaño. Sin `Mail.ReadWrite`, Flexygo envía unos **2,2 MB de adjuntos** en total (ver *Lo que admite el envío de Flexygo hoy*, en la sección 10).

### Ejemplo: un PDF de 100 MB

1. **Lo que pide Microsoft Graph.** Un adjunto puede tener hasta **150 MB** y, a partir de 3 MB, se sube por partes ([Attach large files](https://learn.microsoft.com/en-us/graph/outlook-large-attachments)). El PDF cabe.
2. **Lo que crece al enviarse.** El tamaño máximo cuenta el mensaje entero: cabeceras, cuerpo, adjuntos y su codificación. La codificación base64 hace el adjunto **un 33 % más grande** ([Message size limits](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online#understand-the-effective-maximum-message-size-limit)). El PDF de 100 MB ocupa unos **134 MB** en el mensaje (100 × 1,33, más el cuerpo y las cabeceras).
3. **Qué tamaño poner en el buzón de Flexygo.** El tamaño máximo de envío (*MaxSendSize*) tiene que ser mayor que esos 134 MB. Por defecto es **35 MB** y como mucho **150 MB**, así que hay que poner **150 MB** ([Customizable maximum message size](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online#customizable-maximum-message-size)). Lo medido con Flexygo y los límites por defecto (35 MB): un adjunto de **34 MB llega**; uno de **36 MB** Microsoft lo acepta pero **no lo entrega**; uno de **40 MB** lo rechaza y Flexygo muestra el error. Deja margen bajo el tamaño máximo.

    !!! warning "«Enviado» quiere decir aceptado, no entregado"
        En **Outbox Mails**, «Enviado» indica que Microsoft aceptó el correo. Si luego no lo entrega (por ejemplo, por tamaño), Flexygo no se entera: mira la carpeta **Enviados** y si hay un informe de no entrega en el buzón.

4. **Quién lo cambia.** Un administrador de Exchange, en el buzón que envía (el de Flexygo). Ver *Cambiar el tamaño máximo del buzón*, más abajo.
5. **Lo que pasa en el destino.**
    - Si el destinatario está en Microsoft 365, su buzón tiene que admitir recibir ese tamaño (*MaxReceiveSize*, 36 MB por defecto). Lo cambia el administrador de **su** organización.
    - Si sale de Microsoft (Gmail, otro proveedor, un Exchange propio), Microsoft documenta un máximo de **112 MB**, por otro 33 % de codificación ([Exchange Online limits, nota 2](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#message-limits-1)). Un PDF de 100 MB **no llegará** a un destinatario de fuera de Microsoft.
    - El servidor del destinatario puede tener un límite menor y **rechazarlo**. Entonces llega un informe de no entrega al buzón de Flexygo ([What should you check if a large message still fails?](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online#what-should-you-check-if-a-large-message-still-fails)).
6. **Velocidad.** Microsoft Graph admite **150 MB de subida cada 5 minutos** por aplicación y buzón ([Graph throttling limits](https://learn.microsoft.com/en-us/graph/throttling-limits#outlook-service-limits)). Dos correos con un PDF de 100 MB seguidos superan esa cifra: Microsoft responde 429, Flexygo espera lo que pide Microsoft y lo reintenta.
7. **Flexygo.** Si existen los ajustes **MaxSizeAttachment** o **MaxSizeMail**, tienen que admitir 100 MB.

Para ficheros muy grandes, Microsoft recomienda enviar un enlace (OneDrive o SharePoint) en lugar del adjunto ([A better option for very large files](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online#a-better-option-for-very-large-files)).

### Cambiar el tamaño máximo del buzón

Lo hace un administrador de Exchange. El valor va de 1 a 150 MB y se cambia en el buzón que envía (el de Flexygo).

**En el Exchange admin center** ([admin.cloud.microsoft/exchange](https://admin.cloud.microsoft/exchange#/)):

1. Ve a **Recipients** > **Mailboxes** y elige el buzón de Flexygo.
2. Abre **Message size restrictions** y cambia el tamaño máximo de envío y de recepción. La documentación oficial no da más clics que estos.

**O con PowerShell**, conectado como en la sección 7, pasos 3 y 4 ([Set-Mailbox](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-mailbox)):

```powershell
Set-Mailbox -Identity '<UPN del buzón>' -MaxSendSize 150MB -MaxReceiveSize 150MB
```

Microsoft pide esperar **hasta 30 minutos** antes de probar el valor nuevo.

---

## 9. Errores habituales

Los mensajes salen en el resultado de **Comprobar** o de **Enviar prueba**, en la fila de la cola de correo o en Salud. Detrás pueden llevar el estado HTTP entre paréntesis.

| Mensaje de Flexygo | Causa más probable | Qué hacer |
|---|---|---|
| **Revisa el id. o el dominio del inquilino de Entra.** | El Tenant ID no existe o está mal copiado | Cópialo otra vez (paso 3.9) |
| **Revisa el id. de aplicación y su inquilino.** | La aplicación no existe en ese inquilino | Comprueba que el Application (client) ID y el Tenant ID son del mismo inquilino |
| **Revisa el secreto de cliente. Copia el valor, no el identificador.** | Se copió **Secret ID** en lugar de **Value**, o el valor está incompleto | Crea un secreto nuevo y copia **Value** (sección 4) |
| **El secreto de Microsoft 365 ha caducado. Crea otro en Entra y actualízalo en Flexygo.** | El secreto ha pasado su fecha **Expires** | Sección 4, renovación |
| **Microsoft 365 ha denegado el envío. Revisa Mail.Send, el consentimiento del administrador y el acceso al buzón.** | Falta `Mail.Send`, falta el consentimiento, o el buzón está fuera del ámbito | Opción 1: sección 6, pasos 6 y 8. Opción 2: sección 7, paso 8, y espera hasta 2 horas |
| **No se encuentra el buzón. Revisa la dirección de inicio de sesión y el inquilino.** | Se puso un alias en lugar del UPN, o ese usuario no tiene buzón en Exchange Online | Pon el UPN (paso 3.10) |
| **Microsoft 365 ha denegado los adjuntos grandes. Concede el permiso de aplicación Mail.ReadWrite…** | Correo con adjuntos grandes sin `Mail.ReadWrite` | Sección 6, paso 4, o sección 7, paso 7. No queda nada en el buzón |
| **El correo supera el tamaño máximo del buzón de Microsoft 365 (35 MB por defecto, hasta 150 MB…)** | El mensaje pasa del tamaño máximo de envío del buzón | Reduce los adjuntos, envía un enlace o sube el tamaño (sección 8) |
| *The message body and its inline images exceed the Microsoft Graph 4 MB request limit…* | El cuerpo y las imágenes incrustadas no caben en una petición. Esto no lo arregla `Mail.ReadWrite` | Reduce las imágenes del cuerpo o pon un enlace |
| *Microsoft Graph did not answer the send of the draft. Acceptance is unknown…* | Se cortó la conexión al enviar un correo con adjuntos grandes | Mira en **Enviados** antes de reenviarlo, y borra el borrador si sigue en **Borradores** |
| **El servidor no ha confirmado la operación. Revisa la conexión.** | El Backend no llega a Microsoft | Revisa la salida HTTPS a los dominios de la sección 2 |

Más casos que no dan un mensaje propio:

- **El botón Grant admin consent sale desactivado.** Tu cuenta no tiene el rol para conceder permisos de aplicación de Microsoft Graph. Hace falta **Privileged Role Administrator**.
- **Con la opción 2, la aplicación sigue pudiendo usar otros buzones.** Sigue concedido `Mail.Send` en Entra (sección 7, paso 1).
- **Se cambió el permiso y sigue fallando.** Con la opción 1, falta volver a pulsar **Grant admin consent**. Con la opción 2, la caché tarda entre 30 minutos y 2 horas.
- **Una orden de la sección 7 pide `Enable-OrganizationCustomization`.** Ejecútalo una vez y repite la orden (sección 7, paso 5).
- **La prueba dice «aceptado» y no llega nada.** Mira la carpeta **Enviados** y si hay un informe de no entrega en el buzón. Revisa también los límites de la sección 10: con un dominio `onmicrosoft.com`, Microsoft devuelve el error `550 5.7.236` al pasar de 100 destinatarios externos al día.
- **Microsoft responde 429 (demasiadas peticiones).** Flexygo espera lo que pide Microsoft y vuelve a enviar el mismo mensaje. La cola se retrasa, pero no se pierde ni se duplica.

---

## 10. Límites

Se dice de dónde es cada cifra. Lo que Microsoft no publica figura como **no documentado**.

### Del buzón (Exchange Online): valen con cualquier vía

Cuentan igual si el correo sale por Graph, por SMTP o desde Outlook. La página de `sendMail` de Graph dice que la entrega está sujeta a los límites de Exchange Online, y la de SMTP remite a los mismos límites del buzón.

| Límite | Cifra | Fuente |
|---|---|---|
| Mensajes por minuto | **30**. El exceso se retrasa a los minutos siguientes. Por SMTP se rechaza y el cliente tiene que reintentar | [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#sending-limits-1) |
| Destinatarios por día | **10.000** en 24 horas. Al llegar, el buzón no envía hasta que baja de esa cifra | Ídem |
| Destinatarios por mensaje (Para + CC + CCO) | Personalizable **hasta 1.000**. El valor por defecto: **no documentado** en esa página | Ídem |
| Destinatarios externos del inquilino (TERRL) | Depende del número de licencias. Inquilino de prueba: **5.000 al día** | Ídem |
| Envíos desde un dominio `onmicrosoft.com` | **100** destinatarios externos al día por organización | Ídem |
| Tamaño de mensaje | Por defecto **35 MB** al enviar y **36 MB** al recibir. Configurable de **1 a 150 MB**. Fuera de los centros de datos de Microsoft, como mucho **112 MB** | [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#message-limits-1) y [Message size limits](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online) |
| Adjuntos por mensaje | **250** | [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits#message-limits-1) |
| Cabeceras / asunto | **256 KB** en total (32 KB cada una) / **255** caracteres | Ídem |

El tamaño cuenta el mensaje entero: cabeceras, cuerpo, adjuntos y su codificación. Cuenta el límite de envío del remitente y el de recepción de cada destinatario. El ejemplo de la sección 8 lo aplica a un PDF de 100 MB.

### Solo de Microsoft Graph (por aplicación y buzón)

| Límite | Cifra | Fuente |
|---|---|---|
| Peticiones | **10.000** en 10 minutos | [Graph throttling limits · Outlook](https://learn.microsoft.com/en-us/graph/throttling-limits#outlook-service-limits) |
| Peticiones a la vez | **4** | Ídem |
| Subida (POST, PUT, PATCH) | **150 MB** en 5 minutos | Ídem |
| Tamaño de una petición de escritura | **4 MB**. Si se pasa, Microsoft responde 413 | [Use the Microsoft Graph API](https://learn.microsoft.com/en-us/graph/use-the-api) |
| Adjunto en una sola petición | Menos de **3 MB** | [Attach large files](https://learn.microsoft.com/en-us/graph/outlook-large-attachments) |
| Adjunto por sesión de subida | De **3 a 150 MB**, con `Mail.ReadWrite` | Ídem |

Estos límites cuentan por la pareja aplicación-buzón: pasarse con un buzón no afecta a otro.

### Solo de SMTP (envío autenticado con `smtp.office365.com`)

Es lo que usa la autenticación **Usuario y contraseña** contra Microsoft 365.

| Límite | Cifra | Fuente |
|---|---|---|
| Destinatarios / mensajes | **10.000** destinatarios al día y **30** mensajes por minuto. Son las mismas cifras que las del buzón. Si son un contador aparte: **no documentado** | [Set up an application to send email](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365) |
| Tamaño de mensaje por SMTP | Sin cifra propia: **no documentado** aparte del límite del buzón | — |
| Requisitos | Puerto **587** (o 25), TLS 1.2 o 1.3, y SMTP AUTH activado en el buzón. Las organizaciones creadas después de enero de 2020 lo tienen desactivado | Ídem |
| Usuario y contraseña (Basic) | Se **desactiva por defecto** en los inquilinos existentes **a finales de diciembre de 2026**, aunque el administrador puede volver a activarlo. Los inquilinos nuevos ya no lo tienen. La fecha de retirada definitiva se anunciará en el **segundo semestre de 2027** | [Exchange Team, 27-ene-2026](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835) |

### Lo que admite el envío de Flexygo hoy

Leído del código de la versión 10.1:

| Caso | Qué cabe |
|---|---|
| **Microsoft 365 sin `Mail.ReadWrite`** | Todo el mensaje va en una petición de 4 MB, codificado dos veces (MIME y petición). En la práctica, **unos 2,2 MB de adjuntos en total**: en la prueba cupieron 2.250.000 bytes y no 2.400.000. Si no cabe, Flexygo pide `Mail.ReadWrite` |
| **Microsoft 365 con `Mail.ReadWrite`** | El cuerpo y las imágenes incrustadas siguen teniendo que caber en una petición (unos 2,2 MB). Los adjuntos salen aparte: los de menos de 3 MB, en una petición cada uno, y los de 3 MB o más, por partes de 3 MB. Cada adjunto puede tener hasta **150 MB** (límite de Graph). El total lo limita el tamaño máximo de envío del buzón: **35 MB** por defecto y hasta **150 MB** |
| **Usuario y contraseña (SMTP)** | Flexygo no pone tope propio. Manda el tamaño del buzón del servidor de correo |
| **En todos los casos** | Si existen los ajustes de Flexygo **MaxSizeAttachment** (tamaño de cada adjunto) y **MaxSizeMail** (suma de adjuntos), en MB, se comprueban antes de enviar |

Flexygo no impone cuotas propias de mensajes por minuto ni de destinatarios. Si Graph responde 429, espera lo que pide Microsoft y reintenta el mismo mensaje.

---

## Fuentes

Consultadas el **16-dic-2026**. Entre paréntesis, la fecha de actualización que dice cada página.

**Entra y Microsoft Graph**

- [Register an app in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app) (05-dic-2026)
- [Configure app access to web APIs](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-configure-app-access-web-apis) (05-dic-2026)
- [Grant tenant-wide admin consent](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent) (07-dic-2026)
- [Add and manage app credentials](https://learn.microsoft.com/en-us/entra/identity-platform/how-to-add-credentials) (05-dic-2026)
- [How to find your tenant ID](https://learn.microsoft.com/en-us/entra/fundamentals/how-to-find-tenant) (09-abr-2026)
- [Microsoft Graph permissions reference](https://learn.microsoft.com/en-us/graph/permissions-reference) (02-dic-2026)
- [user: sendMail](https://learn.microsoft.com/en-us/graph/api/user-sendmail?view=graph-rest-1.0) (19-jun-2026)
- [Attach large files to Outlook messages](https://learn.microsoft.com/en-us/graph/outlook-large-attachments) (06-ago-2025)
- [Use the Microsoft Graph API](https://learn.microsoft.com/en-us/graph/use-the-api) (06-ago-2025)
- [Microsoft Graph throttling limits](https://learn.microsoft.com/en-us/graph/throttling-limits#outlook-service-limits) (19-nov-2026)

**Exchange Online y PowerShell**

- [RBAC for Applications in Exchange Online](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac) (27-oct-2026)
- [About the Exchange Online PowerShell module](https://learn.microsoft.com/en-us/powershell/exchange/exchange-online-powershell-v2) (01-ago-2026) y [Connect to Exchange Online PowerShell](https://learn.microsoft.com/en-us/powershell/exchange/connect-to-exchange-online-powershell) (18-jun-2026)
- [Set-ExecutionPolicy](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy) (31-ago-2026)
- [Enable-OrganizationCustomization](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/enable-organizationcustomization), [New-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/new-managementscope), [Set-ManagementScope](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/set-managementscope), [Remove-ManagementRoleAssignment](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/remove-managementroleassignment) (16-may-2026)
- [Filterable properties for the RecipientFilter parameter](https://learn.microsoft.com/en-us/powershell/exchange/recipientfilter-properties)
- [Exchange Online limits](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-limits) (23-nov-2026)
- [Message size limits in Exchange Online](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/message-size-limits-exchange-online) (03-nov-2026)
- [Set up a device or application to send email](https://learn.microsoft.com/en-us/exchange/mail-flow-best-practices/how-to-set-up-a-multifunction-device-or-application-to-send-email-using-microsoft-365-or-office-365) (05-oct-2026)
- [Updated SMTP AUTH Basic Authentication deprecation timeline](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835) (27-ene-2026, versión 3.0 del 29-ene-2026)
