# Guía de actualización en contenedores (modo mantenimiento)

## 1) Prerrequisitos

- **Tabla `Settings`** (en la BD de configuración) con:
    - `AutoUpdateURL` — URL del feed NuGet (ej.: https://nuget.ahorabh.com/v3/index.json).
    - `AutoUpdatePackageNamespace` — Namespace del producto que identifica todos los nugets. (ej.: de `CRMCORE.Conf.Database` sería **CRMCORE**).
    - `AutoUpdateBeta` — `true` o `false`. Con `true` **solo** se ofrecen versiones beta; para la última estable, `false`.
- **Tabla `DbConnectionStrings`** (en la BD de configuración) con:
    - `ConnStringId` (ej.: `ConfConnectionString` / `DataConnectionString`)
    - `PackageDbName` **sin** el prefijo `ProductName` **ni** el sufijo `Database`, solo la parte intermedia (ej.: `Conf`) el resto se concatena con el setting `AutoUpdatePackageNamespace` y .Database.
    - `Active = 1` y `UpdateDataModel = 1` para las conexiones que se deben actualizar.

- **Docker Compose**:
    - En **backend**:
        - En caso de usar un repositorio nuget con credenciales usar las variables `NUGET_USER` y `NUGET_PASSWORD`. 
        - Variable `FLEXYGO_PACKAGES_ROOT` apuntando a la **misma ruta** creada en el Dockerfile del backend (p. ej. `/var/lib/flexygo/packages`).
        - **Healthcheck** para que el frontend espere a que el backend esté listo:
            - El contenedor del backend debe tener `curl` instalado.
            - La ruta de health debe existir y devolver 200 (ver ejemplo en el punto 2).
    - En **frontend**: 
        - Variable `MAINT_TOKEN` (el token que pedirá para la actualización).
        - **depends_on** del frontend sobre el backend con `condition: service_healthy`.

> Nota: crea la carpeta de paquetes en el **Dockerfile** del backend, con permisos de escritura para el usuario que ejecuta la app:
>
> ```dockerfile
> RUN mkdir -p /var/lib/flexygo/packages \
>  && chown -R 1000:1000 /var/lib/flexygo
> ```
>
> Si usas healthcheck con `curl`, instálalo:
>
> ```dockerfile
> RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*
> ```
---

## 2) Ejemplo `docker-compose.yml`

```yaml
services:
  flx-frontend:
    image: flexygo/flexygo-frontend:${FLEXYGO_TAG}
    restart: unless-stopped
    environment:
      - ASPNETCORE_ENVIRONMENT=Production
      - MAINT_TOKEN=${MAINT_TOKEN}
    secrets:
      - flexygo_config_key
    ports:
      - "${FRONTEND_PORT}:8080"
    volumes:
      - flx-front-conf:/app/conf
      - flx-front-custom:/app/custom
    networks:
      - flx-front-network
    depends_on:
      flx-backend:
        condition: service_healthy

  flx-backend:
    image: flexygo/flexygo-backend:${FLEXYGO_TAG}
    restart: unless-stopped
    environment:
      - ASPNETCORE_ENVIRONMENT=Production
      - FLEXYGO_PACKAGES_ROOT=/var/lib/flexygo/packages
    secrets:
      - flexygo_config_key
    volumes:
      - flx-back-conf:/app/conf
      - flx-back-custom:/app/custom
    networks:
      - flx-front-network
      - flx-back-network
    healthcheck:
      test: ["CMD-SHELL", "curl -fsS http://flx-backend:8080/api/backend/Sys/ApplicationStatus || exit 1"]
      interval: 10s
      timeout: 3s
      retries: 10
      start_period: 3s
networks:
  flx-front-network:
    driver: bridge
  flx-back-network:
    driver: bridge
volumes:
    flx-front-conf:
    flx-front-custom:
    flx-back-conf:
    flx-back-custom:
secrets:
  flexygo_config_key:
    file: ./flexygo_config_key.txt
```

Los valores con `${…}` (`FLEXYGO_TAG`, la versión de las imágenes; `MAINT_TOKEN`; `FRONTEND_PORT`…) se escriben en un fichero `.env` junto al `docker-compose.yml`: ver [el `.env`](../4Docker/index.md#paso-2-crea-el-env).

Con `ASPNETCORE_ENVIRONMENT=Production` los contenedores guardan cifradas las contraseñas y claves de sus `appsettings`. El secreto `flexygo_config_key` les da la llave: crea el fichero `flexygo_config_key.txt` **antes del primer `docker compose up`** (`openssl rand -base64 32 > flexygo_config_key.txt`) y guárdalo a salvo. Los detalles están en [Cifrado de los appsettings](../2ConfigWizard/EncryptedSettings.md#8-docker).

---

## 3) Comportamiento al levantar nueva versión

- Conserva tu `docker-compose.yml`: el de arriba es para una instalación nueva. Comprueba solo que el frontend tiene la variable `MAINT_TOKEN`. Si la instalación ya funciona sin el secreto `flexygo_config_key`, no lo añadas ahora.
- Cambia la versión de las imágenes (el número, por ejemplo `10.1.0.4`) por la nueva en el `docker-compose.yml`, o en la variable `FLEXYGO_TAG` del `.env` si la usas. Descárgalas con `docker compose pull` y lanza `docker compose up -d`.
- Si la **versión de la app** > **versión de BD**, el **frontend entra en modo mantenimiento** automáticamente. Los usuarios ven la **página de mantenimiento** (la misma que en IIS, en el verde corporativo y con sus personalizaciones si las tiene), que avisa de que **se recarga sola** al terminar.

---

## 4) Proceso de actualización

1. Accede a **`/maintenance/update`**. La pantalla **Actualización disponible** dice que la aplicación ya está en la versión nueva y la base de datos aún no.
2. Escribe el **Token de mantenimiento**, el valor de **`MAINT_TOKEN`** del *compose* del frontend, y pulsa **Actualizar**.

    <figure markdown="span">
      ![Actualización disponible, con el token de mantenimiento y las versiones de la base de datos y de la aplicación](../../docs_assets/images/VersionManagement/docker-update-es.png)
      <figcaption>La base de datos sigue en la 10.0 y la aplicación ya es la 10.1. La captura es de una versión previa.</figcaption>
    </figure>

3. La actualización avanza en **cinco pasos**, con el mismo aspecto que el asistente de actualización de IIS. No cierres la ventana:

    | Paso | Qué hace |
    |---|---|
    | **Copia de seguridad** | Copia de seguridad de las bases de configuración y de datos antes de tocar nada |
    | **Copia de trabajo** | Restaura las bases con otro nombre: la que está en uso no se toca |
    | **Actualización del esquema (DACPAC)** | Aplica la versión nueva a esa copia |
    | **Diferencias personalizadas** | Compara tu configuración con la de la versión nueva |
    | **Intercambio de bases** | La copia actualizada pasa a ser la base en uso |

    Se actualizan las conexiones de `DbConnectionStrings` con `Active = 1` y `UpdateDataModel = 1`, con el paquete **NuGet** que se descarga en `FLEXYGO_PACKAGES_ROOT`. **Mostrar log** enseña el registro mientras corre.

    <figure markdown="span">
      ![Los cinco pasos, con los tres primeros terminados](../../docs_assets/images/VersionManagement/docker-steps-es.png){ width="280" }
      <figcaption>Los cinco pasos, con el cuarto en marcha</figcaption>
    </figure>

4. Al terminar, la pantalla **Actualización completada** dice cuánto tardó, de qué versión venías, cuántas **diferencias por revisar** quedan y cuántas se resolvieron solas. Si no queda ninguna, pulsa **Entendido** y entra. Si hay alguna (campos que cambiaste y que esta versión también cambia), **hasta que las revises tienen el valor de la versión nueva**. **Revisar diferencias** abre la página de versiones en el resolutor, pasando por el login de administrador si no hay sesión; **Más tarde** lo deja para otro momento. También se abren desde la fila de la versión del menú lateral de skin2026. Ver [Resolver las diferencias personalizadas](UpdateFlow.md).

    <figure markdown="span">
      ![Actualización completada: duración, versión anterior y ninguna diferencia por revisar](../../docs_assets/images/VersionManagement/docker-result-es.png)
      <figcaption>El resultado, sin diferencias por revisar</figcaption>
    </figure>

5. Se **desactiva** el modo mantenimiento.

Si un paso falla, **se deshace todo**: las bases quedan como estaban y Flexygo sigue en la versión anterior. La pantalla dice qué paso falló, y el detalle está en **Mostrar log**, en los detalles del error y en el log del servidor. Cuando lo corrijas, vuelve a lanzar la actualización desde la página de mantenimiento.

### La página de versiones en Docker <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

En Docker, la página de versiones **explica cómo actualizar con las imágenes** y ya no ofrece actualizar, cambiar de versión ni borrar, que en un contenedor no tienen sentido. Las notas de cada versión y la resolución de las diferencias personalizadas siguen funcionando.

---

## 5) Checklist de diagnóstico rápido

#### DbConnectionStrings
- `PackageDbName` correcto: solo la parte intermedia, sin el namespace ni `.Database` (ej.: `Conf`)
- `Active = 1` y `UpdateDataModel = 1`

### Settings
- `AutoUpdateURL` válido y accesible desde los contenedores
- `AutoUpdateNugetUser` / `AutoUpdateNugetPassword` definidos si el feed requiere credenciales
- `AutoUpdateBeta` en `false` para las versiones estables, o en `true` si quieres las beta

#### FLEXYGO_PACKAGES_ROOT
- Existe y es **escribible** en el contenedor backend  

#### MAINT_TOKEN
- Definido en el **frontend** y coincide con el introducido en **`/maintenance/update`**
