# Salud y recursos: el panel de la aplicación <span class="fh-version-tag" title="Disponible desde la versión 10">10.0+</span>

!!! info "Novedad en la versión 10.1"

    Ahora puedes consultar alertas y recomendaciones, detectar bloqueos, deadlocks y consultas lentas, y ver en qué emplea su tiempo la aplicación y quién está conectado. El panel también sugiere índices: revisa el script antes de crearlos y, si lo necesitas, puedes deshacerlos. Los cambios quedan registrados.

    Accede desde **Administración > Entorno > Salud y recursos** o desde el **Panel de control** de la skin 2026. En **Configuración** puedes revisar los ajustes del Backend y del Frontend, y en la calculadora de recursos, dimensionar el servidor. El panel está disponible solo para administradores.

    ![Novedad en la versión 10.1](../../docs_assets/images/HealthPanel/application-panel.png)

El **panel de la aplicación** reúne en una pantalla, solo para administradores, cómo está la instalación, en qué gasta el tiempo y quién la está usando: la máquina, los procesos del Backend y del Frontend, SQL Server y cada base conectada; las métricas que mide la propia aplicación; los bloqueos, interbloqueos y consultas lentas; las personas conectadas; la configuración de los dos procesos, y una calculadora de recursos. Dice solo lo que ha podido medir, y cuando algo no está bien, por qué importa.

<figure markdown="span">
  ![El panel de la aplicación en skin2026](../../docs_assets/images/HealthPanel/panel.png)
  <figcaption>La pestaña Salud con una alarma (el disco de la base casi lleno) y cuatro avisos, cada uno con su explicación debajo (captura en inglés)</figcaption>
</figure>

---

## 1. Dónde está y quién lo ve

- En el **panel de control**, área **Entorno** → **Salud y recursos**.
- Desde la pantalla de inicio del administrador, la tarjeta **Salud** → **Salud y recursos** ([Pantalla de inicio del administrador](AdminDashboard.md)).

El panel está reservado a **administradores**. También puedes abrirlo desde el panel de control de **flexy2022**, donde los colores siguen el tema. En skin2026 tienes además las recomendaciones de Salud y el acceso al historial de alertas.

El botón **Cómo funciona el panel**, en la pestaña **Resumen**, abre la ayuda del panel dentro de la propia aplicación.

---

### Si la aplicación va lenta

1. En **Salud**, abre el aviso y comprueba qué componente o base lo ha generado. Distingue un dato que no se puede leer de un valor que está dentro del intervalo recomendado.
2. En **Métricas**, elige el periodo del problema y compara el tiempo total de las peticiones con el tiempo en SQL. Consulta los usuarios conectados para saber qué carga había.
3. En **Investigar**, revisa bloqueos y consultas lentas del mismo periodo. Si creas un índice sugerido, compara el antes y el después. Desde la lista de índices creados por el panel puedes deshacerlo.
4. Si necesitas dimensionar el servidor, abre la **calculadora de recursos** e indica los usuarios simultáneos y la ubicación de SQL Server. Copia el resultado para compartirlo con quien administra el servidor.

## 2. Las pestañas <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

| Pestaña | Qué tiene |
|---|---|
| **Resumen** | Lo que hay que mirar ahora: alarmas y avisos abiertos, personas conectadas, recomendaciones y versión, cada cosa con un enlace a su pestaña |
| **Salud** | La máquina, los procesos, SQL Server y cada base de la aplicación, refrescado cada 30 segundos, y las recomendaciones (3 y 4) |
| **Métricas** | En qué gasta el tiempo el Backend, medido por él mismo (5) |
| **Investigar** | Lo que está bloqueado ahora, los interbloqueos, las consultas más lentas, los índices que faltan y los cambios hechos desde el panel (6) |
| **Usuarios en directo** | Las personas conectadas ahora, una fila por persona (7) |
| **Configuración** | La configuración del Backend y del Frontend (8) |
| **Calculadora de recursos** | Los servidores para un despliegue a partir de tres preguntas, y qué es la aplicación, cuánto crece y qué carga tiene (9) |

Cada cifra dice de dónde sale. Cuando falta un permiso, el panel dice cuál en lugar de suponer o poner un cero.

