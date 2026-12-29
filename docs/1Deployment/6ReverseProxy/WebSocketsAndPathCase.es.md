# WebSockets y mayúsculas en la ruta tras un proxy inverso

Cuando hay un proxy inverso delante del IIS (Apache, nginx, otro IIS con ARR, un FortiWeb u otro WAF), aparecen dos problemas que no se ven desde el propio servidor:

1. **Los WebSockets fallan desde fuera** y funcionan dentro del servidor.
2. **La ruta con otras mayúsculas da 404**: `/MIAPP` falla y `/miapp` funciona.

Las dos cosas se arreglan **en el proxy**, no en Flexygo. Esta página explica cómo reconocerlas, cómo comprobarlas y qué configurar en cada proxy.

!!! warning "Requisito del proxy"
    Si hay un proxy inverso delante de Flexygo, **debe dejar pasar WebSockets** y **no distinguir mayúsculas en la ruta** de la aplicación. Además debe reenviar las cabeceras que explica [Despliegue tras un proxy inverso](index.md).

---

## Síntomas

### Los WebSockets fallan desde fuera

- Desde fuera, la consola del navegador muestra un error como `WebSocket connection to 'wss://…/miapp/hubs/generic?id=…' failed` (o en `/_blazor`).
- Dentro del servidor, entrando por `localhost` o por la IP del IIS, no aparece el error.

Flexygo usa WebSockets (SignalR) en `/hubs/generic` y `/_blazor`. Cuando no pueden abrirse, SignalR intenta otros transportes, más lentos, y lo que depende de ellos funciona peor o no funciona.

### La ruta con otras mayúsculas da 404

- `https://servidor/miapp` funciona y `https://servidor/MIAPP` o `https://servidor/MiApp` devuelve **404**.
- Dentro del servidor, contra el IIS, las dos funcionan.

**Por qué pasa:** el IIS no distingue mayúsculas en la ruta, pero Apache y nginx sí. La regla del proxy solo reconoce la ruta tal como está escrita en su configuración; con otras mayúsculas no la reconoce, la petición no llega al IIS y el 404 lo devuelve el propio proxy.

---

### La página se abre por HTTPS pero pierde la conexión <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #reconnect-101 }

Si el navegador pierde la conexión, Flexygo carga el módulo de reconexión desde la ruta de la aplicación. Así conserva el HTTPS público aunque el tramo interno al servidor use HTTP. Si el aviso no aparece, comprueba en la pestaña Red del navegador que `js/blazor/components/reconnectmodal.js` se descarga bajo la misma ruta pública de la aplicación. Después revisa la conexión WebSocket.

## Cómo comprobarlo

### Qué proxy hay delante

Mira las cabeceras de la respuesta desde fuera, en las herramientas de desarrollo del navegador (++f12++ → **Red** → la primera petición → **Encabezados de respuesta**) o con `curl`:

```bash
curl -I https://servidor/miapp/
```

Una pista habitual es una respuesta con `Server: Apache` y a la vez `X-Powered-By: ASP.NET`: la respuesta sale del IIS y pasa por un Apache. Algunos proxies no se anuncian; si no hay cabecera `Server` que lo diga, pregunta a quien administre la red.

### Si los WebSockets pasan

1. Abre la aplicación **desde fuera**.
2. Abre las herramientas de desarrollo (++f12++) → **Red**, filtra por **WS** (en versiones recientes de Chrome, **Socket**) y recarga la página.
3. Selecciona la petición a `hubs/generic` o a `_blazor` y mira su estado:
    - **101 Switching Protocols**: el WebSocket se ha abierto. El proxy lo deja pasar.
    - **Cualquier otro código** (400, 404, 502, 503) o una petición fallida: el proxy no deja pasar el WebSocket.

