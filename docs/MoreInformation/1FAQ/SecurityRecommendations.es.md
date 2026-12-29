# Recomendaciones de seguridad

La seguridad en Flexygo se basa en tres pasos fundamentales.

## 1er paso: HTTPS y certificados SSL

La clave de la mayoría de las cosas pasa por tener una dirección segura para la aplicación (`https://`), mediante la instalación de un certificado de pago para el dominio. Esto permite:

* Desactivar HTTP y usar solo HTTPS
* Encriptar las comunicaciones entre cliente y servidor
* Proteger contraseñas y documentos compartidos

## 2º paso: gestión de contraseñas

Flexygo implementa mecanismos de protección automática, incluyendo el bloqueo tras cinco intentos fallidos y la configuración de parámetros de complejidad.

### Limpia los registros antiguos del Visor de eventos { #limpiar-visor }

Los registros que dejan las actualizaciones hechas en IIS pueden contener contraseñas de la base de datos. Límpialos en el servidor del backend, y hazlo **después** de actualizar, porque cada actualización puede dejar registros nuevos:

1. Abre el **Visor de eventos** como administrador y ve a **Registros de Windows → Aplicación**.
2. Pulsa **Filtrar registro actual** y, en **Orígenes del evento**, marca los que empiezan por `FlexygoUpdater`. Si no sale ninguno, no hay nada que limpiar.
3. Pulsa **Vaciar registro**. Windows no deja borrar eventos sueltos: se vacía el registro entero, también lo de otros programas. Si tienes que conservarlo, elige **Guardar y borrar** y deja el fichero donde solo lleguen los administradores.
4. Borra también las copias que hayas exportado o enviado a otro sistema de registros.
5. Si alguien más ha podido leerlos, cambia la contraseña del usuario de SQL Server y [ponla en el `appsettings` del backend](../../1Deployment/2ConfigWizard/EncryptedSettings.md#cambiar-un-valor-cifrado-a-mano).

## 3er paso: auditoría de seguridad

Para clientes con requerimientos especiales se recomienda una auditoría completa de: firewalls, comunicaciones, versiones del sistema operativo y antivirus.

## Medidas de seguridad integradas en Flexygo

* Análisis estático de código
* Security testing (hacking ético)
* Bloqueo heurístico mediante listas blancas/grises
* Sentinel Agent para auditoría forense
* Despliegue continuo
* Registro de auditoría de acciones de usuarios

!!! warning "Importante"
    Nunca deberás garantizar a tu cliente que tu sistema es 100 % seguro, ya que no lo es ni con Flexygo ni con nada.

## Véase también

* [Guía de Configuración Segura](../4Security/SecureConfigurationGuide.md)
* [Requisitos mínimos](MinimumRequirements.md)
