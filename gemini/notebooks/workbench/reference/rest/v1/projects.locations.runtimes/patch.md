---
title: "Method: projects.locations.runtimes.patch"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/patch?hl=zh-cn
---

更新笔记本运行时配置。

### HTTP 请求

`PATCH https://notebooks.googleapis.com/v1/{runtime.name}`

### 路径参数

| 参数 |  |
| --- | --- |
| `runtime.name` | `string` 仅限输出。运行时的资源名称。格式：`projects/{project}/locations/{location}/runtimes/{runtimeId}` |

### 查询参数

| 参数 |  |
| --- | --- |
| `updateMask` | `string (FieldMask format)` 必需。指定要更新的字段相对于 `Runtime` 的路径。例如，如需更改软件配置内核，`updateMask` 参数应指定为 `softwareConfig.kernels`，而 `PATCH` 请求正文应指定新值，如下所示： ``` { "softwareConfig":{ "kernels": [{ 'repository': 'gcr.io/deeplearning-platform-release/pytorch-gpu', 'tag': 'latest' }], } } ``` 目前，只能更新以下字段： - `softwareConfig.kernels` - `softwareConfig.post_startup_script` - `softwareConfig.custom_gpu_driver_path` - `softwareConfig.idle_shutdown` - `softwareConfig.idle_shutdown_timeout` - `softwareConfig.disable_terminal` - `labels` 这是完全限定字段名称的逗号分隔列表。示例：`"user.displayName,photo"`。 |
| `requestId` | `string` 幂等请求 UUID。 |

### 请求正文

请求正文包含一个 `Runtime` 实例。

### 响应正文

如果成功，则响应正文包含一个 `Operation` 实例。

### 授权范围

需要以下 OAuth 范围之一：

- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/notebooks`

如需了解详情，请参阅 [Authentication Overview](https://docs.cloud.google.com/docs/authentication?hl=zh-cn#authorization-gcp)。