<figure markdown="span">
  ![La pestaña Resumen: alarmas y avisos abiertos, personas conectadas, recomendaciones y versión](../../docs_assets/images/HealthPanel/resumen-es.png)
  <figcaption>La pestaña Resumen: alarmas y avisos abiertos, personas conectadas, recomendaciones y versión</figcaption>
</figure>

---

## 3. Salud { #salud }

Arriba, el resumen: cuántas **alarmas** y **avisos** hay, cuántos **usuarios conectados**, si Frontend, Backend y SQL Server están en la misma máquina o en varias, y el enlace **Historial de alertas** (11). El panel se refresca solo cada 30 segundos, y **Actualizar** lo hace al momento.

Debajo, una tarjeta por pieza. Cada fila dice su dato y, si está mal, lleva la marca **Alarma** o **Aviso** y una línea que explica qué pasa si se deja así.

| Tarjeta | Qué dice |
|---|---|
| **La máquina** | Procesadores, memoria libre y cada disco, con cuánto queda libre. Si SQL Server está en esa máquina, se señala el disco donde viven los ficheros de la base: si se llena, la base se para |
| **Backend** / **Frontend** | La memoria del proceso y qué parte de la máquina es, la CPU como **media de los últimos segundos** (dice de cuántos), hilos e identificadores, y desde cuándo corre. El Frontend dice además cuántos **usuarios conectados** hay y cuántas conexiones abiertas (un usuario con dos pestañas son dos conexiones) |
| **Configuración** | La dirección del Frontend que usa el Backend y la cuenta de correo, con un aviso si alguna no contesta |
| **SQL Server** | Edición, memoria en uso y qué parte de ella está en RAM (no paginada), desde cuándo corre, conexiones al servidor (a esta base y desde cuántas máquinas) y **quién hace las copias de seguridad**, según el historial del propio servidor |
| **Configuración** / **Datos** | Una por cada base conectada: si contesta, lo que ocupan los datos y el registro de transacciones, el modelo de recuperación, a qué espera el registro para reutilizarse, la última copia completa y cómo crece |
| **Historial y retención** | Lo que ocupan las tablas de historial frente a las tablas reales, y cuántos trabajos de limpieza están encendidos |

Al pie puede salir una nota con lo que conviene saber aunque no sea una alarma, por ejemplo qué trabajos de limpieza están apagados.

**Cuándo avisan la copia y la limpieza** <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>:

- **Última copia completa**: aviso si tiene más de **30 horas** y alarma si tiene más de **7 días**. Las 30 horas dejan pasar la copia diaria y saltan cuando falta una noche. Si la base está en recuperación **SIMPLE**, el motivo lo explica: al restaurar se vuelve a la última copia completa y se pierde lo escrito después. Mientras la copia siga vieja hay un solo aviso; no se repite con cada copia nueva que siga sin llegar a tiempo, y si pasa a alarma sale otro aviso.
- **Tareas de limpieza apagadas**: solo avisa de las que tienen **filas pendientes de limpiar**, con cuántas entre paréntesis («Hay tareas de limpieza apagadas con filas pendientes de limpiar: ClearExpiredTokens (1200)»). Las de una función que no usas (firmas AbhSign, SMS, ubicaciones) no tienen filas y no avisan. Una tarea propia de tu proyecto, que el panel no sabe contar, sale sin número.

<figure markdown="span">
  ![Última copia completa antigua y tarea ClearExpiredTokens desactivada con 1200 filas pendientes](../../docs_assets/images/HealthPanel/backup-cleanup-es.png)
  <figcaption>En esta base de ejemplo, la última copia tiene 36 horas. Al pie se ve qué tarea está apagada y cuántas filas quedan por limpiar.</figcaption>
</figure>

!!! note "Si faltan permisos, lo dice"
    Una parte de los datos de SQL Server (memoria, CPU, conexiones y espacio en disco) necesita el permiso de servidor **VIEW SERVER STATE** para el usuario con el que la aplicación entra en SQL Server. Si no lo tiene, el panel no se inventa esas cifras ni las pone a cero: lo dice, con el permiso que falta. Lo de cada base se lee con los permisos normales sobre ella.

En **skin2026** el panel solo marca lo que hay que mirar —alarmas y avisos—: lo correcto no lleva marca, porque cuando no sale nada es que está bien. En flexy2022 cuenta también lo correcto, y no tiene ni las recomendaciones ni el enlace **Historial de alertas**.

