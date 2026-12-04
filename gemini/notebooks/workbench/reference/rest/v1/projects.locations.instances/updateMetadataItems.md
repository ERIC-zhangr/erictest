---
title: "Method: projects.locations.instances.updateMetadataItems"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/updateMetadataItems?hl=zh-cn
---

为实例添加/更新元数据项。

### HTTP 请求

`PATCH https://notebooks.googleapis.com/v1/{name}:updateMetadataItems`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 必须对指定的资源 `name` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.updateConfig` |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` { "items": { string: string, ... } } ``` |

| 字段 |  |
| --- | --- |
| `items` | `map (key: string, value: string)` 要为实例添加/更新的元数据项。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### 响应正文

针对为实例添加/更改元数据项的请求做出的响应。

如果成功，响应正文将包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` { "items": { string: string, ... } } ``` |

| 字段 |  |
| --- | --- |
| `items` | `map (key: string, value: string)` 已添加到元数据或在元数据中更新的商品的映射。 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
