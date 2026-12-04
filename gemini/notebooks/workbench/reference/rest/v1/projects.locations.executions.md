---
title: "REST Resource: projects.locations.executions"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.executions?hl=zh-cn
---

## 资源：Execution

单个已执行笔记本的定义。

| JSON 表示法 |
| --- |
| ``` ExecutionTemplate ``` |

| 字段 |  |
| --- | --- |
| `executionTemplate` | `object (ExecutionTemplate)` 执行元数据，包括名称、硬件规格、区域、标签等。 |
| `name` | `string` 仅限输出。执行的资源名称。格式：`projects/{projectId}/locations/{location}/executions/{executionId}` |
| `displayName` | `string` 仅限输出。用于界面目的的名称。名称只能包含字母数字字符和下划线“_”。 |
| `description` | `string` 相应执行的简要说明。 |
| `createTime` | `string (Timestamp format)` 仅限输出。执行实例化时间。 采用 RFC 3339 标准，生成的输出将始终进行 Z 规范化（即转换为 UTC 零时区格式并在末尾附加 Z），并使用 0、3、6 或 9 个小数位。不带“Z”的偏差时间也是可以接受的。示例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | `string (Timestamp format)` 仅限输出。上次更新执行的时间。 采用 RFC 3339 标准，生成的输出将始终进行 Z 规范化（即转换为 UTC 零时区格式并在末尾附加 Z），并使用 0、3、6 或 9 个小数位。不带“Z”的偏差时间也是可以接受的。示例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `state` | `enum (State)` 仅限输出。底层 AI Platform 作业的状态。 |
| `outputNotebookFile` | `string` 相应执行生成的输出笔记本文件 |
| `jobUri` | `string` 仅限输出。用于执行笔记本的外部作业的 URI。 |

### 州

底层 AIP 作业的状态的枚举说明。

| 枚举 |  |
| --- | --- |
| `STATE_UNSPECIFIED` | 未指定作业状态。 |
| `QUEUED` | 作业刚刚创建完毕，尚未开始处理。 |
| `PREPARING` | 服务正在准备执行作业。 |
| `RUNNING` | 作业正在处理中。 |
| `SUCCEEDED` | 作业已成功完成。 |
| `FAILED` | 作业失败。`errorMessage` 应包含失败详细信息。 |
| `CANCELLING` | 正在取消作业。`errorMessage` 应描述取消的原因。 |
| `CANCELLED` | 作业已取消。`errorMessage` 应描述取消的原因。 |
| `EXPIRED` | 作业已过期（与 Vertex AI 作业相关） |
| `INITIALIZING` | 正在创建执行。 |

| ## 方法 |  |
| --- | --- |
| ### `create` | 在给定的项目和位置中创建新的执行。 |
| ### `delete` | 删除执行 |
| ### `get` | 获取执行的详细信息 |
| ### `list` | 列出给定项目和位置中的执行 |