---

## 4. Recomendaciones: qué hacen antes de ejecutarlas <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #recomendaciones }

En skin2026, **Salud** recomienda lo que le falta a la instalación: copias de seguridad, Query Store, la memoria de SQL Server y el mantenimiento de índices y estadísticas. Cada recomendación comprueba antes que lo que propone no existe ya (tareas de SQL Server Agent, planes de mantenimiento, el historial de copias del servidor) y dice en qué se basa.

**Ver el script** enseña exactamente lo que se va a ejecutar, y nada se ejecuta sin tu confirmación. Si la conexión no tiene permiso para ejecutarlo, el panel enseña el guion para que lo ejecute un administrador de SQL Server.

| Recomendación | Qué hace | Cómo se deshace |
|---|---|---|
| **Copias de seguridad** | Crea una tarea de SQL Server Agent con una copia completa cada día a las 02:00 y, si la base está en recuperación completa (FULL), otra con una copia del registro cada 30 minutos, en la carpeta de copias de la instancia | Borrar las tareas **Flexygo - Backup** y **Flexygo - Backup log** de la base en SQL Server Agent |
| **Query Store** | Lo activa en esa base, con un tamaño máximo de 1 GB (256 MB en Express) | `ALTER DATABASE … SET QUERY_STORE = OFF` |
| **Mantenimiento** | Crea una tarea que los domingos a las 03:00 reconstruye o reorganiza los índices fragmentados de 1.000 páginas o más y actualiza las estadísticas | Borrar la tarea **Flexygo - Maintenance** de la base |
| **Memoria de SQL Server** | Cuando SQL Server comparte la máquina con la aplicación, fija su memoria máxima para dejar sitio al resto | Volver a poner `max server memory` con `sp_configure` |

Lo que ocupa disco (Query Store, las copias, el mantenimiento de índices y los índices sugeridos en **Investigar**) mira antes el espacio libre del disco donde caería, sumando todas las bases que caerían en ese mismo disco, y dice su alcance: Query Store se activa **base a base**, así que dice cuántas bases, el tope de cada una y el total. Si el disco quedaría por debajo del 15 % libre, Query Store prueba un tope menor; y si aun así no cabe, la recomendación no ofrece el botón y dice que hay que liberar espacio antes. Sin el permiso **VIEW SERVER STATE** no puede mirar el disco, y lo dice.

Si la edición es **Express**, que no tiene SQL Server Agent, las recomendaciones de tareas no crean nada: avisan y dicen qué hacer. Y si SQL Server Agent está **parado**, el panel lo advierte, porque una tarea de copia o de mantenimiento creada no llegaría a ejecutarse.

---

## 5. Métricas <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #metricas }

En qué gasta el tiempo el Backend, medido por él mismo: peticiones, mediana y percentil 95 del tiempo de respuesta, tiempo en SQL, ejecuciones de procesos, en qué se va el tiempo y qué va más lento que la semana anterior. Se elige el periodo: la última hora, 24 horas, 7 días o 30 días.

Se guarda una fila por minuto durante 2 días y una por hora durante 35 días. Solo se mide el Backend. El ajuste **HealthMetricsEnabled** (grupo **flx-telemetry**) lo apaga en 30 segundos como mucho, sin reiniciar.

<figure markdown="span">
  ![Métricas en las últimas 24 horas: peticiones, tiempos, tiempo en SQL y lo que más tiempo suma](../../docs_assets/images/HealthPanel/metricas-es.png)
  <figcaption>Métricas en las últimas 24 horas: peticiones, tiempos, tiempo en SQL y lo que más tiempo suma</figcaption>
</figure>

---

## 6. Investigar <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #investigar }

Para buscar por qué algo va lento o se queda esperando. Se elige el periodo: la última hora, 24 horas o 7 días.

- **Las bases de la aplicación**, qué es cada una y qué se puede hacer en ella desde el panel.
- **Lo que está bloqueado ahora**: qué sesión espera a cuál y desde cuándo.
- **Los interbloqueos**, agrupados por las sentencias que chocan. Se guardan 90 días, sin los valores de sus sentencias. Leerlos tarda unos segundos, así que se piden al pulsar y se recuerdan diez minutos, salvo que se pidan de nuevo.
- **Consultas más lentas** según Query Store, en cada base que lo tenga activado.
- **Los índices que faltan** (abajo).
- **Cambios desde este panel**: cada recomendación ejecutada y cada índice creado o quitado, apuntado antes de ejecutarse, con quién, cuándo, dónde, el guion y el resultado.

