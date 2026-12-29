# Solución de Problemas: Despliegue

Guía de diagnóstico para los problemas más frecuentes al configurar y poner en marcha Flexygo.

---

## Configuración

### El Frontend no conecta con el Backend

**Síntoma:** La aplicación Frontend carga pero no muestra datos. Las peticiones a la API devuelven errores de red (`Failed to fetch`, `ERR_CONNECTION_REFUSED`) o errores CORS.

**Causa:** La URL del backend configurada en `appsettings.json` del Frontend es incorrecta, apunta a un host no accesible, o falta el protocolo (`http://`).

**Solución:**

1. Abre el `conf\appsettings.json` del Frontend en el directorio de instalación.
2. Localiza la clave `BackendEndpoint` y verifica que apunta a la URL correcta del Backend, terminada en `/api/backend/`:
   ```json
   {
     "BackendEndpoint": "http://localhost:7110/api/backend/"
   }
   ```
3. Asegúrate de que la URL incluye el protocolo (`http://` o `https://`) y la ruta virtual si la hay. Si Frontend y Backend están en el mismo servidor, usa una dirección local (`localhost`) y no el dominio público.
4. Si `BackendEndpoint` tiene la URL pública, la del proxy, comprueba que el propio servidor puede abrirla: ver [El servidor de Flexygo debe abrir su propia URL pública](../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md#public-url).
5. Reinicia el pool de aplicaciones del Frontend en IIS.

!!! tip "Asistente de configuración"
    Puedes usar el asistente de configuración integrado para establecer la URL del backend sin editar `appsettings.json` manualmente. Consulta la [guía de configuración del despliegue](../1Deployment/2ConfigWizard/Configuration.md).


### El Backend no arranca: error de base de datos

**Síntoma:** El Backend devuelve HTTP 500 en todas las peticiones. Los logs de IIS o del Event Viewer muestran mensajes como `Cannot open database`, `Login failed for user` o `A network-related error occurred`.

**Causa:** La cadena de conexión a SQL Server en `appsettings.json` del Backend es incorrecta: servidor mal escrito, credenciales erróneas o la base de datos no existe.

**Solución:**

1. Abre el `conf\appsettings.json` del Backend en el directorio de instalación.
2. Localiza las claves `ConnectionStrings.ConfConnectionString` (base de datos de configuración) y `ConnectionStrings.DataConnectionString` (base de datos de datos) y verifica cada parte:
   ```json
   {
     "ConnectionStrings": {
       "ConfConnectionString": "Data Source=NOMBRE_SERVIDOR;Initial Catalog=NOMBRE_BD_CONF;User ID=USUARIO;Password=CONTRASEÑA;Encrypt=False;Trust Server Certificate=True",
       "DataConnectionString": "Data Source=NOMBRE_SERVIDOR;Initial Catalog=NOMBRE_BD_DATOS;User ID=USUARIO;Password=CONTRASEÑA;Encrypt=False;Trust Server Certificate=True"
     }
   }
   ```
   En IIS y en un contenedor de producción las cadenas de conexión están cifradas (empiezan por `enc:v1:`). Para leerlas o cambiarlas, descífralas con `Flexygo.Backend.exe config decrypt`, edítalas y reinicia; al arrancar se vuelven a cifrar. Ver [¿Cómo descifrar y volver a cifrar la configuración?](../MoreInformation/1FAQ/DecryptWebConfig.md) y [Cifrado de los appsettings](../1Deployment/2ConfigWizard/EncryptedSettings.md).
3. Comprueba que puedes conectarte con esas credenciales desde SQL Server Management Studio o `sqlcmd`.
4. Si usas autenticación de Windows, asegúrate de que la cuenta del pool de aplicaciones tiene acceso a la BD.
5. Reinicia el pool de aplicaciones del Backend.


### Cambios en appsettings.json no tienen efecto

**Síntoma:** Se edita `appsettings.json` pero la aplicación sigue comportándose igual. Los cambios no se reflejan.

**Causa:** La aplicación tiene el archivo cacheado en memoria. IIS no detecta el cambio automáticamente en todos los entornos.

**Solución:**

1. En IIS, selecciona el pool de aplicaciones correspondiente.
2. Haz clic derecho → **Reciclar** (Recycle).
3. Si el problema persiste, detén y vuelve a iniciar el pool de aplicaciones.


### Una operación larga se corta a los 10 minutos <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

**Síntoma:** un proceso, un informe o una exportación que tarda mucho se corta con un error de tiempo agotado, siempre al mismo tiempo (por defecto, 10 minutos).

**Causa:** cada llamada del Frontend al Backend tiene un tiempo máximo. Lo fija el ajuste **BackendCallTimeoutSeconds** (grupo *System*), en segundos: 600 por defecto.

**Solución:**

1. En los ajustes de la aplicación (*Settings*), busca **BackendCallTimeoutSeconds** y pon los segundos que necesites. Vacío o con un valor no válido vale 600; el máximo es 2000000.
2. Guarda. El Frontend lo recoge del Backend en unos segundos, **sin reiniciar**.

Antes de subirlo, mira si la operación se puede acortar: una llamada que tarda minutos tiene a la persona esperando. El [panel de la aplicación](../Help/Administration/HealthPanel.md) dice en qué gasta el tiempo.

### HTTP 500.19 con el código 0x80070021, o 405 al editar y borrar

**Síntoma:** la aplicación no abre y muestra **HTTP 500.19**, código **0x80070021**, «Esta sección de configuración no puede utilizarse en esta ruta»; o abre, pero los PUT y DELETE de la WebAPI dan **405**.

**Causa:** IIS tiene bloqueadas las secciones `modules` o `handlers`, o WebDAV se queda esas peticiones.

**Solución:** sigue [IIS: WebDAV y secciones bloqueadas](../1Deployment/IisWebDav.md).

Al instalar o migrar, el instalador permite las secciones por su cuenta. Si muestra **IIS no ha podido habilitar o comprobar la configuración**, ejecuta la orden del mensaje en **Windows PowerShell de 64 bits** como administrador y repite la operación.

### HTTP 500.24 al heredar la suplantación de ASP.NET <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

Si el Frontend o el Backend falla al arrancar bajo un sitio de IIS que usa suplantación de ASP.NET, revisa el `web.config` de la aplicación afectada. La plantilla de producto ya incluye este elemento en ambos proyectos.

1. Abre el bloque `system.webServer` dentro de `<location path="." inheritInChildApplications="false">`.
2. Si ya hay un elemento `validation`, ajusta su atributo. Si falta, añade la línea siguiente dentro del bloque.

    ```xml
    <validation validateIntegratedModeConfiguration="false" />
    ```

3. Guarda el archivo y vuelve a abrir la aplicación. Puedes mantener la configuración del sitio padre.

Comprueba también los proyectos creados con plantillas anteriores. El [actualizador conserva el archivo existente](../1Deployment/3Updater/UpdateFlow.md#que-pasa-con-webconfig-en-iis).

### Tras copiar la aplicación a otro servidor, da el error 500.30

**Síntoma:** la aplicación funcionaba en su servidor y, copiada a otro, IIS responde con **HTTP Error 500.30** (*ASP.NET Core app failed to start*).

**Causa:** las contraseñas y claves de `appsettings.json` están cifradas y solo se leen en el servidor donde se cifraron. Lo confirma el Visor de eventos, en **Registros de Windows → Aplicación**, con el texto *Some values of the configuration cannot be decrypted on this machine*. Si el texto es otro, la causa también lo es.

**Solución:** sigue los [pasos para el Backend y el Frontend](../1Deployment/2ConfigWizard/EncryptedSettings.md#pasos-backend-y-frontend).

### Tras actualizar, la aplicación da el error 500.31 <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

**Síntoma:** después de actualizar a la 10.1 o posterior, IIS responde con **HTTP Error 500.31** (*Failed to load ASP.NET Core runtime*).

**Causa:** desde la 10.1, Flexygo funciona sobre .NET 10 y el servidor no tiene el **Hosting Bundle de .NET 10**. El asistente de versiones lo comprueba antes de actualizar, pero no lo ve si la actualización se hizo por otra vía o si se desinstaló después.

**Solución:** instala el Hosting Bundle de .NET 10 y reinicia IIS. Ver [Instalar .NET 10 antes de actualizar a la 10.1](../1Deployment/3Updater/Net10Runtime.md).

### La web no abre después de actualizar

**Síntoma:** la actualización ha terminado, o estaba terminando, y la aplicación no abre o da un error **503**.

**Causa:** tras cambiar de versión, la aplicación tarda un poco en arrancar.

**Solución:** espera un par de minutos y recarga con **F5**. Si a los cinco minutos sigue igual, mira [qué hacer según el error](../1Deployment/3Updater/VersionManagement.md#no-responde).

### Gestión de versiones solo ofrece versiones beta

**Síntoma:** hay una versión estable publicada, pero en la lista solo sale una beta.

**Causa:** el ajuste **AutoUpdateBeta** está encendido. Con él, Flexygo solo busca versiones beta.

**Solución:** en **Gestión de versiones → Más acciones → Ajustes**, apaga **AutoUpdateBeta** y vuelve a buscar versiones. Ver [los ajustes del actualizador](../1Deployment/3Updater/VersionManagement.md#ajustes).

### La actualización de una aplicación 1.4 se queda en «Update in progress»

**Síntoma:** la ventana se queda en el mismo paso y no avanza, sin ningún error.

**Solución:** recarga la página y lanza la actualización otra vez. Si vuelve a pasar, comprueba que el servidor tiene el Hosting Bundle de .NET 10. Ver [los pasos](../1Deployment/3Updater/UpgradeNotes.md#update-in-progress).

### El actualizador no puede consultar los avisos

**Síntoma:** en los requisitos sale **No se han podido consultar los avisos de…**.

**Causa:** el servidor no llega al sitio donde se publican los paquetes.

**Solución:** comprueba la conexión y, si no puedes arreglarla ahora, lee los avisos por tu cuenta antes de seguir. Ver [qué mirar según tu versión](../1Deployment/3Updater/VersionManagement.md#sin-avisos).

### Bucle de redirecciones infinito tras un proxy inverso

**Síntoma:** La aplicación no llega a cargar y el navegador redirige sin parar. Al inspeccionar la petición se ve una respuesta **307** cuya cabecera `location` es **idéntica a la URL solicitada**. No aparece ningún error en ninguna parte: ni en el Visor de eventos, ni en los logs de la aplicación, ni en los de IIS.

**Causa:** Hay un proxy inverso delante (nginx, ARR, un balanceador) que termina el TLS y entrega la petición a Flexygo por `http` sin reenviar la cabecera `X-Forwarded-Proto`. La aplicación cree entonces que la petición es insegura y redirige a `https`; el proxy la vuelve a entregar por `http` y el ciclo no termina. Un 307 es una respuesta correcta, y por eso no se registra en ningún sitio.

**Solución:**

1. Configura el proxy para que reenvíe el esquema original. En nginx, dentro del bloque `location`:
   ```nginx
   proxy_set_header X-Forwarded-Proto $scheme;
   ```
2. Recarga el proxy y vuelve a probar.
3. Si no puedes tocar el proxy de inmediato, desactiva la redirección en el `appsettings.json` del Frontend y recicla el pool de aplicaciones:
   ```json
   {
     "HttpsRedirection": false
   }
   ```

!!! tip "Configuración completa"
    Los requisitos de un despliegue con proxy delante están en [Despliegue tras un proxy inverso](../1Deployment/6ReverseProxy/index.md).


### Los WebSockets fallan desde fuera y funcionan dentro del servidor

**Síntoma:** desde fuera, la consola del navegador muestra un error de conexión WebSocket a `…/hubs/generic` o `…/_blazor`, y en **Red**, filtrando por **WS**, esas peticiones no responden **101**. Dentro del servidor, contra el IIS, sí funcionan.

**Causa:** hay un proxy inverso delante (Apache, nginx, ARR, un WAF) que no deja pasar la petición de cambio a WebSocket.

**Solución:** configura el proxy para que deje pasar WebSockets. Los pasos para cada proxy están en [WebSockets y mayúsculas en la ruta tras un proxy inverso](../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md). Si tampoco funcionan dentro del servidor, instala la característica **Protocolo WebSocket** en el IIS.


### La ruta con otras mayúsculas da 404

**Síntoma:** `https://servidor/miapp` funciona, pero `https://servidor/MIAPP` o `https://servidor/MiApp` da **404**. Contra el IIS, las dos funcionan.

**Causa:** hay un proxy inverso delante, normalmente Apache o nginx, que distingue mayúsculas en la ruta. El IIS no las distingue, pero la petición no le llega: el 404 lo devuelve el proxy.

**Solución:** haz que el proxy redirija cualquier combinación de mayúsculas a la ruta bien escrita. Ver [WebSockets y mayúsculas en la ruta tras un proxy inverso](../1Deployment/6ReverseProxy/WebSocketsAndPathCase.md).


### La auditoría de accesos registra siempre la misma IP

**Síntoma:** Todos los inicios de sesión aparecen con la misma dirección IP, o las restricciones de IP por usuario bloquean a quien no deberían.

**Causa:** Hay un proxy inverso delante y la aplicación está viendo su dirección en lugar de la del cliente. Flexygo sólo acepta la IP reenviada cuando la petición procede de un proxy declarado.

**Solución:**

1. Averigua desde qué dirección abre el proxy la conexión contra el servidor. En IIS es el campo `c-ip` del log del sitio, bajo `C:\inetpub\logs\LogFiles`.
2. Declárala en el `appsettings.json` de Frontend y Backend:
   ```json
   {
     "ForwardedHeaders": {
       "KnownProxies": [ "192.168.1.10" ]
     }
   }
   ```
3. Comprueba que el proxy reenvía la cabecera `X-Forwarded-For`.
4. Recicla los pools de aplicaciones.

!!! note "Proxy en la misma máquina"
    Si el proxy corre en el mismo servidor que Flexygo no hace falta declarar nada: las direcciones locales se aceptan de fábrica.


## Entorno de desarrollo

### VS Code no reconoce el proyecto (IntelliSense no funciona)

**Síntoma:** VS Code muestra errores de referencia en archivos `.cs`. IntelliSense no ofrece sugerencias o muestra "Unable to resolve...". La extensión C# Dev Kit muestra advertencias en la barra de estado.

**Causa más frecuente A:** El .NET SDK requerido no está instalado o la versión es incorrecta.

**Causa más frecuente B:** VS Code se abrió en un directorio padre en lugar del directorio raíz del proyecto/solución `.sln`.

**Solución A — Verificar SDK:**

```bash
dotnet --version
dotnet --list-sdks
```

El proyecto Flexygo requiere **.NET 10** para el backend/frontend desde la versión 10.1 (**.NET 9** con la 10.0). El servidor MCP requiere **.NET 10**. Si falta alguno, descárgalo desde [https://dotnet.microsoft.com/download](https://dotnet.microsoft.com/download).

**Solución B — Abrir el directorio correcto:**

1. En VS Code, usa **Archivo → Abrir carpeta** y selecciona la carpeta que contiene el archivo `.sln` de tu solución.
2. Alternativamente, abre la solución directamente desde Visual Studio 2022.
3. Recarga la ventana con `Ctrl+Shift+P` → **Developer: Reload Window**.

!!! note "Visual Studio 2022"
    Para trabajar con proyectos de base de datos (`.sqlproj`), se requiere **Visual Studio 2022**. VS 2026 Insiders no soporta proyectos de BD estilo SDK. Consulta los [requisitos del producto](../2ProductDevelopment/1Requirements.md).


### Docker: el contenedor no arranca o reinicia en bucle

**Síntoma:** Al ejecutar `docker compose up`, uno o varios contenedores entran en estado `Restarting`. Los logs muestran errores de conexión o variables de entorno no definidas.

**Causa más frecuente:** Variables de entorno no definidas en el archivo `.env` o cadena de conexión incorrecta.

**Solución:**

1. Revisa los logs del contenedor:
   ```bash
   docker compose logs flx-backend
   ```
2. Comprueba que el archivo `.env` existe junto al `docker-compose.yml` y define todas las variables requeridas (como mínimo `SQL_PASSWORD` y `FRONTEND_PORT`/`BACKEND_PORT`).
3. Asegúrate de que los puertos no están en uso por otro proceso:
   ```bash
   netstat -ano | findstr "8080"
   ```