Repite la prueba dentro del servidor, contra el IIS. Si dentro da 101 y desde fuera no, el problema está en el proxy. Si tampoco da 101 dentro, falta la característica **Protocolo WebSocket** en el IIS de la aplicación ([ver abajo](#iis-de-la-aplicacion)).

### Si la ruta distingue mayúsculas

```bash
curl -I https://servidor/miapp/
curl -I https://servidor/MIAPP/
```

Si la primera responde y la segunda da 404 (normalmente con `Server` del proxy), el proxy distingue mayúsculas.

---

## Configuración

En los ejemplos, `/miapp` es la ruta de la aplicación en el IIS e `IP_DEL_IIS` la dirección del IIS tal como la ve el proxy. Cámbialas por las tuyas y escribe la ruta con las mismas mayúsculas que la aplicación del IIS.

### Apache

**1. Activa los módulos.** En Debian y Ubuntu:

```bash
sudo a2enmod proxy proxy_http proxy_wstunnel rewrite headers
sudo systemctl reload apache2
```

En otras distribuciones se cargan con `LoadModule` (en Red Hat y derivados, en `/etc/httpd/conf.modules.d/`). Si el IIS va por `https`, activa también `ssl`.

**2. Configura el sitio.** Dentro del `<VirtualHost>` que publica la aplicación:

```apache
ProxyPreserveHost On
ProxyTimeout 3600
RequestHeader set X-Forwarded-Proto "https"

RewriteEngine On

# 1. Otra combinación de mayúsculas: redirige a la ruta bien escrita
RewriteCond %{REQUEST_URI} !^/miapp(/|$)
RewriteRule ^/miapp(/.*)?$ /miapp$1 [NC,R=301,L]

# 2. WebSockets hacia el IIS
RewriteCond %{HTTP:Upgrade} =websocket [NC]
RewriteCond %{HTTP:Connection} upgrade [NC]
RewriteRule ^/miapp/(.*) ws://IP_DEL_IIS/miapp/$1 [P,L,NC]

# 3. El resto de peticiones
ProxyPass        /miapp http://IP_DEL_IIS/miapp
ProxyPassReverse /miapp http://IP_DEL_IIS/miapp
```

Recarga Apache (`sudo systemctl reload apache2`) y repite las [comprobaciones](#como-comprobarlo).

| Directiva | Para qué sirve |
|-----------|----------------|
| `ProxyPreserveHost On` | Pasa al IIS el nombre con el que entró el usuario, no la IP del `ProxyPass` |
| `ProxyTimeout 3600` | Segundos que el proxy espera al IIS. Un valor corto corta los procesos e informes largos |
| `RequestHeader set X-Forwarded-Proto "https"` | Solo si Apache termina el TLS. Sin ella, la aplicación entra en un [bucle de redirecciones](index.md) |
| Regla 1 | La condición, sin `[NC]`, deja fuera la ruta bien escrita; la regla, con `[NC]`, recoge cualquier otra combinación y la redirige con un 301, sin tocar el resto de la URL ni la consulta |
| Regla 2 | Las peticiones con `Upgrade: websocket` se envían como WebSocket (`ws://`) al IIS |

!!! tip "Si el IIS va por https"
    Usa `wss://` en la regla 2 y `https://` en `ProxyPass` y `ProxyPassReverse`, y añade `SSLProxyEngine On` al `<VirtualHost>`. Si el certificado del IIS no es de confianza para Apache, ver [más abajo](#iis-certificate).

!!! info "Apache 2.4.47 o posterior"
    Desde la 2.4.47, `mod_proxy_http` puede encargarse él mismo de los WebSockets. En lugar de la regla 2 basta con añadir `upgrade=websocket` al `ProxyPass`, y ya no hace falta `proxy_wstunnel`:

    ```apache
    ProxyPass        /miapp http://IP_DEL_IIS/miapp upgrade=websocket
    ProxyPassReverse /miapp http://IP_DEL_IIS/miapp
    ```

    La versión se ve con `apache2 -v` (o `httpd -v`).

#### Si el certificado del IIS es interno, autofirmado, caducado o de otro nombre { #iis-certificate }

Con el IIS por `https`, Apache comprueba el certificado que le presenta el IIS. Si ha caducado o no lleva el nombre al que se conecta Apache, corta la conexión y responde **502 Bad Gateway** (Proxy Error) en toda la aplicación, no solo en los WebSockets. El motivo queda en el registro de errores de Apache.

**Recomendado: confiar en el certificado interno.** Guarda en el servidor de Apache, en formato PEM, el certificado de la entidad interna que firmó el del IIS (o el del propio IIS, si es autofirmado), y añade al `<VirtualHost>`:

```apache
SSLProxyEngine On
SSLProxyVerify require
SSLProxyCACertificateFile "/etc/ssl/certs/ca-interna.pem"
```

- Conéctate al IIS por el nombre que lleva su certificado: en la regla 2 y en `ProxyPass` y `ProxyPassReverse`, cambia `IP_DEL_IIS` por ese nombre (`wss://iis.interno/miapp/…`, `https://iis.interno/miapp`) y haz que resuelva, en el servidor de Apache, a la IP del IIS (DNS interno o `/etc/hosts`). Apache compara con el certificado el nombre de la URL a la que se conecta; con la IP, la comprobación falla.
- Si entre la entidad interna y el certificado del IIS hay una entidad intermedia, incluye también su certificado en el fichero y sube `SSLProxyVerifyDepth` a `2`.
- Si el certificado ha caducado, renuévalo: confiar en él no evita la comprobación de la fecha.

**Alternativa: no comprobar el certificado.**

```apache
SSLProxyEngine On
SSLProxyVerify none
SSLProxyCheckPeerCN off
SSLProxyCheckPeerName off
SSLProxyCheckPeerExpire off
```

!!! warning "Así Apache no comprueba con quién habla"
    Con estas directivas Apache acepta cualquier certificado: no mira quién lo firmó, a qué nombre está ni si ha caducado, así que no sabe si al otro lado está el IIS. Úsalo solo si entre Apache y el IIS hay una red interna de confianza.

Ninguna de estas directivas activa los WebSockets: sigue haciendo falta la regla 2 (con `wss://`) o `upgrade=websocket` en el `ProxyPass`.

| Directiva | Para qué sirve |
|-----------|----------------|
| [`SSLProxyVerify`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxyverify) | `require` exige un certificado válido firmado por una entidad conocida; `none`, el valor por defecto, no lo exige |
| [`SSLProxyCACertificateFile`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxycacertificatefile) | Fichero PEM con los certificados de las entidades en las que Apache confía para los servidores a los que reenvía |
| [`SSLProxyVerifyDepth`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxyverifydepth) | Entidades intermedias que admite. Con `1`, el valor por defecto, el certificado puede ser autofirmado o estar firmado directamente por una entidad del fichero |
| [`SSLProxyCheckPeerName`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxycheckpeername) y [`SSLProxyCheckPeerCN`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxycheckpeercn) | Comparan el nombre de la URL con el del certificado. Activadas por defecto; si no coincide, 502. Desde la 2.4.21, con cualquiera de las dos en `off` no se comprueba el nombre |
| [`SSLProxyCheckPeerExpire`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxycheckpeerexpire) | Comprueba si el certificado ha caducado. Activada por defecto; si ha caducado, 502 |

### nginx

Fuera del bloque `server` (en el contexto `http`):

```nginx
map $http_connection $connection_upgrade {
    "~*Upgrade" $http_connection;
    default     keep-alive;
}
```

Dentro del bloque `server` que publica la aplicación:

```nginx
# Ruta bien escrita: al IIS, con WebSockets
location ^~ /miapp/ {
    proxy_pass         http://IP_DEL_IIS;
    proxy_http_version 1.1;
    proxy_set_header   Upgrade           $http_upgrade;
    proxy_set_header   Connection        $connection_upgrade;
    proxy_set_header   Host              $host;
    proxy_set_header   X-Forwarded-Proto $scheme;
    proxy_set_header   X-Forwarded-For   $proxy_add_x_forwarded_for;
    proxy_read_timeout 3600s;
}

# Otra combinación de mayúsculas, o sin barra final: redirige a la ruta bien escrita
location ~* ^/miapp(?:/(.*))?$ {
    return 301 /miapp/$1$is_args$args;
}
```

Si el IIS va por `https`, pon `proxy_pass https://IP_DEL_IIS;`. nginx no comprueba el certificado del IIS salvo que actives [`proxy_ssl_verify`](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_ssl_verify), así que uno interno o autofirmado no lo para.

Comprueba la sintaxis y recarga: `sudo nginx -t && sudo systemctl reload nginx`.

| Directiva | Para qué sirve |
|-----------|----------------|
| `proxy_http_version 1.1` + `Upgrade` + `Connection` | Sin ellas nginx no reenvía la petición de cambio a WebSocket. Desde nginx 1.29.7 la 1.1 ya es la versión por defecto; dejarla escrita no molesta |
| `proxy_read_timeout 3600s` | nginx cierra la conexión si el IIS no envía nada en 60 segundos (el valor por defecto) |
| `^~` en el primer `location` | Si la ruta bien escrita coincide con él, nginx no mira las expresiones regulares. Sin `^~`, el `location ~*` también la recogería y la redirigiría a sí misma sin fin |
| `location ~*` | Expresión regular **sin distinguir mayúsculas**: recoge `/MIAPP`, `/MiApp/…` y `/miapp` sin barra, y los redirige con un 301 conservando el resto de la ruta y la consulta |

### IIS con ARR

Si el proxy es otro IIS con Application Request Routing (ARR):

- Instala la característica **Protocolo WebSocket** en **los dos IIS**: el del proxy y el de la aplicación ([cómo](#iis-de-la-aplicacion)). Con ella instalada en los dos, ARR deja pasar los WebSockets.
- Las reglas de URL Rewrite que usa ARR no distinguen mayúsculas por defecto (atributo `ignoreCase`), y el IIS tampoco, así que con ARR el segundo problema no suele aparecer. Si aparece, revisa que la regla no tenga `ignoreCase="false"`.
- ARR no añade `X-Forwarded-Proto`: ver [Despliegue tras un proxy inverso](index.md#arr-de-iis).

### FortiWeb, WAF y cortafuegos

Un WAF o un cortafuegos de aplicación puede bloquear la petición de cambio a WebSocket aunque el resto de la aplicación funcione. En la política que protege la ruta de la aplicación:

- **Permite WebSocket** para esa ruta.
- Si la política compara la ruta, haz que **no distinga mayúsculas**, o redirige las otras combinaciones a la ruta bien escrita como en los ejemplos de Apache y nginx.
- Si el equipo tiene un tiempo máximo de sesión o de inactividad, súbelo como en `ProxyTimeout`.

Los nombres de las opciones cambian con cada fabricante y versión: consulta su documentación.

### IIS de la aplicación

El IIS que ejecuta Flexygo necesita la característica **Protocolo WebSocket**. Sin ella fallan los WebSockets también dentro del servidor.

- **Windows Server**: Administrador del servidor → **Agregar roles y características** → **Servidor web (IIS)** → **Servidor web** → **Desarrollo de aplicaciones** → **Protocolo WebSocket**.
- **Windows 10/11**: **Panel de control** → **Programas** → **Activar o desactivar las características de Windows** → **Internet Information Services** → **Servicios World Wide Web** → **Características de desarrollo de aplicaciones** → **Protocolo WebSocket**.

---

## El servidor de Flexygo debe abrir su propia URL pública { #public-url }

Si `FrontendEndpoint` (en el appsettings del Backend) o `BackendEndpoint` (en el del Frontend) tienen la URL pública, la que pasa por el proxy, el propio servidor de Flexygo tiene que poder abrirla:

- El **Backend** usa `FrontendEndpoint` para comprobar que el Frontend responde y averiguar su carpeta, para enviarle los avisos en tiempo real (SignalR) y, si están en máquinas distintas, para leer ficheros del Frontend. También construye con ella los enlaces de los correos de confirmación de cuenta y las direcciones de retorno de los tokens de Google, Office y correo: por eso, si los usuarios entran desde fuera, ahí va la URL pública.
- El **Frontend** usa `BackendEndpoint` para todas sus llamadas a la API del Backend.

Si esas llamadas fallan, lo normal es que, desde el servidor, el nombre no resuelva o la conexión no llegue. Pasa, por ejemplo, cuando el nombre público resuelve a la IP pública y la red no deja volver a entrar por ella desde dentro.

**Síntoma:** desde fuera la aplicación abre, pero no carga datos o no llegan los avisos en tiempo real. En el registro del Backend aparecen mensajes como `Connection error to frontend` o `Frontend is-alive returned HTTP …` con la URL de `FrontendEndpoint`.

**Cómo comprobarlo:** desde el servidor de Flexygo, abre la URL exacta de cada clave. En PowerShell escribe `curl.exe`, porque `curl` a secas es otro comando:

```powershell
curl.exe -kI https://servidor/miapp/
curl.exe -kI https://servidor/miapp/api/backend/
```

- **Cualquier código HTTP**, aunque sea 404: el servidor llega a la URL.
- **`Could not resolve host`**: el servidor no conoce el nombre.
- **Tiempo de espera agotado o `Failed to connect`**: el nombre resuelve, pero la conexión no llega.

`-k` omite la comprobación del certificado: aquí solo se mira si el servidor llega a la URL.

**Solución si no llega:** haz que, en el servidor de Flexygo, el nombre público resuelva a la IP interna del proxy:

- con un registro en el **DNS interno**, o
- con una línea en el fichero **hosts** del servidor (`C:\Windows\System32\drivers\etc\hosts`, editado como administrador):

    ```text
    IP_INTERNA_DEL_PROXY   servidor
    ```

Después vacía la caché de DNS (`ipconfig /flushdns`), repite la comprobación y recicla los grupos de aplicaciones del Backend y del Frontend.

---

## Más información

- [Despliegue tras un proxy inverso](index.md): las cabeceras que debe reenviar cualquier proxy y los proxies de confianza.
- [Requisitos del sistema](../SystemRequirements.md).
- Documentación oficial: [Apache mod_proxy](https://httpd.apache.org/docs/2.4/mod/mod_proxy.html), [Apache mod_ssl](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html), [Apache mod_proxy_wstunnel](https://httpd.apache.org/docs/2.4/mod/mod_proxy_wstunnel.html), [Apache mod_rewrite](https://httpd.apache.org/docs/2.4/rewrite/flags.html), [nginx y WebSocket](https://nginx.org/en/docs/http/websocket.html), [nginx `location`](https://nginx.org/en/docs/http/ngx_http_core_module.html#location), [ASP.NET Core con nginx](https://learn.microsoft.com/aspnet/core/host-and-deploy/linux-nginx), [WebSocket en IIS](https://learn.microsoft.com/iis/configuration/system.webserver/websocket).