<figure markdown="span">
  ![Investigar: cuántos bloqueos, interbloqueos, consultas lentas, índices que faltan y cambios hay, cada uno con su apartado](../../docs_assets/images/HealthPanel/investigar-es.png)
  <figcaption>Investigar: cuántos bloqueos, interbloqueos, consultas lentas, índices que faltan y cambios hay, cada uno con su apartado</figcaption>
</figure>

### Los índices que faltan

Los sugiere SQL Server, y el panel solo los enseña para las **bases propias** de la aplicación: nunca para la de configuración, la del ERP ni las de un producto.

Antes de crear uno, la confirmación dice cuántas filas tiene la tabla y, cuando la edición no permite crearlo sin bloquear (ONLINE), que la tabla queda bloqueada para escribir mientras se crea. En una tabla grande, mejor fuera del horario de trabajo.

Cada índice creado desde aquí sale en **Creados desde este panel** con cómo iban sus consultas sin él y con él, y **Deshacer: quitar el índice** lo vuelve a quitar. Desde el panel solo se pueden quitar los índices que creó el propio panel.

---

## 7. Usuarios en directo <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #usuarios }

Las personas conectadas ahora, **una fila por persona** y no por pestaña: su rol, la página que tienen abierta, desde cuándo, la última página que abrieron y desde qué dispositivo. Al pulsar una persona salen las páginas que ha abierto hoy.

Una persona está **inactiva** cuando no ha abierto ninguna página en 15 minutos. Solo se cuentan nombres de páginas, nunca los datos de un registro. La lista vive en la memoria del Frontend: cuenta desde que arrancó.

<figure markdown="span">
  ![Usuarios en directo con las personas conectadas](../../docs_assets/images/HealthPanel/usuarios-es.png)
  <figcaption>Usuarios en directo: quién está conectado, su rol, su página y su dispositivo</figcaption>
</figure>

---

## 8. Configuración <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #configuracion }

Elige **Backend** o **Frontend**. Pulsa **Editar** en la tarjeta que quieras cambiar. Los ajustes de red, registro, correo y tareas dependen del proceso elegido. Desde la 10.1 <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>, la configuración excluye las conexiones de base de datos. Puedes comprobar su disponibilidad en **Salud**.

En el backend, **Comprobar ahora** repite las pruebas. Si aparece **Comprobar** al editar, prueba el valor antes de guardarlo. Los cambios que esperan al siguiente inicio quedan marcados. En IIS puedes usar **Reiniciar ahora**. En Docker o en un servicio, reinicia el proceso desde su entorno.

Es la misma pantalla que se abre desde el panel de control; qué enseña cada bloque y cómo se cambia se explica en [Configuración de la aplicación](AppSettings.md).

<figure markdown="span">
  ![Pestaña Backend con Red, Trazas, Correo y Tareas programadas](../../docs_assets/images/AppSettings/backend-es.png)
  <figcaption>Pestaña Backend con Red, Trazas, Correo y Tareas programadas</figcaption>
</figure>

---

## 9. Calculadora de recursos <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #calculadora }

Arriba, **Servidores para un despliegue** dice qué servidores hacen falta para el despliegue que describas, que puede no ser el de ahora. Responde tres preguntas; todo lo demás tiene un valor razonable:

- **Cuántas personas trabajarán a la vez**: las que trabajan en el mismo minuto, no los usuarios dados de alta. Por defecto, el día con más gente medido aquí más un 25 %, o 40 si aún no hay medida.
- **Dónde estará la base de datos**: en el mismo servidor que Flexygo o en otro.
- **Qué uso harán**: ligero (listas y fichas), intermedio (algunos informes y procesos) o pesado (datos grandes, Excel grandes, procesos largos).

**Más opciones**, plegado, deja cambiar el número de aplicaciones Flexygo en ese servidor, el tamaño de los datos (por defecto, el de esta instalación), la edición de SQL Server, el **sistema operativo** de los servidores (Windows Server con escritorio, Server Core, Windows 10/11 o Linux, cada uno con su reserva de memoria), otras bases que compartan ese SQL Server, el frontend y el backend en servidores separados, y la búsqueda de texto en listas muy grandes. Su línea plegada dice qué has cambiado.

