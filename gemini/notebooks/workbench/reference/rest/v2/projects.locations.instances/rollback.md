---
title: "Method: projects.locations.instances.rollback"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/rollback?hl=zh-cn
---

将笔记本实例回滚到上一个版本。

### HTTP 请求

`POST https://notebooks.googleapis.com/v2/{name}:rollback`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 必须对指定的资源 `name` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.rollback` |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` { "targetSnapshot": string, "revisionId": string } ``` |

| 字段 |  |
| --- | --- |
| `targetSnapshot` | `string` 必需。用于回滚的快照。示例：“projects/test-project/global/snapshots/krwlzipynril”。 |
| `revisionId` | `string` 必需。仅限输出。修订版本 ID |

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
