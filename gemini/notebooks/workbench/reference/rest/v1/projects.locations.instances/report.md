---
title: "Method: projects.locations.instances.report"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/report?hl=zh-cn
---

允许笔记本实例向 Notebooks API 服务器报告其最新的实例信息。服务器会将报告的信息合并到实例元数据存储区。请勿直接使用此方法。

### HTTP 请求

`POST https://notebooks.googleapis.com/v1/{name}:report`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` { "vmId": string, "metadata": { string: string, ... } } ``` |

| 字段 |  |
| --- | --- |
| `vmId` | `string` 必需。用于对虚拟机进行身份验证的虚拟机硬件令牌。[https://cloud.google.com/compute/docs/instances/verifying-instance-identity](https://cloud.google.com/compute/docs/instances/verifying-instance-identity?hl=zh-cn) |
| `metadata` | `map (key: string, value: string)` 向 Notebooks API 报告的元数据。这将合并到实例元数据存储区 包含一系列 `"key": value` 对的对象。示例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
