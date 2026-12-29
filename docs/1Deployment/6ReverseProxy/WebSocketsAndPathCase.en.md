# WebSockets and path case behind a reverse proxy

When there is a reverse proxy in front of IIS (Apache, nginx, another IIS with ARR, a FortiWeb or another WAF), two problems show up that cannot be seen from the server itself:

1. **WebSockets fail from outside** and work inside the server.
2. **The path with different letter case returns 404**: `/MYAPP` fails and `/myapp` works.

Both are fixed **in the proxy**, not in Flexygo. This page explains how to recognise them, how to check them and what to configure in each proxy.

!!! warning "Proxy requirement"
    If there is a reverse proxy in front of Flexygo, it **must let WebSockets through** and **must not be case-sensitive on the application path**. It must also forward the headers explained in [Deployment behind a reverse proxy](index.md).

---

## Symptoms

### WebSockets fail from outside

- From outside, the browser console shows an error such as `WebSocket connection to 'wss://…/myapp/hubs/generic?id=…' failed` (or on `/_blazor`).
- Inside the server, browsing through `localhost` or the IIS address, the error does not appear.

Flexygo uses WebSockets (SignalR) on `/hubs/generic` and `/_blazor`. When they cannot be opened, SignalR tries other, slower transports, and whatever depends on them works worse or does not work.

### The path with different letter case returns 404

- `https://server/myapp` works and `https://server/MYAPP` or `https://server/MyApp` returns **404**.
- Inside the server, against IIS, both work.

**Why it happens:** IIS is not case-sensitive on the path, but Apache and nginx are. The proxy rule only recognises the path exactly as it is written in its configuration; with different letter case it does not recognise it, the request never reaches IIS and the 404 comes from the proxy itself.

---

### The page opens over HTTPS but loses its connection <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> { #reconnect-101 }

When the browser loses its connection, Flexygo loads the reconnect module from the application path. This preserves public HTTPS even if the internal hop uses HTTP. If the notice fails to appear, open the browser’s Network tab and check that `js/blazor/components/reconnectmodal.js` loads under the same public application path. Then check the WebSocket connection.

## How to check it

### Which proxy is in front

Look at the response headers from outside, in the browser developer tools (++f12++ → **Network** → the first request → **Response headers**) or with `curl`:

```bash
curl -I https://server/myapp/
```

A common hint is a response with `Server: Apache` together with `X-Powered-By: ASP.NET`: the response comes from IIS and goes through an Apache. Some proxies do not announce themselves; if no `Server` header says so, ask whoever runs the network.

### Whether WebSockets get through

1. Open the application **from outside**.
2. Open the developer tools (++f12++) → **Network**, filter by **WS** (in recent versions of Chrome, **Socket**) and reload the page.
3. Select the request to `hubs/generic` or `_blazor` and look at its status:
    - **101 Switching Protocols**: the WebSocket is open. The proxy lets it through.
    - **Any other code** (400, 404, 502, 503) or a failed request: the proxy does not let the WebSocket through.

Repeat the test inside the server, against IIS. If it returns 101 inside and not from outside, the problem is the proxy. If it does not return 101 inside either, the **WebSocket Protocol** feature is missing on the application's IIS ([see below](#application-iis)).

### Whether the path is case-sensitive

```bash
curl -I https://server/myapp/
curl -I https://server/MYAPP/
```

