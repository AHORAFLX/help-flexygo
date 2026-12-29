# IIS: WebDAV y secciones bloqueadas

Flexygo recibe peticiones **PUT** y **DELETE**: las usan la WebAPI y varias funciones internas. En IIS hay dos cosas que lo impiden:

| Qué se ve | Qué pasa | Qué hacer |
|---|---|---|
| La aplicación no abre: **HTTP 500.19**, código **0x80070021**, «Esta sección de configuración no puede utilizarse en esta ruta» | IIS tiene **bloqueadas** las secciones `modules` o `handlers`, y el `web.config` de Flexygo las necesita | [Permitir las dos secciones](#unlock) |
| La aplicación abre, pero editar o borrar por la WebAPI da **HTTP 405** (*Method Not Allowed*) | **WebDAV** está instalado en IIS y se queda los PUT y DELETE | [Quitar WebDAV de la aplicación](#webdav) |

**Desde qué versión pasa.** El 500.19 puede salir desde la primera versión estable de la 10.0 (la 10.0.0.1): desde entonces el `web.config` de Flexygo quita WebDAV de la aplicación, y para eso necesita las dos secciones. Pasa **aunque WebDAV no esté instalado**. Si tu 10.0 ya funciona en ese servidor, ya tiene el permiso y no hay que hacer nada antes de actualizar. Si el 500.19 sale al actualizar, es que el permiso se dio solo a la ruta de la aplicación: dáselo al sitio con las órdenes de abajo.

---

## Permitir las secciones `modules` y `handlers` { #unlock }

Hace falta ser administrador del servidor. Elige una de las dos formas. El cambio reinicia las aplicaciones afectadas durante unos segundos.

=== "Solo tu sitio"

    Es lo recomendado: el resto de sitios del servidor siguen como están. Abre el **Símbolo del sistema** (`cmd`, no PowerShell) **como administrador** y cambia `Sitio` por el nombre del sitio de IIS donde está la aplicación:

    ```bat
    %windir%\system32\inetsrv\appcmd.exe unlock config "Sitio" /section:system.webServer/modules /commit:apphost
    %windir%\system32\inetsrv\appcmd.exe unlock config "Sitio" /section:system.webServer/handlers /commit:apphost
    ```

    - Vale para todas las aplicaciones de ese sitio: el Frontend, el Backend y la copia que prepara el actualizador, que va en otra ruta del mismo sitio.
    - Si el Backend está en otro sitio, repite las dos órdenes con el suyo.
    - Para permitirlo solo a una aplicación, pon también su ruta: `"Sitio/miapp"`. Entonces, al actualizar, la copia de la versión nueva puede dar el 500.19.

=== "Todo el servidor"

    Cualquier aplicación del servidor podrá cambiar esas dos secciones en su `web.config`. Úsalo si el servidor es solo para tus aplicaciones.

    **Con pantallas**

    1. Abre el **Administrador de Internet Information Services (IIS)** y selecciona el **servidor**, el primer nodo del árbol.
    2. Abre **Delegación de características**.
    3. Selecciona **Módulos** y, a la derecha, pulsa **Lectura y escritura**.
    4. Haz lo mismo con **Asignaciones de controlador**.

    **Con órdenes**, en el **Símbolo del sistema** (`cmd`, no PowerShell) como administrador:

    ```bat
    %windir%\system32\inetsrv\appcmd.exe unlock config /section:system.webServer/modules
    %windir%\system32\inetsrv\appcmd.exe unlock config /section:system.webServer/handlers
    ```

**Comprueba** que la aplicación abre. Si el 500.19 sigue, mira en la página del error **Archivo de configuración** y **Origen de configuración**: dicen qué fichero y qué sección siguen bloqueados.

El [instalador](1Installer/Deployment.md) lo hace solo para las aplicaciones que instala o migra. Si no puede, muestra la orden que hay que ejecutar.

---

## Quitar WebDAV de la aplicación { #webdav }

El `web.config` que trae Flexygo ya lo hace. El 405 sale cuando la aplicación conserva un `web.config` propio o antiguo: el actualizador [respeta el que ya existe](3Updater/UpdateFlow.md#que-pasa-con-webconfig-en-iis).

**Cómo saberlo.** Pide un DELETE a una dirección que no existe, así no se toca ningún dato:

```powershell
curl.exe -k -i -X DELETE https://servidor/miapp/prueba-webdav
```

- **404**: la petición llega a Flexygo. WebDAV no molesta.
- **405**: se la queda IIS.

Repite la prueba con la dirección del Backend.

**Cómo arreglarlo.** En el `web.config` del **Frontend** y en el del **Backend**, dentro de `<system.webServer>`, añade lo que falte. Si `<modules>` o `<handlers>` ya existen, pon la línea dentro, sin repetirlos:

```xml
<system.webServer>
  <modules>
    <remove name="WebDAVModule" />
  </modules>
  <handlers>
    <remove name="WebDAV" />
    <!-- Deja aquí la línea add name="aspNetCore" que ya tienes -->
  </handlers>
</system.webServer>
```

Hacen falta **las dos** líneas `remove`. Quitar solo el controlador, o apagar la publicación de WebDAV, no basta: los PUT y DELETE siguen dando 405. Si al guardar sale el 500.19, [permite antes las secciones](#unlock).

Si nadie usa WebDAV en el servidor, también puedes desinstalarlo: es la característica **Publicación en WebDAV** de IIS.
