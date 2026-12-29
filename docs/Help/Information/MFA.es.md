# Flexygo MFA

!!! info "Novedad en la versión 10.1"

    Desde el menú del perfil, puedes activar **Autenticación de dos factores** con una app de autenticación o un gestor de contraseñas que genere códigos. Escanea el código QR o introduce la clave manualmente y, después, escribe el código de seis cifras. Guarda los diez códigos de recuperación en un lugar seguro: cada uno sirve una sola vez para acceder sin el teléfono.

    También se aplica a los usuarios de dominio, al inicio de sesión único y a la conexión de asistentes de IA. Los administradores pueden restablecer la configuración de un usuario desde su ficha.

    ![Novedad en la versión 10.1](../../docs_assets/images/MFA/two-factor-app.png)

Implementación del sistema de **Autenticación Multifactor (MFA)**.

¿Qué es MFA y por qué es importante? MFA añade una capa adicional de seguridad al requerir que los usuarios verifiquen su identidad utilizando dos o más métodos antes de acceder a sus cuentas. Esto reduce significativamente el riesgo de accesos no autorizados, protegiendo tus datos y la integridad de tu información.

## Opciones de verificación

Con flexygo MFA, los **administradores** eligen cómo se verifica cada acceso:

* **Email**: llega un código al correo del usuario.
* **SMS**: llega un código a su móvil.
* **Aplicación de autenticación** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>: el usuario lee el código en una aplicación de su móvil, como Microsoft Authenticator o Google Authenticator. No hay que enviar nada.

Recuerda que para usar **MFA por SMS** debes tener configurada la [integración de Abh SMS](../AhoraBusinessHub/AbhSms.md).
{: .flx-warning-card }

### Si no llega el SMS <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

Comprueba que el número de móvil está confirmado. Si el envío falla, la verificación sigue pendiente. Solicita otro código desde la misma pantalla. El reenvío no reinicia la cuenta atrás.

## Usar la aplicación de autenticación <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

### Darla de alta

Si tu administrador la exige, el alta aparece al iniciar sesión. Si no, ábrela tú: en el menú de tu perfil, **Autenticación de doble factor** y **Activar doble factor**.

1. Escanea el código QR con la aplicación. Si no puedes, copia la clave y escríbela en ella.
2. Escribe el código de seis cifras que enseña la aplicación y pulsa **Confirmar y activar**.
3. Guarda los códigos de recuperación.

![Alta de la aplicación, con el código QR y la clave ocultos](../../docs_assets/images/MFA/app-setup-es.png)

### Guardar los códigos de recuperación

Son diez y sirven para entrar sin el móvil. Cada uno vale una sola vez. Pulsa **Copiar códigos** y guárdalos en un lugar seguro, fuera del móvil: no se vuelven a mostrar.

![Códigos de recuperación, ocultos, con el botón para copiarlos](../../docs_assets/images/MFA/app-recovery-codes-es.png)

Para tener otros nuevos, usa **Regenerar códigos de recuperación** en **Autenticación de doble factor**. Los anteriores dejan de valer. Al gastar el último, flexygo te pide generar otros.

### Iniciar sesión

Después de la contraseña, escribe el código de la aplicación. Si marcas **Recordar dispositivo**, no te lo volverá a pedir en ese navegador durante los días que haya fijado el administrador. No la marques en un equipo compartido.

![Pantalla que pide el código de la aplicación](../../docs_assets/images/MFA/app-code-es.png)

### Si pierdes el móvil

Escribe un código de recuperación en lugar del código de la aplicación. Si no te queda ninguno, pide a un administrador que restablezca tu aplicación: la siguiente vez que entres podrás darla de alta en el móvil nuevo.

## Control granular

En flexygo entendemos que no todos los usuarios requieren el mismo nivel de seguridad. Por esta razón, se ha incorporado la posibilidad de definir qué **roles o usuarios** tendrán habilitada la verificación en dos pasos. Esto permite una gestión precisa y eficiente de la seguridad de la aplicación.

## ¿Cómo configurarlo?

En primer lugar, revisa estos ajustes. Están en el **Panel de control**, **Entorno**, **Parámetros**, grupo **Security**:

![Ajustes de MFA](../../docs_assets/images/MFA/mfa-settings-es.png)

* **MFA_Type**: el tipo de MFA que se utilizará: email, SMS o aplicación de autenticación.
* **MFA_cookie_duration**: los días durante los que no se vuelve a pedir el código en un navegador recordado. Con 0, la casilla no aparece.
* **MFA_AllowAuthenticator** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>: permite que cualquier usuario active la aplicación desde su perfil, aunque **MFA_Type** sea otro. Viene activado.

Después, indica en el usuario o en su rol a quién se le exige el MFA.

![Doble factor en la ficha de un usuario](../../docs_assets/images/MFA/mfa-user-es.png)

![Doble factor en un rol](../../docs_assets/images/MFA/mfa-role-es.png)

Con el tipo email, al iniciar sesión se pide el código recibido:

![Pantalla que pide el código recibido por email](../../docs_assets/images/MFA/mfa-email-code-es.png)

### Administrar la aplicación de autenticación <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

| Quiero | Cómo |
|---|---|
| Exigirla | Elige la aplicación en **MFA_Type** y activa el doble factor en el usuario o en su rol. Quien no la tenga la dará de alta al iniciar sesión. |
| Dejarla como opción | Deja **MFA_AllowAuthenticator** activado. Quien la active la usará en lugar del email o el SMS. |
| No permitirla | Desactiva **MFA_AllowAuthenticator** y elige otro tipo en **MFA_Type**. A quien ya la tenía deja de pedírsele. |
| Quitársela a alguien | En la ficha del usuario, pulsa **Restablecer aplicación autenticadora**. Si la tiene exigida, la dará de alta otra vez al entrar. |

![Ficha de un usuario con la opción para restablecer la aplicación](../../docs_assets/images/MFA/app-reset-es.png)

Quien la tiene exigida no puede desactivarla. Quien la activó por su cuenta, sí.

### Dominio, inicio de sesión único y Cl@ve

La aplicación también se pide a los **usuarios de dominio**, tanto si escriben la contraseña como si entran automáticamente con su sesión de Windows.

Con **inicio de sesión único** o [Cl@ve](../Connectors/ClaveAuthentication.md), flexygo está preparado para pedir el código al volver del proveedor. Antes de exigirla, compruébalo en tu entorno con un usuario de prueba.
{: .flx-warning-card }
