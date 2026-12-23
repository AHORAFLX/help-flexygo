# Instalador: Modo Despliegue

El modo **Despliegue** del instalador de Flexygo permite configurar el entorno para producción o pre-producción.

!!! tip "Docker en producción"
    Para entornos de producción con Docker se recomienda usar la guía de [Docker](../4Docker/index.md) con `docker-compose` manual, que ofrece mayor control sobre la configuración.

---

## 1. Selección de producto

Al abrir el instalador se elige el producto: Flexygo, CRM, SAT… Los que llevan la etiqueta **Próximamente** todavía no se pueden instalar. Con **Personalizado** instalas tu propio producto.

<figure markdown="span">
  ![Primera ventana del instalador, con los productos disponibles](../../docs_assets/images/CoreDeployment/installer/product-selection-es.png)
  <figcaption>La primera ventana: el producto con el que vas a trabajar</figcaption>
</figure>

En **Personalizado**, indica el **Namespace del paquete** y dónde están los paquetes: la dirección de un repositorio NuGet o una carpeta. Si el repositorio pide usuario y contraseña, marca la casilla. Los nombres deben seguir la [convención de nombres de Flexygo](../../2ProductDevelopment/2Template.md#convencion-de-nombres-nuget). Pulsa **Buscar versiones** para continuar.

<figure markdown="span">
  ![Namespace del paquete, repositorio NuGet y Buscar versiones](../../docs_assets/images/CoreDeployment/installer/product-custom-es.png)
  <figcaption>Los datos de un producto personalizado</figcaption>
</figure>

En este vídeo tienes el modo **Personalizado** paso a paso:

<div class="video-wrapper">
  <iframe src="https://www.youtube.com/embed/oiaUIqf9PLc" title="Instala tu propio producto Flexygo desde sus paquetes NuGet" frameborder="0" allowfullscreen></iframe>
</div>

---

## 2. Modo de instalación

En **Despliegue**, elige la **versión** en la lista de arriba a la derecha (sale la última) y después cómo instalarla:

<figure markdown="span">
  ![Despliegue con la versión y las tres formas de instalar](../../docs_assets/images/CoreDeployment/installer/deploy-es.png)
  <figcaption>La versión, arriba a la derecha, y las tres formas de instalar</figcaption>
</figure>

!!! info "Antes de instalar en IIS"
    IIS, el ASP.NET Core Hosting Bundle y SQL Server se instalan desde [Preparar equipo](PrepareEnvironment.md), con el uso **Desp. IIS**.

=== "Básica"

    ## Instalación básica

    Instala Frontend y Backend en el **mismo servidor y sitio de IIS**. Es la opción para casi todos los casos.

    Escribe el **Nombre del proyecto**, elige un **Sitio web** (o crea uno con **+**), el **Directorio virtual** si lo quieres, y el **Directorio físico** donde se copiará la aplicación. Pulsa **Instalar**.

    <figure markdown="span">
      ![Nombre del proyecto, sitio web, directorio virtual y directorio físico](../../docs_assets/images/CoreDeployment/installer/deploy-basic-es.png)
      <figcaption>Los datos de la instalación básica</figcaption>
    </figure>

=== "Avanzada"

    ## Instalación avanzada

    Instala **Frontend y Backend en servidores o sitios distintos**, o solo uno de los dos.

    1. Marca **Frontend**, **Backend** o los dos y pulsa **Configurar**.

        <figure markdown="span">
          ![Frontend y Backend marcados](../../docs_assets/images/CoreDeployment/installer/deploy-advanced-components-es.png)
          <figcaption>Qué se instala en este servidor</figcaption>
        </figure>

    2. Rellena los mismos datos que en la instalación básica para cada uno. La etiqueta junto al título dice cuál estás configurando.

        <figure markdown="span">
          ![Instalación avanzada con la etiqueta Frontend](../../docs_assets/images/CoreDeployment/installer/deploy-advanced-frontend-es.png)
          <figcaption>Los datos del Frontend; los del Backend son iguales</figcaption>
        </figure>

=== "Docker"

    ## Instalación con Docker

    Elige **¿Dónde se va a desplegar?**:

    - **Este equipo (Docker Desktop)**: el instalador levanta los contenedores aquí. Si Docker Desktop no está instalado o está parado, te ofrece instalarlo o iniciarlo.
    - **Otro servidor (Linux o Windows)**: el instalador prepara el `docker-compose.yml` y el `.env`, y te da los comandos para copiarlos y arrancar en el servidor. En este equipo no hace falta Docker.

    En **Base de datos**, elige **En contenedor** o **Externa** (un SQL Server que ya tienes). Con un contenedor, Flexygo se configura solo en el primer arranque: el instalador te pide la contraseña que tendrá el usuario `admin`. Con una externa, la indicas en el asistente al abrir la aplicación.

    <figure markdown="span">
      ![Despliegue con Docker en otro servidor, con el nombre del proyecto, la base de datos y el puerto](../../docs_assets/images/CoreDeployment/installer/docker-remote-es.png)
      <figcaption>Docker en otro servidor. El nombre del servidor es de ejemplo.</figcaption>
    </figure>

    !!! warning "El fichero .env tiene contraseñas"
        No lo compartas ni lo subas a git.

---

## 3. Progreso y finalización

En IIS verás los pasos: configurar el entorno, descargar los archivos, instalar la aplicación y terminar. Al acabar, **Abrir aplicación** te lleva al [asistente de configuración](../2ConfigWizard/Configuration.md).

El instalador deja que la aplicación lea y escriba las secciones de IIS que necesita. Si IIS no se lo permite, te dice qué comando tiene que ejecutar el administrador; también lo tienes en [WebDAV y permisos de IIS](../IisWebDav.md).
