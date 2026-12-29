# Mantener al día las tablas de registros

!!! tip "Es una recomendación"
    Vale para cualquier versión. Al actualizar, la base de datos de configuración **se copia y se restaura con otro nombre**: cuanto más ocupen los registros, más tarda.

Flexygo guarda en la base de datos de configuración lo que va pasando: acciones, errores, llamadas a la WebAPI… Unas tareas programadas borran cada día lo antiguo. Comprueba que están activas y que guardas solo los días que necesitas.

## El aviso del actualizador

Si una tabla de registros pasa de **un millón de filas**, los [prerrequisitos](VersionManagement.md#prerrequisitos) lo avisan. Puedes continuar, pero si la versión nueva tiene que reconstruir esa tabla, la actualización puede agotar el tiempo de espera y fallar. Es mejor limpiarla antes.

El límite se cambia con el ajuste `UpdaterLogTableRowLimit`. Con `0` no se comprueba.

## Qué tarea limpia cada tabla

| Qué guarda y en qué tabla | Tarea que la limpia y ajuste con los días | Días por defecto |
|---|---|---|
| Las acciones de los usuarios<br>`ActionsLog` | `ClearActionLog`<br>`ActionLogActiveDays` | 365 |
| Los errores<br>`Error_Log` | `ClearErrorLog`<br>`ClearErrorLogDays` | 365 |
| Las llamadas a la WebAPI<br>`WebAPI_Logs` | `ClearWebApiLog`<br>`ClearWebApiLogDays` | 365 |
| Las importaciones<br>`Import_Settings_Log` | `ClearImportLog`<br>`ClearImportsLogDays` | 365 |
| Los correos enviados y pendientes<br>`Mails_Outbox` | `ClearMailOutbox`<br>`ClearMailOutboxDays` | 365 |
| Las ejecuciones de las tareas programadas<br>`Jobs_Log` | `ClearLogs`<br>`ClearOldLogDays` | 30 |
| Las preguntas a ChatGPT<br>`ChatGPT_Logs` | `ChatGPTOdlLogs_Cleaner`<br>`ChatGPTLogActiveDays` | 30 |

## Cómo revisarlo

1. En la administración, abre **Cron Jobs** y comprueba que las tareas de la tabla están activas y cuándo se ejecutaron por última vez.
2. En **Settings**, mira cuántos días guarda cada una. Baja el número si no necesitas tantos.
3. Espera a que se ejecuten antes de actualizar.

!!! warning "Lo que se borra no se recupera"
    Antes de bajar los días, comprueba si tu empresa tiene que conservar esos registros, sobre todo `ActionsLog`, que dice quién hizo qué. Si llevas mucho sin limpiar, baja los días poco a poco y fuera de horas: el primer borrado puede ser grande.
