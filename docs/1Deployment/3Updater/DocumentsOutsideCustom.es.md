# Sacar los documentos de la carpeta custom

!!! tip "Es una recomendación"
    Vale para cualquier versión. Cada actualización copia la carpeta **custom** entera, fichero a fichero: cuantos más documentos guardes ahí, más tarda. Sácalos una vez y todas las siguientes irán más rápidas.

La carpeta **custom** de la aplicación es para la personalización: logotipos, avatares, imágenes de la interfaz, JavaScript y CSS propios y las DLL de los procesos. No es un buen sitio para los ficheros del **gestor documental** ni del **gestor de imágenes**, que crecen cada día. Esta página explica por qué y cómo sacarlos de ahí sin tocar ningún registro de la base de datos.

!!! warning "Cada actualización copia la carpeta custom entera"
    Al actualizar, la versión nueva se instala en una carpeta nueva y la carpeta **custom** se copia en ella **fichero a fichero**. La versión anterior se conserva para poder volver a ella, con su propia copia. Con miles de documentos, ese paso se alarga: en una instalación real, más de 6.000 ficheros y 4,4 GB añadieron más de un minuto a la actualización.

## El aviso del actualizador

Antes de actualizar, el asistente de [Gestión de versiones](VersionManagement.md) mide la carpeta custom del Frontend (`<carpeta del Frontend>\wwwroot\custom`) y la del Backend (`<carpeta del Backend>\custom`). Si una de ellas tiene más de **100 ficheros** o más de **2 GB**, los requisitos muestran el aviso **Número de ficheros y tamaño de la carpeta custom**, con la carpeta, los ficheros y el tamaño medidos.

Es solo un aviso: puedes **Continuar** con la actualización, pero el despliegue tardará más. Para que deje de salir, sigue los pasos de esta página.

## Por qué basta con dos parámetros

Cada documento y cada imagen se guarda en la base de datos de configuración con una ruta que empieza por `~`, por ejemplo `~/custom/documents/Customers/15/contrato.pdf`. Flexygo no guarda la ruta física: la calcula cada vez que lee el fichero, cambiando `~` por una carpeta:

- Si el parámetro **DocumentPath** (documentos) o **ImagePath** (imágenes) está vacío, `~` es la carpeta `wwwroot` del Frontend. Es lo que viene de fábrica.
- Si tiene valor, `~` es esa carpeta.

Por eso, para sacar los ficheros basta con **copiarlos a una carpeta nueva conservando todo lo que va detrás de `wwwroot`** y rellenar los dos parámetros. Los documentos y las imágenes que ya había se siguen viendo, y los nuevos se guardan en la carpeta nueva.

Ejemplo, con `DocumentPath` = `E:\FlexygoData\MiProyecto`:

| Ruta guardada | Fichero físico |
|---|---|
| `~/custom/documents/Customers/15/contrato.pdf` | `E:\FlexygoData\MiProyecto\custom\documents\Customers\15\contrato.pdf` |

Fíjate en que `custom` sigue en la ruta física, porque forma parte de la ruta guardada.

Los dos parámetros se conservan al actualizar: la actualización respeta los valores que hayas cambiado en los parámetros.

## Pasos

En el ejemplo, la carpeta nueva es `E:\FlexygoData\MiProyecto`. Haz los pasos en un momento con poca actividad: entre la copia y el cambio de los parámetros, lo que se suba solo estará en la carpeta antigua (el paso 6 lo recoge).

### 1. Mira qué carpetas usan los gestores

Lanza esta consulta en la base de datos de configuración:

```sql
SELECT 'Documents' AS Manager, ObjectName, TypeId, [Path] AS Folder FROM Documents_Objects_Config
UNION ALL
SELECT 'Images', ObjectName, TypeId, RootPath FROM Objects_Images_Settings
ORDER BY Manager, Folder;
```

