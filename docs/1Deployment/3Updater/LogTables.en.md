# Keep the log tables tidy

!!! tip "This is a recommendation"
    It applies to any version. When updating, the configuration database **is backed up and restored under another name**: the more space the logs take, the longer it takes.

Flexygo keeps what happens in the configuration database: actions, errors, calls to the WebAPI… Some scheduled jobs delete the old records every day. Check that they are enabled and that you keep only the days you need.

## The updater warning

If a log table has more than **one million rows**, the [prerequisites](VersionManagement.md#prerequisites) say so. You can continue, but if the new version has to rebuild that table, the update may time out and fail. It is better to clean it first.

The limit is changed with the `UpdaterLogTableRowLimit` setting. With `0` it is not checked.

## Which job cleans each table

| What it keeps and in which table | Job that cleans it and setting with the days | Default days |
|---|---|---|
| What users do<br>`ActionsLog` | `ClearActionLog`<br>`ActionLogActiveDays` | 365 |
| Errors<br>`Error_Log` | `ClearErrorLog`<br>`ClearErrorLogDays` | 365 |
| Calls to the WebAPI<br>`WebAPI_Logs` | `ClearWebApiLog`<br>`ClearWebApiLogDays` | 365 |
| Imports<br>`Import_Settings_Log` | `ClearImportLog`<br>`ClearImportsLogDays` | 365 |
| Sent and pending emails<br>`Mails_Outbox` | `ClearMailOutbox`<br>`ClearMailOutboxDays` | 365 |
| Runs of the scheduled jobs<br>`Jobs_Log` | `ClearLogs`<br>`ClearOldLogDays` | 30 |
| Questions to ChatGPT<br>`ChatGPT_Logs` | `ChatGPTOdlLogs_Cleaner`<br>`ChatGPTLogActiveDays` | 30 |

## How to check it

1. In the administration area, open **Cron Jobs** and check that the jobs in the table are enabled and when they last ran.
2. In **Settings**, see how many days each one keeps. Lower the number if you do not need that many.
3. Wait for them to run before updating.

!!! warning "What is deleted cannot be recovered"
    Before lowering the days, check whether your company has to keep those records, above all `ActionsLog`, which says who did what. If nothing has been cleaned for a long time, lower the days little by little and out of hours: the first deletion can be large.
