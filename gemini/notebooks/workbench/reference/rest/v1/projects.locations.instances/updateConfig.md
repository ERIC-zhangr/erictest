---
title: "Method: projects.locations.instances.updateConfig"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateConfig?hl=zh-cn
---

更新了笔记本实例配置。

### HTTP 请求

`PATCH https://notebooks.googleapis.com/v1/{name}:updateConfig`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 必须对指定的资源 `name` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.updateConfig` |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` InstanceConfig ``` |

| 字段 |  |
| --- | --- |
| `config` | `object (InstanceConfig)` 要更新的实例配置。 |

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。

## InstanceConfig

可更新的笔记本实例配置。

| JSON 表示法 |
| --- |
| ``` { "notebookUpgradeSchedule": string, "enableHealthMonitoring": boolean } ``` |

| 字段 |  |
| --- | --- |
| `notebookUpgradeSchedule` | `string` 采用世界协调时间 (UTC) 时区的 Cron 表达式，用于安排实例自动升级。请遵循 [cron 格式](https://en.wikipedia.org/wiki/Cron)。 |
| `enableHealthMonitoring` | `boolean` 验证核心内部服务是否正在运行。 |
