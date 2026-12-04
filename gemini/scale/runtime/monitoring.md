---
title: "设置监控"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring?hl=zh-cn
---

Agent Runtime 会自动收集和处理已部署代理的运营指标。您可以使用这些指标了解代理的性能和运行状况，而无需进行手动配置。

本文档介绍了如何在
Google Cloud 控制台中查看内置指标、创建自定义指标和设置提醒，以监控 Agent Runtime 中的代理。如需进行高级监控，您还可以使用
PromQL 或 Cloud Monitoring API 查询指标。

## 概览

您可以通过 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs?hl=zh-cn) 使用 Agent Runtime，而无需进行
任何额外的设置或配置。系统会自动收集内置代理指标，并在控制台的
Cloud Monitoring 页面中直观呈现这些指标。
Google Cloud

### 支持的内置指标

以下代理指标受支持，并与 Agent Runtime 受监控的资源
[`aiplatform.googleapis.com/ReasoningEngine`](https://docs.cloud.google.com/monitoring/api/resources?hl=zh-cn#tag_aiplatform.googleapis.com/ReasoningEngine)相关联：

- 请求数
- 请求延迟时间
- 容器 CPU 分配时间
- 容器内存分配时间

如需详细了解指标类型、单位、标签以及延迟时间和
采样周期，请参阅 [AI Platform 指标的完整列表](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b?hl=zh-cn#gcp-aiplatform)
。

#### ADK 遥测指标

对于版本 >= 2.6.0 的基于智能体开发套件 (ADK) 的智能体，`GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY` 会启用其他内置指标，这些指标符合 OpenTelemetry 的 [生成式 AI 语义惯例](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-metrics.md)。

这些指标会作为用户定义的指标导出到 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs?hl=zh-cn)，位于 [设置 项目部分设置的项目 Google Cloud 下](../../build/runtime/setup.md#project)。该环境变量还会启用跟踪记录和日志（请参阅[为代理写入跟踪记录](tracing.md#write-traces)）。

## 查看代理的指标

您可以在 Google Cloud 控制台中使用 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-explorer?hl=zh-cn) 查看代理内置指标：

1. 如需获得在 **Metrics Explorer** 中查看指标的权限，请让您的管理员为您授予项目的 [Monitoring Viewer](https://docs.cloud.google.com/monitoring/access-control?hl=zh-cn#monitoring.viewer) 角色 (`roles/monitoring.viewer`)。
2. 在 Google Cloud 控制台中前往 **Metrics Explorer**：

   [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
3. 选择您的 Google Cloud 项目。
4. 点击**选择一个指标** 以打开搜索栏。
5. 在搜索栏中输入 **Gemini Enterprise Agent Platform Reasoning Engine** ，然后点击 **Gemini Enterprise Agent Platform Reasoning Engine** 。
6. 点击 **Reasoning_engine** 指标类别，然后点击一个指标，例如**请求数** 。
7. 您可以选择设置其他标签过滤条件、汇总元素并调整时间范围。

默认情况下，Metrics Explorer 中针对**请求数** 指标的图表会按默认时间间隔校准数据点，并以每秒请求数（一种速率指标）的形式绘制数据点。

> **注意** ：标签分为资源标签（对所有指标通用，例如 `resource_container`、`location`、`reasoning_engine_id`）或指标
> 标签（特定于各个指标，例如适用于
> **请求数**指标的 `response_code`）。如需详细了解标签，请参阅
> [指标模型的组成部分](https://docs.cloud.google.com/monitoring/api/v3/metric-model?hl=zh-cn)。

对于基于 Agent Development Kit 的代理，您还可以在 Google Cloud 控制台中使用
[Agent Runtime 信息中心](manage-deployed-agents.md#view-metrics)查看代理的指标。

## 查询代理的指标

您还可以通过 [Prometheus 查询语言 (PromQL)](https://docs.cloud.google.com/monitoring/promql?hl=zh-cn) 或 [Cloud Monitoring v3 API](https://docs.cloud.google.com/monitoring/api/v3?hl=zh-cn) 查询指标。PromQL 在指标过滤、汇总和转换方面提供了更多选项，而 Cloud Monitoring API 可让您以编程方式列出和查询所有原始数据点。

### 使用 PromQL 查询指标

您可以使用 PromQL 按自定义时间间隔校准和汇总数据点，并以绝对请求数（而非每秒请求数）的形式绘制转换后的数据点。以下示例按 Agent Engine 实例 ID (`RESOURCE_ID`) 和响应代码 (`RESPONSE_CODE`) 过滤数据：

> **注意：**在适用于 Metrics Explorer 的 PromQL 查询中，默认时间间隔由 `${__interval}` 表示，并会根据时间范围自动配置。`${__interval}` 的值与所选时间范围成正比。如果您针对较长的时间段查询指标，系统会将 `${__interval}` 的值动态配置为较大的值。如需详细了解时序校准，请参阅[校准：序列内正则化](https://docs.cloud.google.com/monitoring/api/v3/aggregation?hl=zh-cn#alignment-intro)。

```promql
sum_over_time(
  increase(
      aiplatform_googleapis_com:reasoning_engine_request_count{
          monitored_resource='aiplatform.googleapis.com/ReasoningEngine',
          reasoning_engine_id='RESOURCE_ID',
          response_code='RESPONSE_CODE'
      }
      [10m]
  )
  [10m:10m]
)
```

您可以计算标记有特定错误响应代码（例如 `500`）的请求数与请求总数的比率（失败请求的百分比），从而查询“错误率”：

```promql
sum_over_time(
  sum(
    rate(
      aiplatform_googleapis_com:reasoning_engine_request_count{
        monitored_resource='aiplatform.googleapis.com/ReasoningEngine',
        reasoning_engine_id='RESOURCE_ID',
        response_code='500'
      }
      [10m]
    )
  )
  [10m:10m]
)
/
sum_over_time(
  sum(
    rate(
      aiplatform_googleapis_com:reasoning_engine_request_count{
        monitored_resource='aiplatform.googleapis.com/ReasoningEngine',
        reasoning_engine_id='RESOURCE_ID',
      }
      [10m]
    )
  )
  [10m:10m]
)
```

如需了解比率指标方面的最佳实践和限制，请参阅[关于指标比率](https://docs.cloud.google.com/monitoring/charts/metric-ratios?hl=zh-cn)。如需查看如何为错误率指标设置提醒的示例，请参阅 [JSON 格式的政策示例](https://docs.cloud.google.com/monitoring/alerts/policies-in-json?hl=zh-cn)。

### 使用 Cloud Monitoring API 查询指标

您可以使用 Cloud Monitoring API 执行以下操作：

- 获取 Agent Runtime 受监控的资源定义
- 列出可用的代理指标定义
- 查询 `request_count` 的时序数据

所有代理指标都与 Agent Platform
受监控的资源
[`aiplatform.googleapis.com/ReasoningEngine`](https://docs.cloud.google.com/monitoring/api/resources?hl=zh-cn#tag_aiplatform.googleapis.com/ReasoningEngine)相关联。

您可以通过
[APIs Explorer](https://docs.cloud.google.com/monitoring/api/apis-explorer?hl=zh-cn)、特定于语言的客户端
库或命令行调用这些 API。如需了解如何通过 API Explorer 和客户端库读取指标，请参阅相应的[文档](https://docs.cloud.google.com/monitoring/custom-metrics/reading-metrics?hl=zh-cn)。以下示例演示了在命令行（更具体地说是 `curl` 工具）中的用法。

> **提示：**使用 `curl` 调用 API 时，您需要对请求进行身份验证。如需了解详情，请参阅[使用 REST 时进行身份验证](https://docs.cloud.google.com/docs/authentication/rest?hl=zh-cn)。可能会用到以下 shell 别名：
> `$ alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'`.

#### 获取 Agent Platform 受监控的资源定义

以下命令使用 [`projects.monitoredResourceDescriptors`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.monitoredResourceDescriptors?hl=zh-cn) 检索受监控的资源定义，以及
可用于过滤的所有可用标签：

```bash
gcurl https://monitoring.googleapis.com/v3/projects/PROJECT_ID/monitoredResourceDescriptors/aiplatform.googleapis.com/ReasoningEngine
```

标签应包含 `resource_container`、`location` 和 `reasoning_engine_id`。

#### 列出可用的代理指标定义

以下命令使用 [`projects.metricDescriptors`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.metricDescriptors?hl=zh-cn) 检索 Agent Platform 的所有指标和标签过滤条件：

```bash
gcurl https://monitoring.googleapis.com/v3/projects/PROJECT_ID/metricDescriptors?filter='metric.type=starts_with("aiplatform.googleapis.com/reasoning_engine")'
```

结果应包含以下指标的定义及其特定标签：

- `aiplatform.googleapis.com/reasoning_engine/request_count`
- `aiplatform.googleapis.com/reasoning_engine/request_latencies`
- `aiplatform.googleapis.com/reasoning_engine/cpu/allocation_time`
- `aiplatform.googleapis.com/reasoning_engine/memory/allocation_time`

#### 查询 `request_count` 的时序数据

您可以将 [`projects.timeSeries.list`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.timeSeries?hl=zh-cn) 与 `interval`、`filter` 和 `aggregation` 等参数搭配使用，以查询时序数据。

以下示例展示了如何查询特定代理实例在特定时间窗口内的 `request_count` 指标的原始数据点：

> **注意：**某些字符需要进行网址编码。

```bash
gcurl https://monitoring.googleapis.com/v3/projects/PROJECT_ID/timeSeries?filter='metric.type="aiplatform.googleapis.com/reasoning_engine/request_count"%20AND%20resource.labels.reasoning_engine_id="RESOURCE_ID"&interval.endTime=2025-03-26T11:00:0.0-08:00&interval.startTime=2025-03-26T10:00:0.0-08:00'
```

替换以下内容：

- `PROJECT_ID`：您的 Google Cloud 项目 ID。
- `RESOURCE_ID`：Agent Platform 实例 ID。这不是必需的。您可以在同一项目内跨多个 Agent Platform 实例进行查询。
- `interval.startTime` 和 `interval.endTime`：时间间隔的开始时间（含）和结束时间（不含），采用 RFC 3339 格式。例如，`"2025-03-26T11:22:33Z"` 表示世界协调时间 (UTC)，`"2025-03-26T11:22:33-08:00"` 表示太平洋标准时间 (PST)。如需查看完整定义和更多示例，请参阅 [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339)。

您应该会收到类似如下所示的响应：

```json
{
  "timeSeries": [
    {
      "metric": {
        "labels": {
          "response_code": "200",
          "response_code_class": "2xx"
        },
        "type": "aiplatform.googleapis.com/reasoning_engine/request_count"
      },
      "resource": {
        "type": "aiplatform.googleapis.com/ReasoningEngine",
        "labels": {
          "reasoning_engine_id": "RESOURCE_ID",
          "location": "LOCATION",
          "project_id": "PROJECT_ID"
        }
      },
      "metricKind": "DELTA",
      "valueType": "INT64",
      "points": [
        {
          "interval": {
            "startTime": "2025-03-26T18:55:27.001Z",
            "endTime": "2025-03-26T18:56:27Z"
          },
          "value": {
            "int64Value": "25"
          }
        },
        {
          "interval": {
            "startTime": "2025-03-26T18:54:27.001Z",
            "endTime": "2025-03-26T18:55:27Z"
          },
          "value": {
            "int64Value": "36"
          }
        }
        // ... more data points ...
      ]
    }
    // ... potentially more time series with other response codes ...
  ],
  "unit": "1"
}
```

如需详细了解响应格式，请参阅 [`projects.timeSeries.list`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.timeSeries/list?hl=zh-cn#body.response_body)。

## 为代理创建自定义指标

如果内置代理指标无法满足您的特定应用场景，您可以定义自定义指标。您可以使用以下方法创建自定义指标：

- [基于日志的指标](https://docs.cloud.google.com/logging/docs/logs-based-metrics?hl=zh-cn)：观察大量日志条目中的趋势和模式。
- [用户定义的指标](https://docs.cloud.google.com/monitoring/custom-metrics?hl=zh-cn)：不是由 Google Cloud定义的指标，例如用于捕获特定于应用的数据或客户端系统数据的指标。

### 基于日志的指标

以下步骤演示了如何为示例工作流创建和使用基于日志的指标 (`tool_calling_count`)，在该工作流中，多个代理会调用多个工具，而您希望统计工具调用次数：

1. 指定您的工具在每次被调用时写入日志条目。例如 `"tool-\<tool-id\> invoked by agent-\<agent-id\>"`。
2. 通过 Google Cloud 控制台创建新的基于日志的计数器类型指标：

  1. 在 Google Cloud 控制台中前往**基于日志的指标**页面：

     [转到“基于日志的指标”](https://console.cloud.google.com/logs/metrics?hl=zh-cn)
  2. 在**用户定义的指标**部分中，点击**创建指标**。此时会显示**创建基于日志的指标**窗格。
  3. 对于**指标类型**，选择**计数器**
  4. 在**详细信息**部分中，输入**基于日志的指标名称**。例如 `tool_calling_count`。（可选）输入**说明**和**单位**。
  5. 在**过滤器选择**部分中，执行以下操作：

    1. 在**选择项目或日志存储桶**下拉列表中，选择**项目日志**
    2. 在**构建过滤条件**字段中，使用[日志记录查询语言](https://docs.cloud.google.com/logging/docs/view/logging-query-language?hl=zh-cn)输入日志过滤条件。例如：

       ```sql
       resource.type="aiplatform.googleapis.com/ReasoningEngine"
       resource.labels.reasoning_engine_id="RESOURCE_ID"
       textPayload =~ "tool-\d+ invoked by agent-\d+" -- assuming both tool and agent IDs are numeric
       ```

  6. 对于**标签**部分，通过点击**添加标签**按钮来添加两个新标签。

     > **提示：**如果项目中已提供此类工具调用日志，请点击**预览**，以测试 `tool` 和 `agent` 的正则表达式。

    1. 对于第一个标签，执行以下操作：

      1. 在**标签名称**字段中，输入 `tool`。
      2. 在**字段名称**字段中，输入 `textPayload`。
      3. 在**正则表达式**字段中，输入 `(tool-\d+) invoked by agent-\d+`。

    2. 对于第二个标签，执行以下操作：

      1. 在**标签名称**字段中，输入 `agent`。
      2. 在**字段名称**字段中，输入 `textPayload`。
      3. 在**正则表达式**字段中，输入 `tool-\d+ invoked by (agent-\d+)`。

    1. 点击**完成**。

  7. 点击**创建指标**。

3. 如需查看 `tool_calling_count` 指标及其关联的日志，请在 Google Cloud 控制台中执行以下操作：

  1. 在 Google Cloud 控制台中前往 **Metrics Explorer** 页面：

     [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
  2. 点击**选择一个指标** 以打开搜索栏。
  3. 在搜索栏中输入 **Gemini Enterprise Agent Platform Reasoning Engine** ，然后点击 **Gemini Enterprise Agent Platform Reasoning Engine** 。
  4. 点击**基于日志的指标** 指标类别，然后点击 **Logging/user/tool_calling_count** 。如有必要，请调整时间范围。
  5. （可选）按标签 `tool` 和 `agent` 进行过滤。

     （可选）将**求和依据**设置为 `tool` 或 `agent`，以按不同的工具或代理获取细分的总计数。

    - 如需获取所有代理对特定工具的总调用次数，请将过滤条件标签 `tool` 设置为相应工具 ID 的值。
    - 如需获取特定代理对所有工具的总调用次数，请将过滤条件标签 `agent` 设置为相应代理 ID 的值。

> **注意：**新的基于日志的指标与同一代理受监控的资源 [`aiplatform.googleapis.com/ReasoningEngine`](https://docs.cloud.google.com/monitoring/api/resources?hl=zh-cn#tag_aiplatform.googleapis.com/ReasoningEngine) 相关联，
> 因此您可以依赖 `reasoning_engine_id` 等标签进行过滤和汇总。

如需了解如何写入代理日志，请参阅[对代理进行日志记录](logging.md)；如需详细了解基于日志的指标，请参阅[基于日志的指标概览](https://docs.cloud.google.com/logging/docs/logs-based-metrics?hl=zh-cn)。

### 用户定义的指标

以下步骤演示了如何为示例工作流创建和使用自定义指标 (`token_count`)，在该工作流中，多个代理调用多个模型，而您希望计算使用的 token 总数（假设您针对每个调用代理和目标模型跟踪自应用启动以来的 token 数量）：

1. 通过调用 [`projects.metricDescriptors.create`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.metricDescriptors/create?hl=zh-cn) 并使用以下参数来定义自定义指标类型：

   > **注意：**此步骤只需执行一次。

  - `name`：网址字符串，例如 `projects/PROJECT_ID`
  - `Request body`：[`MetricDescriptor`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.metricDescriptors?hl=zh-cn#MetricDescriptor) 对象：

    ```json
    {
      "name": "token_count",
      "description": "Token Consumed by models.",
      "displayName": "Token Count",
      "type": "custom.googleapis.com/token_count",
      "metricKind": "CUMULATIVE",
      "valueType": "INT64",
      "unit": "1",
      "labels": [
        {
          "key": "model",
          "valueType": "STRING",
          "description": "Model."
        },
        {
          "key": "agent",
          "valueType": "STRING",
          "description": "Agent."
        }
      ],
      "monitoredResourceTypes": [
        "generic_node"
      ]
    }
    ```

    新指标 `token_count` 是使用 `Cumulative` 种类创建的，这表示自应用启动以来的 token 总数。如需详细了解 `Cumulative` 指标，请参阅[指标种类和类型](https://docs.cloud.google.com/monitoring/api/v3/kinds-and-types?hl=zh-cn)。标签 `model` 和 `agent` 分别表示目标大语言模型 (LLM) 和调用代理的名称。

  1. 您可以在 **Metrics Explorer** 中找到 `token_count` 指标：

     [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)

    1. 在 Google Cloud 控制台中前往 **Metrics Explorer** 页面：

    1. 点击**选择一个指标**以打开搜索栏。
    2. 在搜索栏中输入**通用节点**，然后点击**自定义指标**。
    3. 点击 **Token 计数**。

2. 通过调用 [`projects.timeSeries.create`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.timeSeries/create?hl=zh-cn) 并使用以下参数，将数据点写入新指标：

  - `name`：网址字符串，例如 `projects/PROJECT_ID`
  - `Request body`：[`TimeSeries`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/TimeSeries?hl=zh-cn) 对象的列表：

    ```json
    {
      "timeSeries": [
        {
          "metric": {
            "type": "custom.googleapis.com/token_count",
            "labels": {
              "model": "model-1",
              "agent": "agent-1"
            }
          },
          "resource": {
            "type": "generic_node",
            "labels": {
              "project_id": "PROJECT_ID",
              "node_id": "RESOURCE_ID",
              "namespace": "",
              "location": "us-central1"
            }
          },
          "points": [
            {
              "interval": {
                "startTime": "2025-03-26T10:00:00-08:00",
                "endTime": "2025-03-26T10:01:00-08:00"
              },
              "value": {
                "int64Value": 15
              }
            }
          ]
        },
        {
          "metric": {
            "type": "custom.googleapis.com/token_count",
            "labels": {
              "model": "model-1",
              "agent": "agent-2"
            }
          },
          "resource": {
            "type": "generic_node",
            "labels": {
              "project_id": "PROJECT_ID",
              "node_id": "RESOURCE_ID",
              "namespace": "",
              "location": "us-central1"
            }
          },
          "points": [
            {
              "interval": {
                "startTime": "2025-03-26T10:00:00-08:00",
                "endTime": "2025-03-26T10:01:00-08:00"
              },
              "value": {
                "int64Value": 20
              }
            }
          ]
        }
        // ... more time series ...
      ]
    }
    ```

    > **注意：**每个标签值组合都会形成一个时序，需要在 `projects.timeSeries.create` 请求中单独报告。此步骤需要在您的代码中定期执行。计数 `value` 是非递减的，直到在应用重启时重置为零。如需了解有关 `startTime` 和 `endTime` 的特定要求，请查看 [`TimeInterval`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.snoozes?hl=zh-cn#TimeInterval) 中的 `CUMULATIVE` 指标。

3. 通过 Cloud Monitoring API 上传数据点后，您可以通过 Google Cloud 控制台查看新指标 `token_count`：

  1. 在 Google Cloud 控制台中前往 **Metrics Explorer** 页面：

     [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
  2. 点击**选择一个指标**以打开搜索栏。
  3. 在搜索栏中输入**通用节点** ，然后点击**自定义指标** 。
  4. 点击 **Token 计数**。根据需要调整时间范围并为 `model` 或 `agent` 配置标签值。

> **注意：**新的用户定义的指标不会与 Agent Engine 受监控的资源 [`aiplatform.googleapis.com/ReasoningEngine`](https://docs.cloud.google.com/monitoring/api/resources?hl=zh-cn#tag_aiplatform.googleapis.com/ReasoningEngine) 相关联。如需详细了解如何创建和使用用户定义的指标，请参阅[用户定义的指标概览](https://docs.cloud.google.com/monitoring/custom-metrics?hl=zh-cn)。

## 为代理创建提醒

您可以将指标与提醒结合使用。如需了解详情，请参阅[提醒概览](https://docs.cloud.google.com/monitoring/alerts?hl=zh-cn)。

以下示例展示了如何为 `request_latencies` 指标创建阈值提醒，以便在延迟时间在指定时长内超过预定义值时收到通知：

1. 在 Google Cloud 控制台中前往**提醒**页面：

   [转到提醒](https://console.cloud.google.com/monitoring/alerting?hl=zh-cn)
2. 点击**创建政策**。**创建提醒政策**页面随即打开。

  1. 对于**政策配置模式**，选择**构建器**。
  2. 在**选择一个指标**下拉菜单中，依次选择 `Agent Platform Reasoning Engine` -> `reasoning_engine` -> `Request Latency`。
  3. 在**添加过滤条件**部分中，视需要配置过滤条件（例如 `reasoning_engine_id`、`response_code`）。
  4. 在**转换数据**部分中，将**滚动窗口**和**滚动窗口函数**切换为 `5min` 和 `99th percentile` 等值（监控请求延迟时间在 5 分钟校准时间段内的第 99 百分位）。
  5. 点击**下一步**。

3. 在**配置提醒触发器**部分中，执行以下操作：

  1. 为**条件类型**选择**阈值**。
  2. 选择一个**提醒触发器**，例如**任何时序违反**。
  3. 选择一个**阈值位置**，例如**高于阈值**。
  4. 输入一个阈值，例如 `5000ms`。
  5. 点击**下一步**。

4. 在**配置通知并最终确定提醒**部分中，执行以下操作：

  1. 选择一个或多个通知渠道。如需了解详情，请参阅[管理通知渠道](https://docs.cloud.google.com/monitoring/support/notification-options?hl=zh-cn)。
  2. （可选）配置通知主题、突发事件自动关闭时长、应用标签、政策标签、严重级别和其他文档。
  3. 在**为提醒政策命名**部分中设置政策名称，例如 `latency-99p-alert`。
  4. 点击**创建政策**。

如果发生突发事件，请参阅[基于指标的提醒政策的突发事件](https://docs.cloud.google.com/monitoring/alerts/incidents-events?hl=zh-cn)，详细了解如何确认和调查突发事件以及忽略提醒。

您可以在 [JSON 格式的政策示例](https://docs.cloud.google.com/monitoring/alerts/policies-in-json?hl=zh-cn)中找到更多提醒示例。

## 监控代理的指标

您可以使用 Agent Runtime 概览信息中心来监控代理的运行健康状况和性能。

### 查看默认信息中心

1. 在 Google Cloud 控制台中前往**信息中心**页面：

   [转到“信息中心”](https://console.cloud.google.com/monitoring/dashboards?hl=zh-cn)
2. 选择您的 Google Cloud 项目。
3. 在**我的信息中心** 窗格中，添加过滤条件 `Name:Agent Runtime Overview`。
4. 点击 **Agent Runtime 概览** 以显示默认代理信息中心。

### 自定义默认信息中心

默认信息中心仅包含代理[内置指标](../../index.md#built-in-metrics)。如需向信息中心添加您自己的[自定义指标](../../index.md#custom-metrics)，请按以下步骤复制并自定义默认信息中心：

1. [打开默认信息中心](../../index.md#view-dashboard)。
2. 点击**复制信息中心**。在**复制信息中心**对话框中，点击**复制**。系统会打开信息中心副本。您还可以在**自定义**类别下（**我的信息中心**窗格中）找到信息中心副本。
3. 在信息中心副本中，按以下步骤添加指标：

  1. 点击**添加 widget**。系统会显示**添加 widget** 侧边栏。
  2. 对于**数据**，选择**指标**。系统会显示**配置 widget** 侧边栏。
  3. 点击**选择一个指标**以打开搜索栏。
  4. 如果您的自定义指标是使用
     [基于日志的指标](https://docs.cloud.google.com/logging/docs/logs-based-metrics?hl=zh-cn)创建的：

    1. 在搜索栏中输入 **Gemini Enterprise Agent Platform Reasoning Engine** ，然后点击 **Gemini Enterprise Agent Platform Reasoning Engine** 。
    2. 点击**基于日志的指标** 指标类别，然后点击一个指标，例如 **Logging/user/tool_calling_count** 。
    3. 点击**应用**。

  5. 如果您的自定义指标是使用[用户定义的指标](https://docs.cloud.google.com/monitoring/custom-metrics?hl=zh-cn)创建的：

    1. 在搜索栏中输入**通用节点**，然后点击**通用节点**。
    2. 点击**自定义指标**指标类别，然后点击一个指标，例如 **Token 计数**。
    3. 点击**应用**。

  6. 信息中心内会出现一个新图表，其中显示您的自定义指标。

4. 您可以进一步调整信息中心的布局，例如：

  1. 按住 widget 标题，然后将其拖动到同一信息中心内的其他位置，即可移动 widget。
  2. 按住 widget 的右下角并调整其大小，即可调整 widget 的大小。

如需详细了解如何使用 [Prometheus 查询语言 (PromQL)](https://docs.cloud.google.com/monitoring/promql?hl=zh-cn) 添加指标图表以及如何将指标制成表格，请参阅[向自定义信息中心添加图表和表](https://docs.cloud.google.com/monitoring/charts?hl=zh-cn)。

如果您已配置[自定义提醒](../../index.md#create-alerts)，请参阅[在信息中心上显示提醒政策和提醒](https://docs.cloud.google.com/monitoring/dashboards/alerts-and-incidents?hl=zh-cn)，将此类提醒添加到信息中心。
