---
title: "Method: projects.locations.environments.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/list?hl=zh-cn
---

列出项目中的环境。

### HTTP 请求

`GET https://notebooks.googleapis.com/v1/{parent}/environments`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。格式：`projects/{projectId}/locations/{location}` 必须对指定的资源 `parent` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.environments.list` |

### 查询参数

| 参数 |  |
| --- | --- |
| `pageSize` | `integer` 列表调用的最大返回大小。 |
| `pageToken` | `string` 之前返回的页面令牌，可用于从上一个结果继续列出。 |

### 请求正文

请求正文必须为空。

### 响应正文

列出环境的响应。

如果成功，响应正文将包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` Environment ``` |

| 字段 |  |
| --- | --- |
| `environments[]` | `object (Environment)` 返回的环境列表。 |
| `nextPageToken` | `string` 一种页面令牌，可用于在下一次列表调用中从上一次结果继续列出。 |
| `unreachable[]` | `string` 无法到达的位置。 |

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
