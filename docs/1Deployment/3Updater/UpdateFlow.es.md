# Actualizador de Flexygo

!!! info "Novedad en la versión 10.0"

    En **Gestión de versiones**, puedes consultar las novedades de cada versión y usar **Actualizar** para iniciar un asistente que también permite revertir la aplicación o cambiarla a otra versión. Antes de continuar, el asistente comprueba los requisitos y muestra el progreso paso a paso, con consejos de Flexygo. Al terminar, indica el resultado, el tiempo empleado y la versión de origen. Usa **Mostrar log** para consultar el registro detallado.

    Otros administradores pueden seguir una operación en curso. Cada actualización o eliminación conserva su resultado y su registro. Solo pueden acceder los administradores.

    ![Novedad en la versión 10.0](../../docs_assets/images/UpdateFlow/updater-wizard.png)

El actualizador de Flexygo permite actualizar la versión de la aplicación desplegada sin necesidad de reinstalar desde cero. El proceso coordina Frontend y Backend para validar, descargar y aplicar la nueva versión, realizando los backups y cambios de configuración necesarios de forma automática.

## Flujo de actualización

A continuación se muestra el flujo completo del proceso de actualización de Flexygo:

```mermaid
flowchart TD
    A[Usuario pulsa 'Actualizar versión' en Flexygo] --> B{¿Front y Back en mismo servidor?}
    B -- Sí --> C[Backend actualiza su Updater y el del Frontend]
    B -- No --> D[Backend avisa a Frontend para que actualice su Updater]
    C --> E[Updaters de Frontend y Backend notifica a sus aplicaciones]
    D --> E
    E --> F[Frontend y Backend validan requisitos]
    F --> G{¿Validaciones correctas?}
    G -- No --> H[Mostrar error y detener proceso]
    G -- Sí --> I[Descargar y preparar NuGets de la nueva versión]
    I --> J{Aplicación a actualizar}
    J -- Frontend --> K[Copiar nuevo contenido y personalizaciones]
    J -- Backend --> L[Copiar contenido, personalizaciones, backup BD y aplicar DACPAC]
    K & L --> M[Paso final: Configuración IIS, renombrar app y BD, mergear appsettings]
    M --> N[Aplicación lista en la nueva versión]
```
!!! tip "Resumen"
    Como vemos en el diagrama anterior, el proceso de actualización de Flexygo coordina Frontend y Backend para validar, descargar y preparar la nueva versión, realizar los backups necesarios y finalizar con la actualización de archivos, base de datos y configuración, asegurando así una actualización rápida y segura.

!!! warning "Permisos del Application Pool"
    Si el actualizador no puede sobrescribir archivos durante el proceso de actualización, asegúrate de que el usuario del **Application Pool** de IIS tiene permisos de escritura sobre la carpeta de destino. Sin estos permisos, el proceso de actualización fallará al intentar reemplazar los archivos de la aplicación.

!!! warning "Permisos para detener procesos"
    Además de los permisos de escritura, el usuario del **Application Pool** necesita permisos para **detener procesos** (*kill process*) durante la actualización. Sin estos permisos, el actualizador no podrá detener la aplicación en ejecución antes de reemplazar los archivos binarios.

!!! warning ".NET 10 para actualizar a la 10.1"
    Desde la versión 10.1, Flexygo funciona sobre **.NET 10**. Antes de actualizar desde la 10.0, instala el Hosting Bundle de .NET 10 en los servidores del frontend y del backend: el asistente lo comprueba en sus requisitos y no deja continuar sin él. Ver [Instalar .NET 10 antes de actualizar a la 10.1](Net10Runtime.md).

!!! warning "Documentos e imágenes en la carpeta custom"
    Cada actualización copia **fichero a fichero** la carpeta **custom** de la aplicación. Si los requisitos avisan de que tiene más de 100 ficheros o más de 2 GB, casi siempre es porque guarda los ficheros del gestor documental o del de imágenes. Sácalos con **DocumentPath** e **ImagePath**: ver [Sacar los documentos y las imágenes de la carpeta custom](DocumentsOutsideCustom.md).

## Qué pasa con `web.config` en IIS <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #que-pasa-con-webconfig-en-iis }

El actualizador conserva el `web.config` de la raíz del Frontend y el del Backend por separado. Si ya existe, copia el archivo completo sobre el que trae el paquete. Así se mantienen los ajustes locales de IIS. Si falta en una de las dos aplicaciones, se queda el del paquete.

