# Gestión de versiones <span class="fh-version-tag" title="Disponible desde la versión 10">10.0+</span>

!!! info "Novedad en la versión 10.1"

    En las instalaciones con IIS que ya están en la 10.1, puedes programar una actualización para que se ejecute a la hora que elijas. La versión se prepara antes. Puedes cambiar la hora o cancelar la actualización desde el aviso de la parte superior de la pantalla. También puedes consultar una vista previa en Playground.

    Cuando llega la hora, se activa el modo mantenimiento y la actualización se ejecuta automáticamente. Durante el mantenimiento se muestra un único aviso y puede acceder el administrador que inició la actualización. Al terminar, la aplicación vuelve a estar disponible. Si algo impide la actualización, esta se detiene y se avisa a los administradores en la campana y por correo.

**Gestión de versiones** es la ventana desde la que los administradores mantienen al día la instalación: ven qué versión tienen y cuáles hay, actualizan, vuelven a una versión anterior, borran las que ya no hacen falta, programan una actualización y leen las notas de versión. Su menú **Más acciones** lleva al modo mantenimiento, a refrescar las pantallas de los usuarios, al historial de operaciones y a los ajustes del actualizador.

Se abre desde la **fila de la versión**, al pie del menú lateral de la skin 2026, o con la dirección `/version-info` de la aplicación. Solo pueden usarla los administradores.

<figure markdown="span">
  ![La ventana Gestión de versiones con la versión instalada y una nueva disponible](../../docs_assets/images/VersionManagement/overview-es.png)
  <figcaption>Una versión nueva disponible (<i>Nueva</i>) y la instalada (<i>Actual</i>)</figcaption>
</figure>

!!! info "Cómo se actualiza por dentro"
    Esta página cuenta qué se puede hacer en la ventana. Qué hace el actualizador en cada paso, los permisos que necesita en IIS y cómo resolver las diferencias de configuración están en [Actualizador de Flexygo](UpdateFlow.md). En Docker, la ventana avisa de que la instalación se actualiza con sus imágenes: ver [Actualización en contenedores Docker](DockerUpdate.md).

