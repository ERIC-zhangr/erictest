---
title: "Package google.cloud.common"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.common?hl=zh-cn
---

## 索引

- `OperationMetadata`（消息）

## OperationMetadata

表示长时间运行的操作的元数据。

| 字段 |  |
| --- | --- |
| `create_time` | `Timestamp` 仅供输出。操作的创建时间。 |
| `end_time` | `Timestamp` 仅供输出。操作完成运行的时间。 |
| `target` | `string` 仅限输出。由服务器定义的操作目标的资源路径。 |
| `verb` | `string` 仅限输出。操作执行的谓词的名称。 |
| `status_detail` | `string` 仅限输出。人类可读的操作状态（如果有）。 |
| `cancel_requested` | `bool` 仅限输出。标识用户是否已请求取消操作。已成功取消的操作具有 `google.longrunning.Operation.error` 值，且 `google.rpc.Status.code` 为 `1`（对应于 `Code.CANCELLED`）。 |
| `api_version` | `string` 仅限输出。用于启动操作的 API 版本。 |
