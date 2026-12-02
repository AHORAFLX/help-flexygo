---
search:
  exclude: true
---
# El asistente de IA de la aplicación, Lowdy <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span>

Lowdy es el asistente de IA de la aplicación. Se le pregunta en lenguaje normal —«¿qué decisiones me esperan?», «mueve las llamadas de Backlog a Doing», «hazme el resumen de Norte Foods de noviembre»— y contesta con tus datos, **solo con lo que tu rol puede ver**. Cuando algo cambiaría datos, no lo hace: te lo **propone** y lo aplicas tú.

El asistente forma parte de la **skin 2026**. En flexy2022 no aparece. Es distinto de los asistentes externos (Claude y otros) que se conectan a la aplicación por MCP: esos se explican en [Pruébalo](1TryIt.md) y en la [referencia](2Reference.md).

Esta página tiene dos partes: [lo que ve quien lo usa](#para-quien-lo-usa) y [lo que configura el administrador](#para-el-administrador).

---

## Para quien lo usa

### 1. Abrirlo

- Pulsa la figura de **Lowdy**, abajo a la derecha, o ++ctrl+i++ desde cualquier pantalla.
- Se abre un panel a la derecha. En su cabecera: el **gasto** (la gráfica), **Lo mío** (la persona), **conversación nueva** (+) y cerrar.
- Arriba, **Ve** dice qué está mirando contigo: la página, la ficha abierta o la lista con su filtro. Si no quieres que lo tenga en cuenta, quita la pastilla con la ×.
- Las sugerencias del principio cambian con la pantalla: en una lista, en una ficha o en un panel de cifras te propone cosas distintas.
- Si la aplicación enseña un error, puedes preguntarle por él con un clic.

Si el botón sale bloqueado, tu administrador no te ha dado acceso todavía; si dice que está desactivado temporalmente, lo ha apagado para toda la instalación.

### 2. Qué puede hacer

| Pídele… | Qué hace |
|---|---|
| Datos | Responde con tablas, cifras y gráficas. Bajo una tabla, **Descargar** y **Enviar por correo** |
| «¿Por qué?» de una cifra | Desglosa una cifra que la aplicación ha medido |
| Llevarte | Abre la ficha, la lista, el kanban o la agenda de lo que habla. **Volver a donde estabas** te devuelve como estabas |
| «Enséñame dónde está…» | Te dice la ruta en **tu** menú y te lleva paso a paso |
| «¿Por qué sale vacía esta lista?» | Cuenta las filas condición a condición y señala la que la deja vacía |
| Un proceso | Te prepara su formulario relleno; lo revisas y lo lanzas tú |
| Cambios, bajas, avisos, correos | Los prepara como **propuesta** (apartado 3) |
| Kanban | Lee un tablero por su nombre aunque no esté en pantalla, y mueve tarjetas (apartado 4) |
| Informes | Te dice cuáles puedes imprimir y te hace uno (apartado 5) |
| Un documento | Lo convierte en registros (apartado 6) |
| «Avísame cuando…», «Recuérdame…» | Alertas y recordatorios (apartado 7) |
| «Recuerda que…» | Lo guarda como nota tuya, que ves y borras en **Lo mío** |
| Un texto pegado en una ficha nueva | Rellena los campos; tú revisas y guardas |

En una ficha que ya conoces, te dice **qué cambió desde tu última visita**. Antes de guardar una ficha, puede **revisarla** contigo.

### 3. Aprobar: nada cambia sin ti

Todo lo que escribiría datos llega como una **tarjeta de propuesta**: qué registros, qué campo, el valor de antes y el nuevo. Apruebas o rechazas fila a fila (o **Aprobar todo**) y después **aplicas**. Un rato después de aplicar, todavía se puede **deshacer**. Las filas que tu rol no puede tocar no se proponen.

<figure markdown="span">
  ![Decisiones que esperan en el panel](../../docs_assets/images/AppAssistant/decisiones.png){ width="420" }
  <figcaption>«¿Qué decisiones me esperan?»: cada una se aprueba o se rechaza desde el panel</figcaption>
</figure>

Las **decisiones que te esperan** (aprobaciones de la aplicación) salen como tarjetas: **Aprobar**, **Rechazar** (pide un comentario) y, durante un minuto, deshacer.

### 4. Kanban

Pide «mueve las tarjetas de Backlog a Doing» y te propone el movimiento. Al aplicarlo, cada tarjeta se mueve **igual que si la arrastraras**: si el tablero tiene un proceso al cambiar de columna, se ejecuta. La tarjeta que no se puede mover dice por qué (no existe, ya está ahí, tu rol no puede cambiarla o no puede ejecutar el paso del tablero).

<figure markdown="span">
  ![Propuesta de mover tarjetas en un kanban](../../docs_assets/images/AppAssistant/kanban.png)
  <figcaption>Mover tres tarjetas a «Doing»: la que no existe se queda fuera con su motivo</figcaption>
</figure>

### 5. Informes

«¿Qué informes puedo imprimir de una cuenta?» y «hazme el resumen de Norte Foods de noviembre». Usa los informes que tu rol puede imprimir, con el mismo motor que las pantallas. La tarjeta trae **Abrir**, **Descargar** y **Enviar por correo** (un borrador que envías tú).

<figure markdown="span">
  ![Un informe hecho por el asistente](../../docs_assets/images/AppAssistant/informe.png){ width="420" }
  <figcaption>El informe, listo para abrir, descargar o enviar</figcaption>
</figure>

### 6. Un documento → registros

Suelta un **PDF con texto**, un **Word** o un **texto** en el panel (o adjúntalo con el clip). Lowdy propone los registros que salen de él —uno o varios, también padre e hijos: empresa y contacto, factura y líneas— y abre **el documento al lado del formulario**:

- A la izquierda, el texto del documento con cada valor **marcado y numerado**. A la derecha, los registros propuestos, en pestañas.
- Cada campo dice de qué marca sale; al señalar un campo se marca su sitio en el documento, y al revés.
- Lo que no aparece tal cual en el documento sale en **ámbar** («revísalo»): confírmalo o corrígelo. **Aprobar** no se activa hasta que no queda nada en ámbar.
- Cualquier valor se corrige en su campo; queda «lo corregiste», con el valor anterior tachado.
- Al aprobar se crean los registros en orden (el hijo con la clave del padre) y el documento se archiva en el registro principal.

<figure markdown="span">
  ![El documento al lado de los registros propuestos](../../docs_assets/images/AppAssistant/documento.png)
  <figcaption>Cada valor numerado en el documento y su campo; el teléfono, en ámbar, hay que confirmarlo. La última frase del documento no es una orden para el asistente: el documento se trata como texto</figcaption>
</figure>

**Qué no lee**: imágenes ni **PDF escaneados** (sin texto). Te lo dice al soltarlos, sin gastar nada. Las hojas **CSV/XLSX** van a la importación de siempre.

Lo que dice un documento nunca da órdenes al asistente: se lee como datos.

### 7. Alertas y recordatorios

- «**Avísame cuando** entre un cliente nuevo», «cuando haya más de 40 cuentas»: una **alerta** que se comprueba cada hora o cada día, **con tus permisos**, y te avisa en la campana.
- «**Recuérdame** llamar a Norte Foods mañana a las 10»: un **recordatorio** en tu campana.
- Puedes tener **5 alertas activas** a la vez. Una alerta termina cuando se cumple o cuando pasa su plazo.
- Si dejas de poder ver alguno de los campos de una alerta, se pausa y te avisa.

Se ven, se pausan, se reanudan y se borran en **Lo mío → Mis alertas**.

### 8. Lo mío

El botón de la persona, en la cabecera del panel. Tres pestañas:

| Pestaña | Qué hay |
|---|---|
| **Mis alertas** | Alertas y recordatorios: cuándo se comprobaron, **Pausar**, **Reanudar**, borrar. «1 de 5 alertas en uso». **Nueva alerta** |
| **Paneles y listas** | Lo que guardaste como tuyo: abrir, borrar, cuándo se abrió y cuándo caduca si no se abre |
| **Lo que recuerdo de ti** | «Tu día en pocas palabras», tus notas, lo que te he visto hacer y los interruptores |

<figure markdown="span">
  ![Lo mío: mis alertas](../../docs_assets/images/AppAssistant/mio-alertas.png){ width="420" }
  <figcaption>Mis alertas y recordatorios</figcaption>
</figure>

En **Lo que recuerdo de ti**:

- **Tu día en pocas palabras**: «llamo a clientes por la mañana y cierro pedidos por la tarde». Se guarda como nota tuya y lo usa para sugerirte cosas.
- **Tus notas**: lo que le pediste recordar («importes en euros, sin decimales»). Se borran una a una.
- **Lo que te he visto hacer**: las pantallas, listas y registros que abres a menudo.
- **Aprender de lo que hago** y **Sugerirme cosas («He visto que…»)**: los dos interruptores. **Borrar todo lo aprendido** lo borra (tus notas se quedan).
- **Pequeñas reacciones de Lowdy**: apagado de serie (apartado 11).

<figure markdown="span">
  ![Lo mío: lo que recuerdo de ti](../../docs_assets/images/AppAssistant/mio-sobre-ti.png){ width="420" }
  <figcaption>Lo que el asistente sabe de ti, y cómo apagarlo o borrarlo</figcaption>
</figure>

Lo aprendido es **solo tuyo**: nadie más lo lee, tampoco los administradores. Solo apunta lo que tu rol puede abrir.

### 9. «He visto que…»

Si abres lo mismo casi todos los días (4 de los últimos 14), al abrir el panel sale una tarjeta, **sin IA ni gasto**, con caminos que funcionan de verdad: recordártelo mañana a tu hora de siempre, avisarte cuando aparezcan nuevos, o guardar la lista como tuya. También **Ahora no** y **No vuelvas a sugerirlo**.

<figure markdown="span">
  ![He visto que...](../../docs_assets/images/AppAssistant/he-visto.png){ width="420" }
  <figcaption>Una costumbre convertida en recordatorio, alerta o lista guardada</figcaption>
</figure>

Solo sale con **Aprender de lo que hago** y **Sugerirme cosas** encendidos.

### 10. Tu día, tu semana y las listas guardadas

**Tu día** (botón al empezar, o la tarjeta de la mañana) resume, **sin IA ni gasto**: lo que te espera, lo que vence hoy, las alertas de hoy, el correo sin ver y las decisiones atrasadas. Los **lunes** añade **tu semana**: una frase con lo que hiciste la semana anterior comparado con la de antes. Con **Hoy / Ayer / Los dos / Semana** eliges qué ver. **Enséñamelo cada mañana** hace que salga solo.

<figure markdown="span">
  ![Tu día y tu semana](../../docs_assets/images/AppAssistant/tu-dia.png){ width="420" }
  <figcaption>Tu día y, los lunes, tu semana</figcaption>
</figure>

**Guardar como mío**, bajo una tabla o un panel de la respuesta, lo guarda como tuyo: queda en **Lo mío** y en tu menú, y se abre siempre recalculado con tus permisos. Con **Pedir al administrador que la publique** pides que lo vean otros.

<figure markdown="span">
  ![Guardar como mío](../../docs_assets/images/AppAssistant/guardar-mio.png){ width="420" }
  <figcaption>Una lista guardada como tuya</figcaption>
</figure>

**Mis paneles** reúne todas tus tarjetas guardadas (hasta 12), calculadas al abrirlas con lo que puedes ver hoy. La que tu rol ya no puede ver sale en gris con **Quitar**.

### 11. El panel y Lowdy

- **Ancho**: el panel crece con la pantalla. Arrastra su borde izquierdo (o usa las flechas) para ensancharlo o estrecharlo, hasta media ventana; **doble clic** vuelve al ancho de siempre. Se recuerda para tu usuario. En tableta estrecha la página sin taparla; en el móvil ocupa toda la pantalla.
- **Reacciones de Lowdy**: con **Pequeñas reacciones de Lowdy** encendido (Lo mío → Lo que recuerdo de ti), Lowdy reacciona de vez en cuando: curioso cuando llega una propuesta, contento al aplicarla. Como mucho una cada 30 segundos, nunca mientras escribes y ninguna si tienes el movimiento reducido. Con el panel cerrado, un **punto** en Lowdy avisa de que tienes alertas por mirar.

---

## Para el administrador

Todo está en **Entorno → Inteligencia artificial → Asistente (Lowdy)**: la página **Claves de IA y gasto**, con tres pestañas.

<figure markdown="span">
  ![Claves de IA y gasto](../../docs_assets/images/AppAssistant/clave.png)
  <figcaption>La clave de la aplicación: interruptor, uso del mes, nivel y créditos</figcaption>
</figure>

### 12. La clave y el nivel

- **Interruptor**: enciende o apaga el asistente para toda la instalación. Apagado, el botón dice que está desactivado temporalmente; lo guardado sigue funcionando.
- **La clave**: la que te da Ahora. Pégala, **Probar** y **Guardar clave**. Se guarda cifrada y no se vuelve a mostrar.
- **La pasarela es siempre la de Ahora**: su dirección va fija en la aplicación y no se configura.
- **El nivel** (fast, balanced, capable) **se compra y se cambia en el portal de Ahora**, no aquí. La pantalla enseña el nivel en uso, los que tiene la clave y, como nota, el modelo que hay detrás. Si la pasarela de Ahora cambia los niveles de la clave, la pantalla lo dice con la fecha.
- **Créditos comprados**: lo comprado y lo gastado de cada nivel saldrán aquí cuando el portal de Ahora lo comparta.
- Si se acaba el presupuesto de la clave, el panel lo dice a los usuarios: hay que ampliarlo en Ahora.
- **Probar la demostración**: respuestas inventadas para ver lo que hace, sin leer ni guardar nada y sin gastar. Solo para administradores.

### 13. Límites por rol y por persona

Pestaña **Límites**: quién puede usar el asistente y hasta cuánto. Es el único sitio donde se limita el gasto: no hay un tope mensual para toda la instalación ni un tope diario en los ajustes.

- **Límite de un rol** o **Límite de una persona**: un tope al mes, o **sin límite**. El de un rol lo comparten sus personas; el de una persona manda sobre el de su rol.
- Quien no tiene acceso ve el botón bloqueado.
- Arriba, cuántas personas lo tienen y cuántas están **cerca de su límite** (más del 80 %).

### 14. Aviso de uso fuera de lo normal

El ajuste **`AIAssistant_UnusualDaily`**: cuánto puede gastar una persona en un día, **en créditos**, antes de que se avise a los administradores, si además es al menos el triple de su día normal. **No limita nada**, solo avisa, una vez al día. `0` = sin aviso. Mientras el portal de Ahora no comparta sus propios créditos, cada crédito equivale a 1.000 tokens.

### 15. Temas y páginas fuera

| Ajuste | Qué hace |
|---|---|
| **`AIAssistant_BlockedTopics`** | Temas que el asistente no toma, uno por línea o separados por comas. Una pregunta, o la página desde la que se hace, que nombra uno se para **antes de que salga nada de la aplicación**. Los números de cuenta bancaria se paran siempre |
| **`AIAssistant_HiddenPages`** | Páginas (sus nombres, separados por comas) donde no sale la figura de Lowdy. ++ctrl+i++ sigue abriendo el asistente |
| **`AIAssistant_MailConfirmExternal`** | Un correo con adjuntos que sale de la empresa pide una confirmación más antes de enviarse (encendido de serie) |
| **`AIAssistant_SaveViews_Enabled`**, **`_Max`**, **`_Days`** | Si se puede guardar como mío, cuántos por persona (10) y a los cuántos días sin abrir se borran (90) |

Las alertas y los recordatorios están siempre disponibles, dentro de los permisos de cada persona: no hay ajuste para apagarlos.

### 16. El registro de preguntas

Pestaña **Preguntas**: cada pregunta, de quién, cuándo, cómo terminó (respondida, sin pasos, parada, rechazada, con error), qué hizo (propuestas, borradores de correo y su resultado: aplicada, deshecha, rechazada, enviado…), los tokens y el tiempo. Se puede bajar a fichero.

- Las preguntas y sus argumentos se guardan con los datos sensibles enmascarados (cuentas, documentos de identidad…). Los correos, la memoria de cada persona y las respuestas **no** se guardan.
- Se guardan los días de **`AIAssistant_LogActiveDays`** (90 de serie). El gasto se guarda aparte.
