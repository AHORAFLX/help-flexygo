# ¿Qué aspectos debo tener en cuenta para la gestión documental?

Para que la gestión documental se realice correctamente se deben tener en cuenta varios aspectos.

## 1. Dónde se guardan los documentos y las imágenes

De fábrica, los gestores de documentos y de imágenes guardan sus ficheros dentro de la carpeta de la aplicación, en la carpeta `wwwroot` del Frontend (normalmente en `custom\documents` y `custom\images`). Para una aplicación en uso, guárdalos **fuera de la aplicación**: configura `DocumentPath`, `ImagePath` y, si hace falta otro usuario para acceder a la carpeta, los parámetros `Impersonate`:

![](../../docs_assets/images/FAQ/DocumentManagementConsiderations/1.png)

Para acceder a la modificación de estos valores vamos al panel de control → área **Entorno** → *Parámetros*, grupo *Paths* → **Editar** (en la skin flexy2022: **Área de diseño → Entorno → Parámetros → Editar**).

![](../../docs_assets/images/FAQ/DocumentManagementConsiderations/2.png)

!!! warning "No uses la carpeta custom para los documentos"
    Cada actualización copia la carpeta **custom** fichero a fichero, y el actualizador avisa cuando pasa de 100 ficheros o de 2 GB. Para sacar de ahí los documentos y las imágenes que ya tienes, sin cambiar los registros, sigue [Sacar los documentos y las imágenes de la carpeta custom](../../1Deployment/3Updater/DocumentsOutsideCustom.md).

## 2. Permisos de la cuenta de la aplicación

La cuenta con la que se ejecuta la aplicación debe tener permisos de lectura y escritura en las carpetas que usa la gestión documental: en IIS, la identidad de los grupos de aplicaciones del Frontend y del Backend; si `ImpersonateEnabled` está activo, el usuario de `ImpersonateUsername`; en Kestrel o como servicio, la cuenta del servicio.

![](../../docs_assets/images/FAQ/DocumentManagementConsiderations/3.png)

## 3. Tipos de configuración disponibles

En la configuración de la gestión documental podemos elegir entre dos tipos de configuración:

![](../../docs_assets/images/FAQ/DocumentManagementConsiderations/4.png)

* Si elegimos **Ahora Freeware ERP**, nuestra gestión documental se enlazará a la gestión documental del ERP; para ello deberemos indicar el objeto del ERP al cual se enlaza y la clave de dicho objeto.
* Si elegimos **Flexygo standard**, nuestra gestión documental se guardará en la ruta que indiquemos en su configuración, que empieza por `~` (por ejemplo, `~/custom/documents`). `~` es la carpeta de `DocumentPath` (o de `ImagePath` para las imágenes) y, si está vacío, la carpeta `wwwroot` del Frontend: con los parámetros vacíos, los ficheros acaban dentro de la aplicación. Ver [Sacar los documentos y las imágenes de la carpeta custom](../../1Deployment/3Updater/DocumentsOutsideCustom.md).

## 4. Limitaciones de filtrado

Si se necesitasen dos niveles de filtrado para visualizarlo, ten en cuenta que la gestión documental no puede filtrar por el mismo campo dos veces. Para lograrlo, es necesario crear un campo nuevo que concatene ambos valores —este será el campo por el que se relacione la gestión documental y de imágenes— o añadir un campo `identity` a la tabla principal.