If the first one answers and the second returns 404 (usually with the proxy's `Server` header), the proxy is case-sensitive.

---

## Configuration

In the examples, `/myapp` is the application path in IIS and `IIS_ADDRESS` is the IIS address as the proxy sees it. Replace them with yours and write the path with the same letter case as the IIS application.

### Apache

**1. Enable the modules.** On Debian and Ubuntu:

```bash
sudo a2enmod proxy proxy_http proxy_wstunnel rewrite headers
sudo systemctl reload apache2
```

On other distributions they are loaded with `LoadModule` (on Red Hat and derivatives, in `/etc/httpd/conf.modules.d/`). If IIS uses `https`, also enable `ssl`.

**2. Configure the site.** Inside the `<VirtualHost>` that publishes the application:

```apache
ProxyPreserveHost On
ProxyTimeout 3600
RequestHeader set X-Forwarded-Proto "https"

RewriteEngine On

# 1. Different letter case: redirect to the correctly written path
RewriteCond %{REQUEST_URI} !^/myapp(/|$)
RewriteRule ^/myapp(/.*)?$ /myapp$1 [NC,R=301,L]

# 2. WebSockets to IIS
RewriteCond %{HTTP:Upgrade} =websocket [NC]
RewriteCond %{HTTP:Connection} upgrade [NC]
RewriteRule ^/myapp/(.*) ws://IIS_ADDRESS/myapp/$1 [P,L,NC]

# 3. Every other request
ProxyPass        /myapp http://IIS_ADDRESS/myapp
ProxyPassReverse /myapp http://IIS_ADDRESS/myapp
```

Reload Apache (`sudo systemctl reload apache2`) and repeat the [checks](#how-to-check-it).

| Directive | What it is for |
|-----------|----------------|
| `ProxyPreserveHost On` | Passes IIS the name the user came in with, not the address in `ProxyPass` |
| `ProxyTimeout 3600` | Seconds the proxy waits for IIS. A short value cuts long processes and reports |
| `RequestHeader set X-Forwarded-Proto "https"` | Only if Apache terminates TLS. Without it, the application falls into a [redirect loop](index.md) |
| Rule 1 | The condition, without `[NC]`, leaves the correctly written path out; the rule, with `[NC]`, catches any other combination and redirects it with a 301, keeping the rest of the URL and the query string |
| Rule 2 | Requests with `Upgrade: websocket` are sent to IIS as WebSocket (`ws://`) |

!!! tip "If IIS uses https"
    Use `wss://` in rule 2 and `https://` in `ProxyPass` and `ProxyPassReverse`, and add `SSLProxyEngine On` to the `<VirtualHost>`. If Apache does not trust the IIS certificate, see [below](#iis-certificate).

!!! info "Apache 2.4.47 or later"
    Since 2.4.47, `mod_proxy_http` can handle WebSockets itself. Instead of rule 2 it is enough to add `upgrade=websocket` to `ProxyPass`, and `proxy_wstunnel` is no longer needed:

    ```apache
    ProxyPass        /myapp http://IIS_ADDRESS/myapp upgrade=websocket
    ProxyPassReverse /myapp http://IIS_ADDRESS/myapp
    ```

    The version is shown by `apache2 -v` (or `httpd -v`).

#### If the IIS certificate is internal, self-signed, expired or for another name { #iis-certificate }

With IIS on `https`, Apache checks the certificate IIS presents. If it has expired or does not carry the name Apache connects to, Apache drops the connection and returns **502 Bad Gateway** (Proxy Error) for the whole application, not only for WebSockets. The reason is written to the Apache error log.

**Recommended: trust the internal certificate.** Save on the Apache server, in PEM format, the certificate of the internal authority that signed the IIS one (or the IIS certificate itself, if it is self-signed), and add to the `<VirtualHost>`:

```apache
SSLProxyEngine On
SSLProxyVerify require
SSLProxyCACertificateFile "/etc/ssl/certs/internal-ca.pem"
```

- Connect to IIS by the name its certificate carries: in rule 2 and in `ProxyPass` and `ProxyPassReverse`, replace `IIS_ADDRESS` with that name (`wss://iis.internal/myapp/…`, `https://iis.internal/myapp`) and make it resolve, on the Apache server, to the IIS address (internal DNS or `/etc/hosts`). Apache compares the name in the URL it connects to with the certificate; with the IP address, the check fails.
- If there is an intermediate authority between the internal one and the IIS certificate, add its certificate to the file as well and raise `SSLProxyVerifyDepth` to `2`.
- If the certificate has expired, renew it: trusting it does not skip the date check.

**Alternative: do not check the certificate.**

```apache
SSLProxyEngine On
SSLProxyVerify none
SSLProxyCheckPeerCN off
SSLProxyCheckPeerName off
SSLProxyCheckPeerExpire off
```

!!! warning "Apache no longer checks who it is talking to"
    With these directives Apache accepts any certificate: it does not look at who signed it, which name it is for or whether it has expired, so it cannot tell whether IIS is on the other side. Use it only if there is a trusted internal network between Apache and IIS.

None of these directives enables WebSockets: rule 2 (with `wss://`) or `upgrade=websocket` on `ProxyPass` is still needed.

| Directive | What it is for |
|-----------|----------------|
| [`SSLProxyVerify`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxyverify) | `require` demands a valid certificate signed by a known authority; `none`, the default, does not |
| [`SSLProxyCACertificateFile`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxycacertificatefile) | PEM file with the certificates of the authorities Apache trusts for the servers it forwards to |
| [`SSLProxyVerifyDepth`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxyverifydepth) | Intermediate authorities allowed. With `1`, the default, the certificate can be self-signed or signed directly by an authority in the file |
| [`SSLProxyCheckPeerName`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxycheckpeername) and [`SSLProxyCheckPeerCN`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxycheckpeercn) | Compare the name in the URL with the certificate. On by default; if it does not match, 502. Since 2.4.21, with either of them `off` the name is not checked |
| [`SSLProxyCheckPeerExpire`](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslproxycheckpeerexpire) | Checks whether the certificate has expired. On by default; if it has, 502 |

### nginx

Outside the `server` block (in the `http` context):

```nginx
map $http_connection $connection_upgrade {
    "~*Upgrade" $http_connection;
    default     keep-alive;
}
```

Inside the `server` block that publishes the application:

```nginx
# Correctly written path: to IIS, with WebSockets
location ^~ /myapp/ {
    proxy_pass         http://IIS_ADDRESS;
    proxy_http_version 1.1;
    proxy_set_header   Upgrade           $http_upgrade;
    proxy_set_header   Connection        $connection_upgrade;
    proxy_set_header   Host              $host;
    proxy_set_header   X-Forwarded-Proto $scheme;
    proxy_set_header   X-Forwarded-For   $proxy_add_x_forwarded_for;
    proxy_read_timeout 3600s;
}

# Different letter case, or no trailing slash: redirect to the correctly written path
location ~* ^/myapp(?:/(.*))?$ {
    return 301 /myapp/$1$is_args$args;
}
```

If IIS is on `https`, use `proxy_pass https://IIS_ADDRESS;`. nginx does not check the IIS certificate unless you turn on [`proxy_ssl_verify`](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_ssl_verify), so an internal or self-signed one does not stop it.

Check the syntax and reload: `sudo nginx -t && sudo systemctl reload nginx`.

| Directive | What it is for |
|-----------|----------------|
| `proxy_http_version 1.1` + `Upgrade` + `Connection` | Without them nginx does not forward the request to switch to WebSocket. Since nginx 1.29.7, 1.1 is already the default version; leaving it written does no harm |
| `proxy_read_timeout 3600s` | nginx closes the connection if IIS sends nothing for 60 seconds (the default) |
| `^~` on the first `location` | If the correctly written path matches it, nginx does not look at the regular expressions. Without `^~`, the `location ~*` would also catch it and redirect it to itself forever |
| `location ~*` | **Case-insensitive** regular expression: catches `/MYAPP`, `/MyApp/…` and `/myapp` without a trailing slash, and redirects them with a 301 keeping the rest of the path and the query string |

### IIS with ARR

If the proxy is another IIS with Application Request Routing (ARR):

- Install the **WebSocket Protocol** feature on **both IIS**: the proxy's and the application's ([how](#application-iis)). With it installed on both, ARR lets WebSockets through.
- The URL Rewrite rules ARR uses are not case-sensitive by default (`ignoreCase` attribute), and neither is IIS, so with ARR the second problem does not usually appear. If it does, check that the rule does not have `ignoreCase="false"`.
- ARR does not add `X-Forwarded-Proto`: see [Deployment behind a reverse proxy](index.md#iis-arr).

### FortiWeb, WAF and firewalls

A WAF or an application firewall can block the request to switch to WebSocket even though the rest of the application works. In the policy that protects the application path:

- **Allow WebSocket** for that path.
- If the policy compares the path, make it **case-insensitive**, or redirect the other combinations to the correctly written path as in the Apache and nginx examples.
- If the device has a maximum session or idle time, raise it as with `ProxyTimeout`.

Option names change with each vendor and version: check their documentation.

### Application IIS

The IIS that runs Flexygo needs the **WebSocket Protocol** feature. Without it, WebSockets fail inside the server too.

- **Windows Server**: Server Manager → **Add Roles and Features** → **Web Server (IIS)** → **Web Server** → **Application Development** → **WebSocket Protocol**.
- **Windows 10/11**: **Control Panel** → **Programs** → **Turn Windows features on or off** → **Internet Information Services** → **World Wide Web Services** → **Application Development Features** → **WebSocket Protocol**.

---

## The Flexygo server must open its own public URL { #public-url }

If `FrontendEndpoint` (in the Backend appsettings) or `BackendEndpoint` (in the Frontend one) holds the public URL, the one that goes through the proxy, the Flexygo server itself must be able to open it:

- The **Backend** uses `FrontendEndpoint` to check that the Frontend answers and find out its folder, to send it real-time notifications (SignalR) and, if they are on different machines, to read files from the Frontend. It also builds with it the links in account confirmation emails and the return addresses of the Google, Office and mail tokens: that is why, if users come in from outside, the public URL goes there.
- The **Frontend** uses `BackendEndpoint` for all its calls to the Backend API.

If those calls fail, it is usually because, from the server, the name does not resolve or the connection does not get through. It happens, for example, when the public name resolves to the public IP address and the network does not let traffic come back in through it from inside.

**Symptom:** from outside the application opens, but it does not load data or real-time notifications do not arrive. The Backend log shows messages such as `Connection error to frontend` or `Frontend is-alive returned HTTP …` with the `FrontendEndpoint` URL.

**How to check it:** from the Flexygo server, open the exact URL of each key. In PowerShell type `curl.exe`, because plain `curl` is a different command:

```powershell
curl.exe -kI https://server/myapp/
curl.exe -kI https://server/myapp/api/backend/
```

- **Any HTTP status code**, even 404: the server reaches the URL.
- **`Could not resolve host`**: the server does not know the name.
- **Timeout or `Failed to connect`**: the name resolves, but the connection does not get through.

`-k` skips the certificate check: here you only want to know whether the server reaches the URL.

**Solution if it does not get through:** make the public name resolve, on the Flexygo server, to the internal address of the proxy:

- with a record in the **internal DNS**, or
- with a line in the server's **hosts** file (`C:\Windows\System32\drivers\etc\hosts`, edited as administrator):

    ```text
    PROXY_INTERNAL_ADDRESS   server
    ```

Then flush the DNS cache (`ipconfig /flushdns`), repeat the check and recycle the Backend and Frontend application pools.

---

## More information

- [Deployment behind a reverse proxy](index.md): the headers any proxy must forward and the trusted proxies.
- [System requirements](../SystemRequirements.md).
- Official documentation: [Apache mod_proxy](https://httpd.apache.org/docs/2.4/mod/mod_proxy.html), [Apache mod_ssl](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html), [Apache mod_proxy_wstunnel](https://httpd.apache.org/docs/2.4/mod/mod_proxy_wstunnel.html), [Apache mod_rewrite](https://httpd.apache.org/docs/2.4/rewrite/flags.html), [nginx and WebSocket](https://nginx.org/en/docs/http/websocket.html), [nginx `location`](https://nginx.org/en/docs/http/ngx_http_core_module.html#location), [ASP.NET Core with nginx](https://learn.microsoft.com/aspnet/core/host-and-deploy/linux-nginx), [WebSocket in IIS](https://learn.microsoft.com/iis/configuration/system.webserver/websocket).
