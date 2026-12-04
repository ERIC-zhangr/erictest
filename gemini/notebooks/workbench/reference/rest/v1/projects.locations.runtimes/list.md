---
title: "Method: projects.locations.runtimes.list"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/list?hl=zh-cn
---

列出给定项目和位置中的运行时。

### HTTP 请求

`GET https://notebooks.googleapis.com/v1/{parent}/runtimes`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。格式：`parent=projects/{projectId}/locations/{location}` 必须对指定的资源 `parent` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.runtimes.list` |

### 查询参数

| 参数 |  |
| --- | --- |
| `pageSize` | `integer` 列表调用的最大返回大小。 |
| `pageToken` | `string` 之前返回的页面令牌，可用于从上一个结果继续列出。 |
| `orderBy` | `string` 可选。对结果排序。受支持的值包括 "name"、"name desc" 或 ""（未排序）。 |
| `filter` | `string` 可选。列表过滤条件。 |

### 请求正文

请求正文必须为空。

### 响应正文

用于列出托管式笔记本运行时的响应。

如果成功，响应正文将包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` Runtime ``` |

| 字段 |  |
| --- | --- |
| `runtimes[]` | `object (Runtime)` 返回的运行时列表。 |
| `nextPageToken` | `string` 可用于在下一次列表调用中从上一次结果继续列出的页面令牌。 |
| `unreachable[]` | `string` 无法到达的位置。例如 `['us-west1', 'us-central1']`。ListRuntimesResponse 将仅包含运行时或无法访问的运行时， |

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
