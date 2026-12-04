---
title: "Method: projects.locations.environments.create"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.environments/create?hl=zh-cn
---

创建新环境。

### HTTP 请求

`POST https://notebooks.googleapis.com/v1/{parent}/environments`

### 路径参数

| 参数 |  |
| --- | --- |
| `parent` | `string` 必需。格式：`projects/{projectId}/locations/{location}` 必须对指定的资源 `parent` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.environments.create` |

### 查询参数

| 参数 |  |
| --- | --- |
| `environmentId` | `string` 必需。相应环境的用户定义的唯一 ID。`environmentId` 的长度必须为 1 至 63 个字符，且仅可包含小写字母、数字字符和短划线。第一个字符必须是小写字母，最后一个字符不能是短划线。 |

### 请求正文

请求正文包含一个 `Environment` 实例。

### 响应正文

如果成功，响应正文将包含一个新创建的 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
