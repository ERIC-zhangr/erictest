---
title: "Method: projects.locations.instances.resizeDisk"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/resizeDisk?hl=zh-cn
---

将笔记本实例磁盘的大小调整为更高的容量。

### HTTP 请求

`POST https://notebooks.googleapis.com/v2/{notebookInstance}:resizeDisk`

### 路径参数

| 参数 |  |
| --- | --- |
| `notebookInstance` | `string` 必需。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 必须对指定的资源 `notebookInstance` 具有以下 [IAM](https://cloud.google.com/iam/docs/?hl=zh-cn) 权限才能进行授权： - `notebooks.instances.update` |

### 请求正文

请求正文中包含结构如下的数据：

| JSON 表示法 |
| --- |
| ``` BootDisk ``` |

| 字段 |  |
| --- | --- |
| 可调整大小的磁盘类型：启动磁盘或数据磁盘。以下是互斥字段的列表。在响应中，最多只能设置以下字段之一： |  |
| `bootDisk` | `object (BootDisk)` 必需。要调整大小的启动磁盘。系统将仅使用 diskSizeGb。 |
| `dataDisk` | `object (DataDisk)` 必需。要调整大小的数据磁盘。系统将仅使用 diskSizeGb。 |
| 互斥字段的结束。 |  |

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