- Las filas con `TypeId` = `flexygo` son las que se mueven con esta guía. Lo normal es que cuelguen de `~/custom/documents` y `~/custom/images`.
- Las de otro tipo (gestión documental del ERP) no usan estos parámetros: ver [Lo que estos parámetros no mueven](#lo-que-estos-parametros-no-mueven).

Comprueba también que no hay rutas guardadas sin `~`:

```sql
SELECT COUNT(*) AS DocumentsWithFullPath FROM Documents_Versions WHERE FilePath NOT LIKE '~%';
SELECT COUNT(*) AS ImagesWithFullPath FROM Objects_Images WHERE [Path] NOT LIKE '~%';
```

Si sale alguna, lee antes [Frontend y Backend en servidores distintos](#frontend-y-backend-en-servidores-distintos).

### 2. Crea la carpeta nueva

Puede ser una carpeta de un disco local o una carpeta de red (`\\servidor\recurso\MiProyecto`). Tiene que estar **fuera de las carpetas de la aplicación**, también de la carpeta donde se guardan las versiones anteriores.

Usa **la misma carpeta para DocumentPath e ImagePath**. Las rutas guardadas ya separan los documentos de las imágenes (`custom/documents`, `custom/images`), y algunos ficheros se suben con un parámetro y se muestran con el otro.

### 3. Da permisos de lectura y escritura

Necesita permiso de **Modificar** sobre la carpeta la cuenta con la que se ejecuta la aplicación:

- **IIS**: la identidad del grupo de aplicaciones del **Backend**, que guarda los ficheros, y la del **Frontend**, que los sirve al descargarlos. La ves en *Grupos de aplicaciones → Configuración avanzada → Identidad*.
- **Suplantación**: si el parámetro **ImpersonateEnabled** está a `true`, los ficheros se leen y escriben con el usuario de **ImpersonateUsername** (y **ImpersonateDomain**, **ImpersonatePassword**). Dale el permiso a ese usuario.
- **Kestrel o servicio de Windows**: la cuenta con la que se ejecuta el servicio. En Linux, el usuario del proceso.

Con la identidad por defecto de IIS (*ApplicationPoolIdentity*):

```shell
icacls "E:\FlexygoData\MiProyecto" /grant "IIS AppPool\<grupo del Frontend>:(OI)(CI)M" /grant "IIS AppPool\<grupo del Backend>:(OI)(CI)M"
```

En una carpeta de red, da el permiso en el recurso compartido y en la carpeta. Las identidades integradas (*ApplicationPoolIdentity*, *LocalSystem*, *NetworkService*) entran en la red con la cuenta del equipo (`DOMINIO\SERVIDOR$`).

### 4. Copia los ficheros conservando la ruta

Copia cada carpeta del paso 1 conservando lo que va detrás de `wwwroot`. Para `~/custom/documents` y `~/custom/images`:

```shell
robocopy "<carpeta del Frontend>\wwwroot\custom\documents" "E:\FlexygoData\MiProyecto\custom\documents" /E /COPY:DAT /R:1 /W:1
robocopy "<carpeta del Frontend>\wwwroot\custom\images" "E:\FlexygoData\MiProyecto\custom\images" /E /COPY:DAT /R:1 /W:1
```

Para comprobar la copia, repite los comandos añadiendo `/L`: así robocopy solo lista. En el resumen, la fila de ficheros debe tener **0** en la columna **Copiado**.

### 5. Rellena los parámetros

En el panel de control → área **Entorno** → *Parámetros*, grupo *Paths* (en la skin flexy2022: *Área de diseño → Entorno → Parámetros*), pon:

- **DocumentPath** = `E:\FlexygoData\MiProyecto`
- **ImagePath** = `E:\FlexygoData\MiProyecto`

Sin `\custom` al final. Después recicla el grupo de aplicaciones del Backend (o reinicia el servicio) para que los tome con seguridad.

### 6. Copia lo que se haya subido entretanto

Repite los comandos del paso 4. Robocopy solo copia lo que falta.

### 7. Comprueba que funciona

1. **Un documento antiguo**: abre un registro con documentos de antes del cambio y descarga uno. Haz lo mismo con una imagen.
2. **Uno nuevo**: sube un documento y comprueba que aparece en `E:\FlexygoData\MiProyecto\custom\documents\...` y no en `wwwroot\custom`.
3. **La ruta guardada**: sigue empezando por `~` (salvo con Frontend y Backend en servidores distintos, ver más abajo):

    ```sql
    SELECT TOP 5 FilePath, flxInsertedDate FROM Documents_Versions ORDER BY flxInsertedDate DESC;
    ```

### 8. Quita las copias antiguas

Cuando la aplicación lleve unos días funcionando con la carpeta nueva, borra de `wwwroot\custom` las carpetas que has movido (en el ejemplo, `custom\documents` y `custom\images`). En la siguiente actualización ya no saldrá el aviso, o saldrá con mucho menos.

### 9. Añade la carpeta a las copias de seguridad

Si las copias de seguridad del servidor incluían la carpeta de la aplicación, ahora tienen que incluir también la carpeta nueva.

## Qué se queda en custom

Solo la personalización de la aplicación: logotipos, avatares, imágenes de la interfaz, JavaScript y CSS propios y las DLL de procesos y complementos. Todo junto no debería pasar de **100-150 MB**. Si después de mover los documentos sigue siendo mucho más, busca qué carpeta pesa más: suelen ser ficheros de datos que alguien guardó ahí.

## Lo que estos parámetros no mueven

- **Propiedades de fichero o de imagen con ruta relativa.** Una propiedad de tipo fichero o imagen con *Root Path Type* = *Relative path (Default)* guarda en la carpeta del Frontend y el navegador la pide directamente bajo `/custom/...`. Esos ficheros tienen que seguir en `wwwroot` mientras la propiedad sea así. Para sacarlos, cambia su *Root Path Type* a *Root folder from settings path* y muévelos con los mismos pasos: la ruta guardada no cambia, pero pruébalo antes con una propiedad (sube, mira y descarga un fichero) y luego mueve los demás. Para encontrarlas:

    ```sql
    SELECT ObjectName, PropertyName, RootPath FROM Objects_Properties
    WHERE ISNULL(RootPathType, 'RelativePath') = 'RelativePath' AND RootPath LIKE '~%custom%';
    ```

- **Gestión documental del ERP.** Si el gestor está configurado como *Ahora Freeware ERP*, los documentos y las imágenes van a las carpetas que dice el ERP (parámetros `PATHFICHEROS` y `PATHIMAGENES`), con su ruta completa. **DocumentPath** e **ImagePath** no se usan, y esos ficheros no suelen estar en custom.
- **Correo.** Los mensajes y adjuntos que guarda el módulo de correo usan su propio parámetro, **MailPath**, que funciona igual que los otros dos.
- **Ficheros temporales de la aplicación**, como las descargas en zip (`custom\downloads`) o los paquetes de `custom\Scripting`. Los genera la aplicación y no hace falta moverlos.
- **Enlaces escritos a mano** a `/custom/documents/...` en plantillas o módulos HTML. Dejan de funcionar al borrar las copias antiguas: cámbialos por los enlaces del gestor documental antes del paso 8.

## Frontend y Backend en servidores distintos

Cuando el Frontend está en otro servidor y **DocumentPath** o **ImagePath** tienen valor, el Backend le pide que guarde cada fichero con la ruta ya resuelta, y en la base de datos queda la **ruta física completa** en lugar de `~`. Esos ficheros se leen bien, pero no siguen un cambio posterior de **DocumentPath** o **ImagePath**. Por eso:

- La carpeta tiene que existir **con la misma ruta** para los dos servidores. Lo más sencillo es una carpeta de red (`\\servidor\recurso\MiProyecto`). Ver [qué más tiene que coincidir](../Architecture.md#rutas-dos-servidores).
- Si las consultas del paso 1 encuentran rutas completas que apuntan a `wwwroot\custom`, esos registros no se mueven solos: hay que copiar sus ficheros y cambiar su ruta en `Documents_Versions` (`FilePath` y `DownloadLink`) y `Objects_Images` (`Path`), con copia de seguridad de la base de datos antes.

## Volver atrás

Mientras no hayas quitado las copias antiguas (paso 8):

1. Copia a `wwwroot\custom` lo que se haya subido a la carpeta nueva, con los comandos del paso 4 al revés (origen y destino cambiados).
2. Deja vacíos **DocumentPath** e **ImagePath** y recicla el grupo de aplicaciones del Backend.
3. Abre un documento y una imagen para comprobarlo.

Los registros que se guardaron con la ruta completa (Frontend en otro servidor) siguen apuntando a la carpeta nueva: no la borres hasta cambiar su ruta.

Ver también: [¿Qué aspectos debo tener en cuenta para la gestión documental?](../../MoreInformation/1FAQ/DocumentManagementConsiderations.md) y [Actualizador de Flexygo](UpdateFlow.md).