Para comprobarlo, busca `'web.config' preserved` en el registro de la actualización. Si la nueva versión requiere un cambio en ese archivo, compara las dos versiones y aplica el cambio al archivo que se ha conservado.

## Resolver las diferencias personalizadas <span class="fh-version-tag" title="Disponible desde la versión 10">10.0+</span>

Si habías cambiado valores de la configuración que la versión nueva también trae cambiados, la actualización los deja como **diferencias para revisar** (*Conflictos de actualización*). Se abren con el botón **Conflictos** de la versión instalada en **Gestión de versiones** o, en skin2026, desde la fila de la versión del menú lateral (*n diferencias por revisar*).

- A la izquierda, la lista con filtros **Todos**, **Pendientes** y **Resueltos**, y el progreso de lo resuelto.
- Para cada diferencia, una **vista comparada** (*Personalizado vs Nueva versión*, *Anterior vs Personalizado* o *Anterior vs Nueva versión*) y el valor de la versión anterior como referencia.
- Eliges **Mantener personalizado** (tu valor), **Usar nueva versión** (el de la versión nueva) o un **Valor manual**, que puedes empezar desde el valor anterior, el tuyo o el nuevo. **Todo: personalizado** y **Todo: nueva versión** lo deciden para todas a la vez.
- **Aplicar resoluciones** guarda lo decidido; **Descartar cambios** lo deja como estaba.

Solo los administradores ven y resuelven las diferencias. Desde la 10.1 <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> también se resuelven en instalaciones Docker y Kestrel, donde el resto de acciones de mantenimiento siguen como estaban.

## Refrescar las pantallas de los usuarios <span class="fh-version-tag" title="Disponible desde la versión 10">10.0+</span>

En **Gestión de versiones**, el menú de acciones tiene **Refrescar pantallas**, que obliga a las sesiones conectadas a **recargar su pantalla**; por ejemplo, después de cambiar una configuración que deben ver ya. Eliges **Todos los usuarios** (todas las demás sesiones conectadas) o **Usuarios específicos**, buscándolos en la lista de usuarios conectados. Antes de enviarlo pide confirmación, porque quien tenga cambios sin guardar puede perderlos.

## Programar una actualización <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

Cuando la aplicación ya está en la 10.1 (el paso de la 10.0 a la 10.1 se inicia a mano), en lugar de actualizar al momento puedes dejar la actualización **programada** para una hora sin gente, por ejemplo de madrugada. En **Gestión de versiones**, en la versión a la que quieres ir, el grupo de botones de **Actualizar** tiene **Programar actualización**:

