---
title: "ModelMonitoringAlertConfig"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelMonitoringAlertConfig?hl=zh-cn
---

The alert config for model monitoring.

Fields

`enableLogging`

`boolean`

Dump the anomalies to Cloud Logging. The anomalies will be put to json payload encoded from proto `ModelMonitoringStatsAnomalies`. This can be further synced to Pub/Sub or any other services supported by Cloud Logging.

`notificationChannels[]`

`string`

Resource names of the NotificationChannels to send alert. Must be of the format `projects/<project_id_or_number>/notificationChannels/<channelId>`

`alert`

`Union type`

The following is a list of mutually exclusive fields. At most one of the fields will be set in a response:

`emailAlertConfig`

`object (EmailAlertConfig)`

email alert config.

End of mutually exclusive fields.

| JSON representation |
| --- |
| ``` EmailAlertConfig ``` |

## EmailAlertConfig

The config for email alert.

Fields

`userEmails[]`

`string`

The email addresses to send the alert.

| JSON representation |
| --- |
| ``` { "userEmails": [ string ] } ``` |
