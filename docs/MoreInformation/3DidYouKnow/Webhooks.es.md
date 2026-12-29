# ¿Sabías que Flexygo dispone de webhooks?

Flexygo puede recibir eventos de servicios externos independientemente de su protocolo de transmisión.

Esta funcionalidad permite una integración segura con servicios de terceros. Por ejemplo, podemos usarlo para recibir de forma segura la notificación de cuando un usuario finaliza un pago y comenzar con el envío de un pedido.

![](../../docs_assets/images/DidYouKnow/Webhooks/1.png)

Flexygo también puede **avisar hacia fuera** cuando un registro cambia (webhooks de salida) y abrir decisiones a personas o roles: [Aprobaciones, tareas humanas y webhooks de salida](../../Help/Programming/ApprovalsAndWebhooks.md).

## Comprobar una solicitud firmada <span class="fh-version-tag" title="Disponible desde la versión 10.1">10.1+</span> { #signed-101 }

Para validar la firma en el proceso receptor, utiliza los datos originales de la petición. Flexygo conserva el cuerpo y los archivos recibidos. Revisa el resultado del proceso y los avisos o errores que devuelve la respuesta. A un usuario invitado se le ocultan las trazas y las rutas internas del servidor.