1. Elige **Empieza el**, la fecha y hora de inicio, en la zona horaria que indica debajo. Tiene que ser al menos un minuto después de ahora.
2. **Preparar la versión antes (minutos)**: cuántos minutos antes se descarga y se prepara la versión, para que la actualización tarde menos. Entre 0 y 1440 (un día).
3. Revisa los [elementos retirados](VersionManagement.md#elementos-retirados) si aparecen, marca la casilla y pulsa **Programar**. Confirma la fecha y la versión.

Se programa en instalaciones **IIS**. En Kestrel el botón está desactivado y lo explica al pasar el ratón; Docker se actualiza con sus imágenes.

**Qué pasa al llegar la hora**. Si la descarga anticipada ha fallado, el actualizador puede descargar los paquetes al empezar. Comprueba el estado de la versión, los [prerrequisitos](VersionManagement.md#prerrequisitos) y los ficheros bloqueados.

- Un error bloqueante o diferencias pendientes que impidan actualizar detienen la operación antes del despliegue. Consulta el motivo en el historial.
- Si solo hay avisos o aún quedan ficheros bloqueados después de los reintentos, quien programó la actualización dispone de **10 minutos** para abrirla en Gestión de versiones y hacerse cargo. Si nadie interviene, se cancela ese intento.
- Superadas las comprobaciones, la actualización sigue en segundo plano. Los administradores pueden ver el progreso. En la fase de base de datos se indica qué fase y qué tabla se están procesando.

Mientras tanto:

- Una **banda** en la página de versiones dice cuándo empieza (*La actualización a 10.1.0.4 empieza en 36 minutos*) o que se está preparando (*Preparando 10.1.0.4: la actualización empieza en 5 minutos*). Su botón **Gestionar** abre el estado de la actualización programada, con **Reprogramar** para cambiar la hora y **Cancelar programación** para anularla; al anularla se apaga también su modo mantenimiento.
- Solo puede haber **una** actualización programada. Para actualizar o cambiar de versión a mano, cancélala antes desde su banda.
- Al terminar, el resultado queda en el historial de operaciones y los administradores reciben un aviso en la **campana** y por **correo**.

!!! note "El modo mantenimiento sigue a la actualización"
    El mantenimiento se activa durante la actualización. Quien la inició puede seguir dentro. Los demás usuarios ven un único aviso. Al terminar, incluso si falla, la aplicación sale de ese modo. El cambio puede tardar unos segundos en verse.

En el entorno de desarrollo, **Playground → Version info → Scheduled update** permite previsualizar la banda y el diálogo de gestión con datos de ejemplo.

<figure markdown="span">
  ![Diálogo Programar actualización con la fecha y los minutos de preparación](../../docs_assets/images/VersionManagement/schedule-es.png){ width="520" }
  ![Banda La actualización a la versión empieza en 13 horas, con Gestionar](../../docs_assets/images/VersionManagement/schedule-banner-es.png)
  <figcaption>Programar la actualización y la banda que lo recuerda. Ver también <a href="../VersionManagement/">Gestión de versiones</a></figcaption>
</figure>

## El actualizador se actualiza solo <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

El instalador añade el actualizador si falta. Para consultar su configuración completa hace falta una sesión de administrador o la identidad interna del servicio. Solo el servicio intercambia entre aplicaciones la dirección y las opciones del origen de paquetes.

Al actualizar la configuración, se comprueba la copia y se omite la comparación detallada de las tablas sin cambios de usuario. Las personalizaciones detectadas siguen pasando por la misma revisión.

El actualizador (la carpeta `updater` de cada aplicación) se pone al día solo. No hay que instalarlo ni actualizarlo a mano.

- **Cuándo:** al preparar cada actualización desde el asistente, y cada noche en la tarea **UpdaterWarmup** (sección siguiente).
- **Qué hace:** descarga el último paquete `Flexygo.Updater` del feed del proyecto y sustituye la carpeta `updater` del backend y, si llega a ella, la del frontend. Antes guarda una copia en `.updater` y la repone si la copia falla. Después borra sus paquetes viejos.
- **Frontend en otra máquina:** si el backend no llega a la carpeta del frontend, se lo pide al frontend, y este se actualiza a sí mismo.
- **Al instalar una aplicación:** el actualizador solo se instala si la carpeta `updater` no tiene ninguno.
- **Tiempo de espera:** la autoactualización y la preparación que se delegan al frontend tienen su propio tiempo de espera, en lugar del límite general. Una preparación lenta ya no se corta a medias.
- **Paquetes que faltan:** si el feed no tiene alguno de los paquetes, la preparación no falla: sigue con los demás y el log lo dice.

Los permisos del **Application Pool** de arriba valen también aquí: si no puede escribir en la carpeta `updater`, la autoactualización falla.

Antes de confirmar una actualización, revisa los [elementos retirados](VersionManagement.md#elementos-retirados).

## La versión siguiente, preparada cada noche <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

La tarea del sistema **UpdaterWarmup** (grupo *System*, activa de fábrica) se ejecuta **cada noche a la 1:00**. Pide al actualizador que descargue y prepare la última versión disponible del feed del proyecto y que borre los paquetes de versiones anteriores, así la siguiente actualización no espera a las descargas.

- Antes, **renueva el propio actualizador**: el actualizador se actualiza a sí mismo en el Frontend y en el Backend y quita sus paquetes viejos, de modo que la actualización siguiente no tiene que bajarlo.
- No hace nada mientras hay una actualización en marcha, ni en instalaciones que no estén en IIS (Docker y Kestrel se actualizan con sus imágenes o a mano).
- Su **log** dice qué paquetes preparó, o por qué no hizo nada. Una ejecución con error queda en el log de tareas como **error**, con su mensaje.
- Si no la quieres, desactívala en la lista de tareas programadas (*Jobs*), como cualquier otra.

---

Para actualizar aplicaciones dockerizadas, consulta [Actualización en contenedores Docker](DockerUpdate.md).
