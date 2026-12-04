---
title: "Method: projects.locations.instances.setMachineType"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.instances/setMachineType?hl=zh-cn
---

更新单个实例的机器类型。

### HTTP 请求

`PATCH https://notebooks.googleapis.com/v1/{name}:setMachineType`

### 路径参数

| 参数 |  |
| --- | --- |
| `name` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 必须对指定的资源 `name` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.setMachineType` |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` { "machineType": string } ``` |

| 字段 |  |
| --- | --- |
| `machineType` | `string` 必需。[Compute Engine 机器类型](https://cloud.google.com/compute/docs/machine-resource?hl=zh-cn)。 |

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
