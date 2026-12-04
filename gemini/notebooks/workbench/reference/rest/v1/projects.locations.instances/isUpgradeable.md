---
title: "Method: projects.locations.instances.isUpgradeable"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/isUpgradeable?hl=zh-cn
---

检查笔记本实例是否可升级。

### HTTP 请求

`GET https://notebooks.googleapis.com/v1/{notebookInstance}:isUpgradeable`

### 路径参数

| 参数 |  |
| --- | --- |
| `notebookInstance` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 必须对指定的资源 `notebookInstance` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.checkUpgradability` |

### 查询参数

| 参数 |  |
| --- | --- |
| `type` | `enum (UpgradeType)` 可选。可选的 UpgradeType。设置此字段将搜索其他计算映像以升级此实例。 |

### 请求正文

请求正文必须为空。

### 响应正文

用于检查笔记本实例是否可升级的响应。

如果成功，响应正文将包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` { "upgradeable": boolean, "upgradeVersion": string, "upgradeInfo": string, "upgradeImage": string } ``` |

| 字段 |  |
| --- | --- |
| `upgradeable` | `boolean` 实例是否可以升级。 |
| `upgradeVersion` | `string` 如果调用升级端点，此实例将升级到的版本。只有在 field upgradeable 为 true 时，系统才会填充此字段。 |
| `upgradeInfo` | `string` 有关升级的其他信息。 |
| `upgradeImage` | `string` 如果调用升级端点，此实例将升级为的新映像自链接。只有在 field upgradeable 为 true 时，系统才会填充此字段。 |

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