| Quieres… | Ve a |
|---|---|
| Actualizar ahora | [Actualizar a una versión nueva](#2-actualizar-a-una-version-nueva) |
| Dejar una actualización para la noche | [Programar una actualización](#programar) |
| Cerrar la aplicación a una hora para trabajar en ella | [Modo mantenimiento](#mantenimiento) |
| Cambiar lo que leen los usuarios mientras está cerrada | [La pantalla que ven los usuarios](#pantalla-usuarios) |
| Ver qué se actualizó, quién lo hizo y cuánto tardó | [Historial de operaciones](#historial) |

---

## 1. Las versiones

Cada versión es una tarjeta, con una etiqueta que dice en qué estado está y los botones de lo que se puede hacer con ella:

| Etiqueta | Qué es | Botones |
|---|---|---|
| **Nueva** | Una versión publicada que todavía no has instalado. Debajo dice cuándo se comprobó por última vez. | **Actualizar** y **Programar actualización** |
| **Actual** | La versión instalada, la que está funcionando. | **Tests** (las pruebas de diagnóstico de la instalación) y, si la última actualización dejó diferencias de configuración, **Conflictos** |
| **Descarga** | Una versión que tuviste instalada y que se guarda para poder volver a ella. | **Cambiar** y **Eliminar** |

El botón **Actualizar** de arriba vuelve a preguntar al repositorio de paquetes si hay versiones nuevas. Si solo te ofrece versiones beta, mira el ajuste [AutoUpdateBeta](#ajustes). Si un botón está desactivado, al pasar el ratón por encima dice por qué; por ejemplo, mientras hay una operación en curso o una actualización programada.

---

## 2. Actualizar a una versión nueva

!!! warning "La 1.0, la 1.1 y la 1.2 no se pueden actualizar desde aquí"
    Al pulsar **Actualizar** sale **Unknown Error** o **Update failed**, y la aplicación se queda como estaba. Se pasa a la versión actual [reinstalando sobre tu base de datos](UpgradeNotes.md#reinstalar-1x).

1. En la versión **Nueva**, pulsa **Actualizar**. Si se avisa de [funciones retiradas](#elementos-retirados), revísalas antes de seguir.
2. El asistente comprueba primero que el actualizador está al día, que se cumplen los [prerrequisitos](#prerrequisitos) y que no hay **ficheros bloqueados**. Si algo falla, lo dice y no sigue; si los requisitos solo dan **avisos**, puedes **Continuar**. Si uno de ellos es el de la **carpeta custom**, ver [Sacar los documentos y las imágenes de la carpeta custom](DocumentsOutsideCustom.md).
3. Después enseña el **progreso** por pasos: preparación del entorno, actualización del esquema de la base de datos (DACPAC), despliegue de la nueva versión, verificación e intercambio de versión. Mientras tanto, a la derecha, salen consejos de Flexygo. **Mostrar log** enseña el registro detallado, con filtros por nivel y por frontend y backend.
4. Al final, la aplicación se reinicia con la versión nueva. La pantalla **Cambiando de versión** espera sola a que vuelva y se reconecta; no tienes que hacer nada.
5. El resultado dice cuánto tardó, de qué versión venías y a qué hora terminó.

<figure markdown="span">
  ![El asistente de actualización con los pasos del progreso](../../docs_assets/images/VersionManagement/update-progress-es.png)
  <figcaption>El progreso de la actualización, paso a paso</figcaption>
</figure>

<figure markdown="span">
  ![El asistente de actualización con Mostrar log activado, los pasos arriba y el registro filtrable debajo](../../docs_assets/images/VersionManagement/update-log-es.png)
  <figcaption>Con <b>Mostrar log</b>, los pasos pasan arriba y debajo sale el registro, con filtros y buscador</figcaption>
</figure>

<figure markdown="span">
  ![Pantalla Cambiando de versión mientras se activa la nueva](../../docs_assets/images/VersionManagement/update-switching-es.png)
  ![Resultado Actualización completada con la duración y la versión anterior](../../docs_assets/images/VersionManagement/update-result-es.png)
  <figcaption>El cambio a la versión nueva y el resultado</figcaption>
</figure>

Una actualización tarda unos minutos: en nuestras pruebas, entre cuatro y nueve. En un servidor lento o muy cargado puede pasar de quince. Mientras dura:

- La aplicación está en **modo mantenimiento**: tú puedes seguir dentro y los demás usuarios ven la página de mantenimiento.
- Las tarjetas se quedan tapadas con el aviso **Actualización a … en curso**, y no se puede hacer otra operación hasta que termine. Otro administrador que abra la ventana ve quién la lanzó y puede seguirla con **Ver**, pero no tomar decisiones por ti.
- Si algo falla, el actualizador deja la instalación como estaba y el resultado dice en qué paso falló, con sus detalles técnicos.

La versión de la que venías se queda como **Descarga**, por si quieres volver a ella.

### Qué esperas son normales { #esperas }

| Qué ves | Qué hacer |
|---|---|
| Un paso lleva varios minutos sin cambiar | Es normal, sobre todo con la base de datos. Activa **Mostrar log**: si no avisa de que se ha perdido la señal, está trabajando. Espera |
| El frontend ha terminado y el backend no, o al revés | Espera. Cada lado va a su ritmo y uno puede tardar diez minutos más que el otro, sobre todo con dos servidores |
| Se ha recargado la página o has perdido la ventana | Vuelve a **Gestión de versiones**. La actualización sigue en el servidor y puedes seguirla desde ahí |
| La web no abre, o da un error **503**, justo después de **Cambiando de versión** | La aplicación está arrancando. Espera un par de minutos y recarga con **F5** |

**Preocúpate si el log dice «Sin señal del updater» y no se quita.** Significa que el actualizador ha dejado de contestar. Si no vuelve en diez minutos, Flexygo da la actualización por fallida. Hasta entonces, no reinicies el servidor ni el IIS: cortarías el trabajo a medias.

Si sale **La actualización ha fallado**, debajo dice qué versión sigue funcionando. Abre **Detalles técnicos**, corrige la causa y pulsa **Reintentar**.

### La web no responde después de actualizar { #no-responde }

Si a los cinco minutos sigue sin abrir, incluso con **F5**, mira qué error da:

| Qué sale | Qué hacer |
|---|---|
| **500.31** | Falta .NET 10 en ese servidor. [Instálalo](Net10Runtime.md) y reinicia IIS |
| **500.30** | La aplicación falla al arrancar. El motivo está en el **Visor de eventos**, en **Registros de Windows → Aplicación** |
| **503** que no se va | En IIS, abre **Grupos de aplicaciones** y comprueba que están iniciados los de la versión nueva: llevan su número en el nombre. Si se vuelven a parar, mira el motivo en el Visor de eventos |
| La aplicación abre, pero sin datos | El frontend no llega al backend. [Comprueba la conexión](../../4Troubleshooting/1Deployment.md#el-frontend-no-conecta-con-el-backend) |

Si el frontend y el backend están en dos servidores, míralo en los dos. Cuando vuelva a abrir, el [historial de operaciones](#historial) dice cómo terminó la actualización. Si la versión nueva no te funciona bien, puedes [volver a la anterior](#3-volver-a-una-version-anterior).

### Resolver los prerrequisitos <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #prerrequisitos }

Si el asistente se detiene antes de desplegar, mira el primer resultado desplegado. Los errores que bloquean la actualización van delante de los avisos. Abre la cabecera de cualquier otra comprobación para leer el detalle. Revisa **Frontend** y **Backend** aunque compartan servidor. Las comprobaciones comunes aparecen en ambas pestañas y puedes desplegar las que han pasado al pie de la lista.

=== "Permisos de IIS"

    En **Permisos del updater**, lee **Qué se ha encontrado**. La tarjeta identifica la cuenta que ha hecho la prueba y dónde ha fallado. En este ejemplo, el grupo de aplicaciones del frontend no puede escribir en su carpeta ni modificar la configuración de IIS. Pide al administrador del servidor que corrija los accesos indicados para esa cuenta y pulsa **Reintentar**. Si también falla el backend, revisa su propia cuenta.

    ![Permisos del updater en Frontend, con el error de escritura y el botón Reintentar](../../docs_assets/images/VersionManagement/prerequisites-permissions-es.png)

=== "Base de datos"

    En **Backend**, abre la comprobación de estructura o de origen de los datos. Cada bloque identifica la base y la tabla afectadas. La tabla de ejemplo muestra que el origen de `DemoOrders` ha cambiado respecto al paquete.

    1. Lee la descripción y revisa la muestra de registros. Abre **Consulta** para localizar los demás en la base original.
    2. Cuando hay una solución inequívoca, **Corrección** muestra el script propuesto. El icono de copia solo copia el texto. Revisa qué filas cambiaría y haz una copia de seguridad antes de aplicarlo.
    3. Si quieres conservar una variante propia de un proceso distribuido, crea un registro propio. Cambiar el origen del original no lo protege frente a la actualización.

    ![Aviso sobre un origen cambiado, con el registro afectado y las pestañas Corrección y Consulta](../../docs_assets/images/VersionManagement/prerequisites-database-es.png)

Con un resultado **Bloquea**, corrige la causa y pulsa **Reintentar**. Si solo quedan avisos, puedes **Continuar** tras valorar el efecto o **Cancelar** y volver a empezar cuando los hayas resuelto. Si falta el [runtime de .NET 10](Net10Runtime.md), instálalo en el servidor indicado.

Los **ficheros bloqueados** se comprueban después. Despliega el proceso o la sesión que mantiene abierto el fichero y comprueba su ruta antes de liberarlo. Cada proceso tiene su propio comando. Vuelve a comprobar los bloqueos cuando el fichero quede libre.

### Avisos y funciones retiradas: dónde se ven { #elementos-retirados }

Algunas versiones retiran funciones o piden preparar algo. Flexygo lo dice **antes de actualizar**, para que compruebes si te afecta. Dónde lo ves depende de la versión que tienes **instalada**: en la 10.0, como avisos en los requisitos; desde la 10.1, en una ventana que hay que confirmar. Si tienes una **1.3 o una 1.4**, mira [Si vienes de una versión anterior](UpgradeNotes.md#version-anterior).

=== "Estás en la 10.0"

    Lo tienes en dos sitios:

    **1. Al pulsar Actualizar, en los requisitos.** Sale un aviso por producto, con sus dos versiones: por ejemplo, **Avisos de Flexygo (10.0.0.78 → 10.1.0.1)**. Es igual en las pestañas **Frontend** y **Backend**. Léelo entero, abre la guía de cada punto y, cuando lo hayas revisado, pulsa **Continuar**. No bloquea.

    **2. En las notas de versión, antes de empezar.** En **Gestión de versiones**, baja a **Notas de versión** y abre **Retirado**.

    <figure markdown="span">
      ![El apartado Retirado, abierto, en las notas de la 10.1 vistas desde una aplicación en la 10.0](../../docs_assets/images/VersionManagement/removed-notes-es.png)
      <figcaption>Una aplicación en la 10.0 con el apartado <b>Retirado</b> abierto. La captura es de una versión previa de la 10.1.</figcaption>
    </figure>

    !!! note "Si no viste ningún aviso"
        Como no bloquea, es fácil pasarlo por alto. Después de actualizar, la lista sigue en **Notas de versión**, en **Retirado**. Si el actualizador dijo que no los había podido consultar, mira [qué hacer](#sin-avisos).

=== "Estás en la 10.1 o más"

    Al pulsar **Actualizar** o **Programar actualización** sale una ventana con la lista. Sin marcar **He revisado los elementos retirados** no se puede seguir.

    <figure markdown="span">
      ![Dos elementos retirados y el botón Actualizar desactivado hasta marcar la casilla](../../docs_assets/images/VersionManagement/removed-update-es.png)
      <figcaption>Al actualizar. Los dos elementos son de ejemplo.</figcaption>
    </figure>

    <figure markdown="span">
      ![Programar actualización con la lista de retiradas junto a la fecha y la hora](../../docs_assets/images/VersionManagement/removed-schedule-es.png)
      <figcaption>Al programar, la misma lista y la misma casilla.</figcaption>
    </figure>

    - En la lista de versiones, una versión **Nueva** que retira algo lleva la etiqueta **N retirados** (o **1 retirado**).
    - Si no se retira nada, no sale nada.
    - La ventana enseña los avisos de tu producto. Los de los productos en los que se basa salen después, en los requisitos.
    - Si sale **No se han podido comprobar los elementos retirados: las notas de versión no están disponibles**, puedes seguir.

Los avisos salen de los puntos «Deprecated:» de las notas de cada versión que hay entre la tuya y la elegida. **Los de la 10.1** son tres: [.NET 10 en los servidores](Net10Runtime.md), [jQuery 3](JQuery3.md) (la 2.2.4 se retira en la 10.2) y [SQL Server 2017 o posterior](../SystemRequirements.md) para la base de datos de configuración.

#### Los avisos se heredan { #avisos-heredados }

Un producto puede estar hecho sobre otro, y ese sobre Flexygo. Al actualizar salen los avisos de **todos**: los de tu producto, los de cada producto en el que se basa y los de Flexygo.

<figure markdown="span">
  ![Requisitos con un aviso de AcmeCRM y otro de Flexygo, cada uno con sus versiones](../../docs_assets/images/VersionManagement/inherited-notices.png)
  <figcaption>AcmeCRM, un producto de ejemplo hecho sobre Flexygo: salen sus avisos y los de Flexygo</figcaption>
</figure>

- **Ninguno nuevo** quiere decir que ese producto no avisa de nada entre tus dos versiones.
- **El texto de cada aviso no se traduce**: sale como lo escribió quien publica el producto. Los de Flexygo están en español, aunque uses la aplicación en inglés.

Si desarrollas un producto, los mismos avisos salen al terminar [`flexygo-product update`](../../2ProductDevelopment/3ProductManagement.md#resultado-update) y en [VS Code](../../2ProductDevelopment/5IDEExtensions.md). Para avisar de lo tuyo, mira [cómo avisar a quien usa tu producto](../../2ProductDevelopment/3ProductManagement.md#avisar-dep).

#### Si el actualizador no puede enseñarte los avisos { #sin-avisos }

Si sale **No se han podido consultar los avisos de…** o **puede faltar alguno**, el servidor no ha llegado al sitio donde se publican los paquetes. Puedes continuar, pero estarías actualizando sin haberlos leído.

1. **Comprueba la conexión.** El servidor del backend tiene que llegar a `https://nuget.ahorabh.com`. Ábrelo en un navegador **desde ese servidor**. Si no responde, pide a quien administra la red que lo permita. Si el frontend está en otro servidor, haz lo mismo allí: cada uno descarga sus paquetes.
2. **Si el producto no es de AHORA**, comprueba también la dirección y las credenciales en los [ajustes](#ajustes) `AutoUpdateURL`, `AutoUpdateNugetUser` y `AutoUpdateNugetPassword`. Si sigue igual, pregunta a quien lo publica.
3. **Cancela y vuelve a pulsar Actualizar.** Los avisos ya deberían salir.

Si no puedes arreglar la conexión ahora, revisa esto antes de pasar a la 10.1:

| Versión de Flexygo que tienes | Qué mirar antes |
|---|---|
| Todas | El [Hosting Bundle de .NET 10](Net10Runtime.md) en cada servidor. Si tienes JavaScript o plantillas propias, [jQuery 3](JQuery3.md) |
| Anterior a la 10.0.0.32, también las 1.x | Además, que la base de datos de configuración esté en SQL Server 2017 o posterior ([requisitos](../SystemRequirements.md)) |
| Cualquiera anterior a la 10.0 | Además, el resto de [qué revisar en cada versión](UpgradeNotes.md) |

---

## 3. Volver a una versión anterior

En una versión **Descarga**, **Cambiar** vuelve a ella. Es mucho más rápido que actualizar, porque la versión ya está en el servidor: en nuestras pruebas, menos de un minuto. También pasa por la pantalla **Cambiando de versión** y termina con su resultado.

<figure markdown="span">
  ![La versión instalada y la anterior guardada como Descarga, con Cambiar y Eliminar](../../docs_assets/images/VersionManagement/downloaded-es.png)
  <figcaption>Después de actualizar, la versión anterior queda como <i>Descarga</i></figcaption>
</figure>

!!! warning "La configuración vuelve a como estaba"
    Al actualizar, Flexygo guarda la base de datos de configuración tal y como estaba antes. Al volver con **Cambiar** se usa esa copia, así que los cambios de configuración que hiciste después de actualizar no se conservan.

!!! note "Al volver de la 10.1 a la 10.0, recarga tus pestañas"
    Los usuarios ven la página de mantenimiento y vuelven solos cuando termina el cambio. Las pestañas del administrador que lo ha lanzado pueden quedarse con el aviso de conexión perdida: recárgalas con **F5**. Si a alguien se le queda la pantalla antigua, usa [Refrescar pantallas](#refrescar-pantallas) con **Todos los usuarios**. Avisa a los usuarios antes de cambiar de versión, para que guarden lo que tengan a medias.

!!! warning "Si usáis la app móvil, después de volver a la 10.0"
    - **La app se queda en «Please wait...» al sincronizar.** Pasa al volver a una versión con Flexygo anterior a la 10.0.0.71. Reinicia el backend (recicla su grupo de aplicaciones en IIS) y sincroniza otra vez. Lo enviado no se duplica.
    - **La app no envía y muestra un aviso rojo sin texto.** Le pasa a quien inició sesión en la app con la 10.1. En su perfil, que use **Cambiar de cuenta**, **Añadir una cuenta** y entre con el **mismo usuario**: conserva lo que tenía sin enviar. Con **Desconectar** lo perdería.

Esto vale para una aplicación instalada. En la solución de un producto que desarrollas no se puede bajar de versión: mira [cómo volver atrás](../../2ProductDevelopment/3ProductManagement.md#volver-atras).

---

## 4. Eliminar una versión

En una versión **Descarga**, **Eliminar** la borra del servidor para liberar espacio. Pide confirmación y tarda unos segundos. La versión instalada no se puede eliminar.

Si la versión eliminada sigue publicada, vuelve a salir como **Nueva**, y puedes volver a instalarla cuando quieras.

---

## 5. Programar una actualización <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #programar }

Disponible en **IIS** cuando la aplicación ya está en la 10.1. **El paso de la 10.0 a la 10.1 no se puede programar**: se inicia a mano con **Actualizar**.

Deja al menos un minuto hasta el inicio. La preparación admite de 0 a 1440 minutos. Por ejemplo, para empezar a las 02:00 y descargar los paquetes a la 01:30, escribe `30`. En Kestrel el botón está desactivado. En [Docker](DockerUpdate.md) se actualizan las imágenes.

En la versión **Nueva**, **Programar actualización** (el botón del calendario, junto a **Actualizar**) deja la actualización para una hora sin gente:

1. **Empieza el**: la fecha y la hora, en la zona horaria que indica debajo.
2. **Preparar la versión antes (minutos)**: con cuánta antelación se descarga y se prepara, para que la actualización dure menos.
3. Si hay [elementos retirados](#elementos-retirados), revisa la lista y marca la casilla. Pulsa **Programar** y confirma.

<figure markdown="span">
  ![Diálogo Programar actualización con la fecha y los minutos de preparación](../../docs_assets/images/VersionManagement/schedule-es.png){ width="520" }
  <figcaption>Programar la actualización a una versión</figcaption>
</figure>

Desde ese momento, una banda dice cuándo empieza. **Gestionar** abre su estado, con **Reprogramar** para cambiar la hora y **Cancelar programación** para anularla.

<figure markdown="span">
  ![Banda La actualización a la versión empieza en 13 horas](../../docs_assets/images/VersionManagement/schedule-banner-es.png)
  ![Ventana Actualización programada con Reprogramar y Cancelar programación](../../docs_assets/images/VersionManagement/schedule-manage-es.png){ width="520" }
  <figcaption>La banda de la actualización programada y su estado</figcaption>
</figure>

### Qué pasa al llegar la hora { #al-llegar-la-hora }

Si la descarga anticipada ha fallado, el actualizador puede descargar los paquetes al empezar. Comprueba el estado de la versión, los [prerrequisitos](#prerrequisitos) y los ficheros bloqueados.

- Un error bloqueante o diferencias pendientes que impidan actualizar detienen la operación antes del despliegue. Consulta el motivo en el historial.
- Si solo hay avisos o aún quedan ficheros bloqueados después de los reintentos, quien programó la actualización dispone de **10 minutos** para abrirla en Gestión de versiones y hacerse cargo. Si nadie interviene, se cancela ese intento.
- Superadas las comprobaciones, la actualización sigue en segundo plano. Los administradores pueden ver el progreso. En la fase de base de datos se indica qué fase y qué tabla se están procesando.
- Al anular la programación se apaga también su modo mantenimiento.
- Solo puede haber **una** actualización programada. Para actualizar o cambiar de versión a mano, cancélala antes desde su banda.
- Al terminar, el resultado queda en el historial de operaciones y los administradores reciben un aviso en la **campana** y por **correo**.

!!! note "El modo mantenimiento sigue a la actualización"
    El mantenimiento se activa durante la actualización. Quien la inició puede seguir dentro. Los demás usuarios ven un único aviso. Al terminar, incluso si falla, la aplicación sale de ese modo. El cambio puede tardar unos segundos en verse.

En el entorno de desarrollo, **Playground → Version info → Scheduled update** permite previsualizar la banda y el diálogo de gestión con datos de ejemplo.

---

## 6. Las notas de versión

Debajo de las versiones, **Notas de versión** cuenta qué trae cada una:

- Si hay una versión más nueva, **Qué ganas si actualizas**: lo que traen las versiones que te faltan.
- Si estás al día, **Qué trajo tu versión**: un resumen con lo más destacado, las **Novedades** y las **Correcciones**, con las que son nuevas desde la última compilación marcadas como **Nuevo**.
- **Historial de versiones** despliega las notas de las versiones anteriores.

<figure markdown="span">
  ![Notas de versión de la versión instalada con lo destacado, novedades y correcciones](../../docs_assets/images/VersionManagement/release-notes-es.png)
  <figcaption>Las notas de la versión instalada</figcaption>
</figure>

---

## 7. Más acciones { #mas-acciones }

El botón de los tres puntos, junto a **Actualizar**, abre **Más acciones**. Un punto rojo sobre él avisa de que el modo mantenimiento está activado; uno de otro color, de que hay un mantenimiento programado.

<figure markdown="span">
  ![Menú Más acciones con Modo mantenimiento, Refrescar pantallas, Historial de operaciones y Ajustes](../../docs_assets/images/VersionManagement/more-actions-es.png){ width="360" }
  <figcaption>El menú Más acciones</figcaption>
</figure>

### 7.1 Modo mantenimiento { #mantenimiento }

Cierra la aplicación a los usuarios mientras trabajas en ella. También está en la 10.0. Quien lo activa sigue dentro; los demás ven la página de mantenimiento.

**Para cerrarla a una hora:**

1. En **¿Cuándo debe empezar?**, elige **Programar** (o **Empezar ahora**).
2. En **Fecha y hora de inicio**, pon cuándo se cierra, en la zona horaria que indica debajo.
3. Escribe el **Mensaje para los usuarios**, por ejemplo a qué hora volvéis.
4. Pulsa **Activar** y confirma.

!!! warning "No hay hora de fin: la abres tú"
    El mantenimiento sigue hasta que un administrador pulsa **Desactivar**. La hora de vuelta que escribas en el mensaje es solo para informar.

Una banda recuerda en **Gestión de versiones** que está programado o activado. Con **Gestionar** puedes **Reprogramar**, **Cancelar programación** o, si ya empezó, **Desactivar**.

<figure markdown="span">
  ![Modo mantenimiento con Programar elegido, la fecha de inicio y el mensaje para los usuarios](../../docs_assets/images/VersionManagement/maintenance-schedule-es.png){ width="520" }
  ![Mantenimiento programado para el 28 de diciembre a las 02:00, con Reprogramar y Cancelar programación](../../docs_assets/images/VersionManagement/maintenance-scheduled-es.png){ width="520" }
  <figcaption>Programar el cierre a las 02:00 y cómo queda</figcaption>
</figure>

**Si cierras el navegador durante el mantenimiento**, entra por la dirección `/account/login` de la aplicación. Otro administrador también puede entrar por ahí y abrir `/version-info` para desactivarlo.

#### La pantalla que ven los usuarios { #pantalla-usuarios }

- **El mensaje** se cambia en el propio panel, hasta 280 caracteres. **Así lo verán los usuarios** enseña cómo queda.
- **El aspecto** (colores, logo) se cambia con una hoja de estilos en `custom/css/views/maintenance/maintenance.css`. Las carpetas de personalización se explican en [Personalización de Assets](../../2ProductDevelopment/6Customization.md).

<figure markdown="span">
  ![Página de mantenimiento con el texto Volvemos a las 3:00](../../docs_assets/images/VersionManagement/maintenance-users-es.png)
  <figcaption>Lo que ve un usuario mientras la aplicación está cerrada</figcaption>
</figure>

Las actualizaciones y los cambios de versión ponen la aplicación en mantenimiento por su cuenta mientras duran; ese mantenimiento no se puede desactivar a mano y se quita solo al terminar. Si además habías cerrado tú la aplicación desde aquí, tu cierre es aparte: cuando acabe la actualización, pulsa **Desactivar**.

### 7.2 Refrescar pantallas { #refrescar-pantallas }

Obliga a las sesiones conectadas a **recargar su pantalla**, por ejemplo después de cambiar algo de la configuración que deben ver ya. Eliges **Todos los usuarios** o **Usuarios específicos**, buscándolos entre los conectados, y **Refrescar**. Pide confirmación, porque quien tenga cambios sin guardar puede perderlos.

<figure markdown="span">
  ![Panel Refrescar pantallas con Todos los usuarios y Usuarios específicos](../../docs_assets/images/VersionManagement/refresh-screens-es.png){ width="520" }
  <figcaption>Refrescar las pantallas de los usuarios conectados</figcaption>
</figure>

### 7.3 Historial de operaciones { #historial }

Lista las últimas actualizaciones, cambios y eliminaciones de versión, de la más reciente a la más antigua, con quién las lanzó, cuándo, cuánto duraron y cómo acabaron. Las actualizaciones programadas que no llegaron a hacerse también quedan aquí, con el motivo.

Pulsa una para ver su resultado y, con **Mostrar log**, su registro completo, con filtros por nivel (*Debug*, *Information*, *Warning*, *Error*, *Critical*), por frontend y backend, y un buscador. **Volver al historial** regresa a la lista. **Vaciar historial** borra todas las operaciones y sus registros.

<figure markdown="span">
  ![Historial de operaciones con actualizaciones y eliminaciones completadas](../../docs_assets/images/VersionManagement/history-es.png)
  ![Una operación del historial con su log filtrable](../../docs_assets/images/VersionManagement/history-log-es.png)
  <figcaption>El historial y el registro de una operación</figcaption>
</figure>

### 7.4 Ajustes { #ajustes }

Abre la lista de ajustes del actualizador, que se cambian como cualquier otro ajuste de Flexygo. Los principales:

| Ajuste | Para qué sirve |
|---|---|
| **AutoUpdateEnable** | Activa la búsqueda de versiones nuevas. |
| **AutoUpdateBeta** | Encendido, **solo** ofrece versiones beta. Apagado, solo las estables. |
| **AutoUpdateCheckInterval** | Cada cuántos segundos se buscan versiones nuevas. |
| **AutoUpdateURL**, **AutoUpdateNugetUser** y **AutoUpdateNugetPassword** | El repositorio de paquetes del que se descargan las versiones y sus credenciales. |
| **AutoUpdatePackageNamespace** | El nombre base de los paquetes: `Flexygo`, o el de tu producto si publica los suyos. |
| **OverrideUpdateVersion** | Fija la versión que se ofrece, en lugar de la última publicada. |
| **UpdaterPrerelease** | Hace que el propio actualizador se descargue también en versión beta. |
| **UpdaterLogTableRowLimit** | A partir de cuántas filas una tabla de log de la base de datos de configuración da un aviso en los requisitos de la actualización, porque reconstruir una tabla muy grande puede agotar el tiempo de espera. `0` quita la comprobación. |

**Si solo ves versiones beta**, apaga **AutoUpdateBeta** y pulsa **Actualizar** arriba, en la ventana: saldrá la última estable. En la 10.0, la beta que ya había encontrado puede seguir en la lista; no la instales.

**MaintenanceMode** guarda el estado del modo mantenimiento: no lo cambies a mano, usa el panel de la sección 7.1.

<figure markdown="span">
  ![Lista de ajustes del actualizador](../../docs_assets/images/VersionManagement/settings-es.png)
  <figcaption>Los ajustes del actualizador</figcaption>
</figure>
