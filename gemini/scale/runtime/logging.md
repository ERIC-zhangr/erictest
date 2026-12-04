---
title: "设置日志记录"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging?hl=zh-cn
---

日志记录对于了解和调试代理的行为至关重要。将代理部署到 Agent Runtime 后，您可以使用 Cloud Logging 跟踪活动、监控执行情况和优化性能。本文档介绍了用于为代理写入和查看日志的方法。

如需在代理部署到 Agent Runtime 时使用代理中的 [Cloud Logging](https://docs.cloud.google.com/logging/docs?hl=zh-cn)，请使用以下方法之一：

- **`stdout` 或 `stderr`**：默认情况下（无需任何额外设置），写入 stdout 和 stderr 的日志将分别路由到日志 ID `reasoning_engine_stdout` 和 `reasoning_engine_stderr`。限制是它们必须是文本。
- **Python 日志记录**：内置的 Python 日志记录器可以与 Cloud Logging 集成。与写入 stdout 或 stderr 相比，此方法支持结构化日志，并且只需进行最少的设置。
- **Cloud Logging 客户端**：用户可以写入结构化日志，并完全控制日志记录器（例如，设置 `logName` 和资源类型）。

> **注意**： Cloud Logging 不支持 Agent Runtime 的子资源，例如 [Agent Platform 会话](../sessions.md)、[Agent Platform 记忆库](../memory-bank.md)、[代码执行](../sandbox/code-execution-overview.md)和[示例库](../../optimize/example-store/overview.md)。

## 为代理写入日志

为代理写入日志时，请确定以下内容：

- [**严重程度**](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry?hl=zh-cn#LogSeverity)：例如信息、警告、错误
- **载荷**：日志的内容（例如文本或 JSON）
- **其他字段**：用于在日志之间进行关联（例如跟踪记录/span、标记、标签）

例如，在[开发代理](../../build/runtime/create-an-agent.md)时，记录每个查询的输入内容：

### stdout 或 stderr

```python
from typing import Dict

class MyAgent:

    def set_up(self):
        # No set up required. The logs from stdout and stderr are routed to
        # `reasoning_engine_stdout` and `reasoning_engine_stderr` respectively.
        pass

    def query(self, input: Dict):
        import sys

        print(
            f"input: {input}",
            file=sys.stdout,  # or sys.stderr
        )
```

### Python 日志记录

```python
from typing import Dict

class MyAgent:

    def set_up(self):
        import os
        import google.cloud.logging

        self.logging_client = google.cloud.logging.Client(project="PROJECT_ID")
        self.logging_client.setup_logging(
            name="LOG_ID",  # the ID of the logName in Cloud Logging.
            resource=google.cloud.logging.Resource(
                type="aiplatform.googleapis.com/ReasoningEngine",
                labels={
                    "location": "LOCATION",
                    "resource_container": "PROJECT_ID",
                    "reasoning_engine_id": os.environ.get("GOOGLE_CLOUD_AGENT_ENGINE_ID", ""),
                },
            ),
        )

    def query(self, input: Dict):
        import logging
        import json

        logging_extras = {
            "labels": {"foo": "bar"},
            "trace": "TRACE_ID",
        }

        logging.info( # or .warning(), .error()
            json.dumps(input),
            extra=logging_extras,
        )
```

### Cloud Logging 客户端

```python
from typing import Dict

class MyAgent:

    def set_up(self):
        import os
        import google.cloud.logging

        self.logging_client = google.cloud.logging.Client(project="PROJECT_ID")
        self.logger = self.logging_client.logger(
            name="LOG_ID",  # the ID of the logName in Cloud Logging.
            resource=google.cloud.logging.Resource(
                type="aiplatform.googleapis.com/ReasoningEngine",
                labels={
                    "location": "LOCATION",
                    "resource_container": "PROJECT_ID",
                    "reasoning_engine_id": os.environ.get("GOOGLE_CLOUD_AGENT_ENGINE_ID", ""),
                },
            ),
        )

    def query(self, input: Dict):
        logging_extras = {
            "labels": {"foo": "bar"},
            "trace": "TRACE_ID",
        }

        self.logger.log_struct(
            input,
            severity="INFO",  # or "DEBUG", "WARNING", "ERROR", "CRITICAL"
            **logging_extras,
        )
```

当代理[部署](deploy-an-agent.md)并[查询](use-an-agent.md#sdk)时，它会生成日志条目。例如，以下代码：

```python
remote_agent = agent_engines.create(
    MyAgent(),
    requirements=["cloudpickle==3", "google-cloud-logging"],
)

remote_agent.query(input={"hello": "world"})
```

生成类似于以下内容的日志条目：

### stdout 或 stderr

```
{
  "insertId": "67a3bb3b000cc2df444361ab",
  "textPayload": "input: {'hello': 'world'}",
  "resource": {
    "type": "aiplatform.googleapis.com/ReasoningEngine",
    "labels": {
      "location": "LOCATION",
      "resource_container": "PROJECT_ID",
      "reasoning_engine_id": "RESOURCE_ID"
    }
  },
  "timestamp": "2025-02-05T19:25:47.836319Z",
  "logName": "projects/PROJECT_ID/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout",  # or `*_stderr`
  "receiveTimestamp": "2025-02-05T19:25:47.842550772Z"
}
```

### Python 日志记录

```
{
  "insertId": "1ek9a2jfqh777z",
  "jsonPayload": {"hello": "world"},
  "resource": {
    "type": "aiplatform.googleapis.com/ReasoningEngine",
    "labels": {
      "location": "LOCATION",
      "resource_container": "PROJECT_ID",
      "reasoning_engine_id": "RESOURCE_ID",
    }
  },
  "timestamp": "2025-02-05T20:30:19.348067Z",
  "severity": "INFO",
  "labels": {
    "foo": "bar",
    "python_logger": "root",
  },
  "logName": "projects/PROJECT_ID/logs/LOG_ID",
  "trace": "TRACE_ID",
  "receiveTimestamp": "2025-01-30T21:38:50.776813191Z"
}
```

### Cloud Logging 客户端

```
{
  "insertId": "1ek9a2jfqh777z",
  "jsonPayload": {"hello": "world"},
  "resource": {
    "type": "aiplatform.googleapis.com/ReasoningEngine",
    "labels": {
      "location": "LOCATION",
      "resource_container": "PROJECT_ID",
      "reasoning_engine_id": "RESOURCE_ID",
    }
  },
  "timestamp": "2025-01-30T21:38:50.776813191Z",
  "severity": "INFO",
  "labels": {"foo": "bar"},
  "logName": "projects/PROJECT_ID/logs/LOG_ID",
  "trace": "TRACE_ID",
  "receiveTimestamp": "2025-01-30T21:38:50.776813191Z"
}
```

## 查看代理的日志

您可以使用 [Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface?hl=zh-cn) 查看日志条目：

1. 如需获得在**Logs Explorer**中查看日志的权限，请让您的管理员为您授予项目的[Logs Viewer](https://docs.cloud.google.com/logging/docs/access-control?hl=zh-cn#logging.viewer)角色 (`roles/logging.viewer`)。
2. 在 Google Cloud 控制台中前往 **Logs Explorer**。

   [转到日志浏览器](https://console.cloud.google.com/logs/query?hl=zh-cn)
3. 选择页面顶部的 Google Cloud 项目（对应于 `PROJECT_ID`）。
4. 在**资源类型**中，选择 **Gemini Enterprise Agent Platform 推理引擎**。

对于基于代理开发套件的代理，您还可以在 Google Cloud 控制台中使用 [Agent Runtime 信息中心](manage-deployed-agents.md#view-metrics)查看代理的日志。

### 运行时查询

您可以在 Cloud Logging 中按[已部署的代理](deploy-an-agent.md)的每个[支持的操作](use-a-custom-agent.md#supported-operations)过滤日志。
为此，请根据每个操作查询的底层 REST 端点过滤日志：

- `POST /api/reasoning_engine`：针对同步和[异步](../../build/runtime/create-a-custom-agent.md#async-query)方法发出的查询。
- `POST /api/stream_reasoning_engine`：针对向[流式传输](../../build/runtime/create-a-custom-agent.md#streaming-responses)和[异步流式传输](../../build/runtime/create-a-custom-agent.md#async-stream-responses)方法发出的查询。
- `POST /api/bidi_reasoning_engine`：针对 [双向流式传输](bidirectional-streaming.md)方法发出的查询。

[运行时查询](use-a-custom-agent.md#query-operations)会根据已部署智能体的支持的操作列表中的 `api_mode` 字段路由到 REST 端点。

### 构建查询

您可以使用 Logs Explorer 逐步[构建查询](https://docs.cloud.google.com/logging/docs/view/building-queries?hl=zh-cn)。查询通常基于以下考虑因素构建：

- **时间轴**：用于根据时间搜索相关日志条目
- **范围**：用于根据规范属性搜索相关日志条目

  - **资源**：将其与项目中的其他类型资源区分开来。

    - `type`：在 Logs Explorer 中显示为“Gemini Enterprise Agent Platform Reasoning Engine”，在日志条目中显示为 `"aiplatform.googleapis.com/ReasoningEngine"`。
    - `labels`：对于位置 (`LOCATION`)、项目 `PROJECT_ID` 和资源 `RESOURCE_ID`。

  - **logName**：日志条目所属的日志：

    - 构建时的日志条目的日志 ID 为 `reasoning_engine_build`。
    - `stdout` 和 `stderr` 的日志条目分别具有日志 ID `reasoning_engine_stdout` 和 `reasoning_engine_stderr`。
    - 来自 Python 日志记录或 Cloud Logging 客户端的日志条目将具有基于[为代理写入日志](../../index.md#write-logs)中的代码的自定义日志 ID。

  - **跟踪记录**和 **span**：用于[跟踪查询](tracing.md)时的日志。
  - **严重程度**：日志条目的严重程度。
  - **insertId**：日志条目的唯一标识符。

- **标签**：键值对映射，用于提供有关日志条目的其他信息。这些标签可以是用户定义的，也可以是系统定义的，可用于对日志进行分类，并在 Logs Explorer 中更轻松地搜索日志。
- **载荷**：日志条目的内容。

以下示例展示了如何使用 `RESOURCE_ID` [查询](https://docs.cloud.google.com/logging/docs/view/logging-query-language?hl=zh-cn)已部署代理的所有 `INFO` 日志：

```
resource.labels.reasoning_engine_id=RESOURCE_ID AND
severity=INFO
```

您可以在 Logs Explorer 中查看该日志：

```
https://https://console.cloud.google.com/logs/query;query=severity%3DINFO%0Aresource.labels.reasoning_engine_id%3D%22RESOURCE_ID%22;duration=DURATION?project=PROJECT_ID
```

其中，查询已进行适当的网址编码，其他参数如下所示：

- `DURATION`：例如，`PT30M` 表示过去 30 分钟（或 `PT10M` 表示过去 10 分钟），以及
- `PROJECT_ID`： Google Cloud 项目。

如需了解详情，请参阅[使用 Logging 查询语言构建和保存查询](https://docs.cloud.google.com/logging/docs/view/building-queries?hl=zh-cn)。

> **注意**：Logs Explorer 不支持汇总操作，例如统计包含特定格式模式的日志条目数。如需了解涵盖聚合操作等内容的高级查询，请参阅[查询代理的日志](../../index.md#query-logs)。

## 查询代理的日志

如需以程序化方式查询日志，有两种常见选择：

- **结构化查询语言 (SQL)**。借助 [Log Analytics](https://docs.cloud.google.com/logging/docs/log-analytics?hl=zh-cn)，您可以查询[日志视图](https://docs.cloud.google.com/logging/docs/logs-views?hl=zh-cn)或[分析视图](https://docs.cloud.google.com/logging/docs/analyze/about-analytics-views?hl=zh-cn)。

  - [日志视图](https://docs.cloud.google.com/logging/docs/logs-views?hl=zh-cn)具有固定架构，对应于[日志条目](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry?hl=zh-cn)。
  - [分析视图](https://docs.cloud.google.com/logging/docs/analyze/create-and-manage-analytics-views?hl=zh-cn)的架构基于 SQL 查询的结果。

- **Python**。通过与您的编程语言（在本例中为 Python）对应的[客户端库](https://docs.cloud.google.com/logging/docs/reference/libraries?hl=zh-cn)调用 Cloud Logging API。

### Python

```python
from google.cloud import logging

logging_client = logging.Client(project="PROJECT_ID")
logger = logging_client.logger("LOG_ID")  # E.g. "logging_client"
print("Listing entries for logger {}:".format(logger.name))
for entry in logger.list_entries(
    filter_="resource.labels.reasoning_engine_id=RESOURCE_ID"  # Optional
):
    timestamp = entry.timestamp.isoformat()
    print("* {}: {}".format(timestamp, entry.payload))
```

每个 `entry` 都将对应于一个 [`LogEntry`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry?hl=zh-cn)。
如需详细了解 `logger.list_entries` 的输入参数，请参阅 [API 参考文档](https://docs.cloud.google.com/python/docs/reference/logging/latest/client?hl=zh-cn#listentries-resourcenamesnone-filternone-orderbynone-maxresultsnone-pagesizenone-pagetokennone)。

### SQL

[日志视图](https://docs.cloud.google.com/logging/docs/logs-views?hl=zh-cn)：

```sql
SELECT *
FROM `PROJECT_ID.LOCATION.BUCKET_ID.LOG_VIEW_ID`
```

[分析视图](https://docs.cloud.google.com/logging/docs/analyze/about-analytics-views?hl=zh-cn)：

```sql
SELECT *
FROM `analytics_view.PROJECT_ID.LOCATION.ANALYTICS_VIEW_ID`
```