El resultado sale debajo, al momento: el total y **una tarjeta por servidor** con sus **vCPU**, su **memoria** (la del servidor entero: el sistema, Flexygo con su margen y SQL Server) y su **disco**. Donde corre SQL Server, la tarjeta dice además en cuánto fijar su **max server memory**, que hay que fijar siempre. **Cómo se ha calculado** enseña cada línea de la cuenta marcada como **Medido** (medida en una prueba de carga de Flexygo) o **Estimado** (estimada donde la prueba no llegó: el paso de un PC de sobremesa a un servidor, la memoria por tamaño de datos, el disco, el uso intermedio). Salen avisos de una línea cuando importan: la búsqueda de texto en listas enormes (más hardware no la arregla), SQL Server Express que no llega, o más de 6 vCPU para Flexygo (hay que medir antes).

Debajo de las tarjetas, **Recomendaciones para que vaya mejor** lista lo que conviene hacer para lo elegido: fijar el max server memory, separar SQL Server a partir de 100 personas, las exclusiones del antivirus, el grupo de aplicaciones de IIS, la memoria fija en máquinas virtuales y, con Linux, los límites de cada contenedor. Con Windows 10/11 avisa de que no es para producción: IIS atiende como mucho 10 peticiones a la vez.

**Copiar** deja el resultado como texto para pegarlo donde quieras. No se guarda nada: al volver a abrir el panel, las preguntas vuelven a sus valores por defecto.

**Esta instalación frente a las recomendaciones** comprueba esas recomendaciones en esta instalación, con los permisos normales de la aplicación: el tope de memoria de SQL Server, SQL Server en otro servidor a partir de 100 personas, el grupo de aplicaciones de IIS, las exclusiones del antivirus, el plan de energía, la memoria fija en máquina virtual y las sesiones de escritorio remoto. Cada una dice si **se cumple**, **no se cumple** o **no se puede leer** (y cómo comprobarla a mano). Solo el tope de memoria de SQL Server se aplica desde aquí, con confirmación, registrado y con **Deshacer**; necesita el permiso ALTER SETTINGS. Lo de Windows e IIS se ofrece como script de PowerShell para que lo revise y lo ejecute un administrador: la aplicación nunca se ejecuta como administrador.

Debajo sigue lo que la calculadora toma de esta instalación:

- **Qué es la aplicación**: objetos, páginas, procesos y tareas.
- **Los datos**: el tamaño y el crecimiento mensual de cada base, y el límite de SQL Server Express si es la edición instalada.
- **La carga**: la medida ahora por **Métricas**, y una estimación lineal para las personas del despliegue.

<figure markdown="span">
  ![Calculadora de recursos: los servidores para 40 personas con la base de datos en otro servidor](../../docs_assets/images/HealthPanel/calculadora-es.png)
  <figcaption>Servidores para un despliegue: 40 personas a la vez, base de datos en otro servidor, uso ligero</figcaption>
</figure>

Las cifras orientativas para 50, 100 y 200 personas están en [Requisitos del sistema](../../1Deployment/SystemRequirements.md).

---

## 10. Los avisos llegan solos { #avisos }

No hace falta tener el panel abierto. Cada cuarto de hora la instalación revisa lo mismo que enseña **Salud**, y por cada alarma o aviso nuevo:

- **avisa a los administradores en la campana** de notificaciones, con el título (qué y dónde) y el motivo; al pulsarlo se abre el panel;
- si es una **alarma** y el correo de la aplicación está configurado, **manda además un correo** a cada administrador con dirección de correo.

Cada problema avisa una vez: no se repite cada cuarto de hora mientras siga ahí.

---

## 11. El historial de alertas { #historial }

**Historial de alertas** abre la lista de notificaciones filtrada a las de salud: cada alarma y aviso que se ha levantado, con su motivo y cuándo.

<figure markdown="span">
  ![El historial de alertas de salud](../../docs_assets/images/HealthPanel/historial.png)
  <figcaption>Historial de alertas: las alarmas y avisos de salud de la instalación, los pendientes resaltados (captura en inglés)</figcaption>
</figure>
