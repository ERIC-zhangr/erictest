---
title: "监控语义治理政策"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/monitor-semantic-governance?hl=zh-cn
---

语义治理政策引擎会在每次检查智能体请求时自动收集和处理运维指标。您可以使用这些指标来观察有多少智能体请求受到了管控、政策产生了哪些判定、政策评估消耗了多少 LLM 推理资源，以及强制执行流水线的端到端性能如何。

## 准备工作

在运行政策引擎的项目上启用 Cloud Monitoring API (`monitoring.googleapis.com`)。如需了解详情，请参阅[启用 API](https://docs.cloud.google.com/monitoring/api/enable-api?hl=zh-cn)。

## 概览

语义治理政策引擎会自动将指标导出到 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs?hl=zh-cn)。数据点在两个层级发出：

- **请求层** - 政策引擎检查的每个代理请求。已举报为`semantic_governance/request_*`。
- **评估层** - 政策引擎对受检流量执行的每次语义政策评估。单次评估可能会在内部考虑多个附加政策，但只计为一次。举报原因：`semantic_governance/evaluation_*`。

## 支持的内置指标

所有指标都与语义治理政策引擎受监控的资源 [`aiplatform.googleapis.com/SemanticGovernancePolicyEngine`](https://docs.cloud.google.com/monitoring/api/resources?hl=zh-cn#tag_aiplatform.googleapis.com/SemanticGovernancePolicyEngine) 相关联，并由以下资源标签标识：

- `resource_container`：使用方项目编号。
- `location`：政策引擎运行所在的区域，例如 `us-central1`。

| 指标 | 种类 | 单位 | 衡量内容 |
| --- | --- | --- | --- |
| `aiplatform.googleapis.com/semantic_governance/request_count` | `DELTA` `INT64` | `1{request}` | 政策引擎在该区域中检查的代理请求数。`request_type` 标签用于区分 LLM 调用、工具调用和其他流量。 |
| `aiplatform.googleapis.com/semantic_governance/request_latencies` | `DELTA` `DISTRIBUTION` | `s` | 每个受检请求由政策引擎添加的端到端挂钟延迟时间分布。 |
| `aiplatform.googleapis.com/semantic_governance/evaluation_count` | `DELTA` `INT64` | `1{evaluation}` | 政策引擎执行的语义政策评估次数。无论考虑了多少项附加政策，每项受检查的模型回答都算作一次评估。 |
| `aiplatform.googleapis.com/semantic_governance/evaluation_latencies` | `DELTA` `DISTRIBUTION` | `s` | 每次政策引擎评估的延迟时间分布。 |
| `aiplatform.googleapis.com/semantic_governance/evaluation_token_count` | `DELTA` `INT64` | `1{token}` | 政策引擎评估消耗的 LLM token 数量。 |

### 每个指标的标签

每个指标都带有用于切片的附加标签：

| 指标 | 标签 | 值 |
| --- | --- | --- |
| `request_count` | `method` | HTTP 方法，例如 `"POST"`、`"GET"`。 |
|  | `status_code` | HTTP 状态代码，例如 `"200"`。 |
|  | `status` | 语义评估结果，例如 `"OK"`、`"MODEL_ERROR"`、`"EVALUATION_ERROR"`、`"INTERNAL_ERROR"`。 |
|  | `request_type` | 拦截的出站流量类型，例如 `"LLM"`、`"TOOL"`、`"OTHER"`、`"UNKNOWN"`。 |
| `request_latencies` | `method`、`status`、`request_type` | 与 `request_count` 相同。 |
| `evaluation_count` | `final_verdict` | 引擎返回的判定结果：`"ALLOW"` 或 `"DENY"`。 |
| `evaluation_latencies` | `final_verdict` | 与 `evaluation_count` 相同。 |
| `evaluation_token_count` | `category` | 所用令牌的类型，例如 `"INPUT"`、`"OUTPUT"`、`"THINKING"`。 |

每个指标都提供通用的每资源标签（`resource_container`、`location`）。

## 查看指标

您可以在 Google Cloud 控制台中使用 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-explorer?hl=zh-cn) 查看内置政策引擎指标：

1. 如需获得在 **Metrics Explorer** 中查看指标的权限，请让您的管理员为您授予项目的 [Monitoring Viewer](https://docs.cloud.google.com/monitoring/access-control?hl=zh-cn#monitoring.viewer) 角色 (`roles/monitoring.viewer`)。
2. 在 Google Cloud 控制台中前往 **Metrics Explorer**：

   [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
3. 选择您的 Google Cloud 项目。
4. 点击**选择一个指标**以打开搜索栏。
5. 在搜索栏中输入**语义治理政策引擎**，然后点击该资源。
6. 点击 **semantic_governance** 指标类别，然后点击一个指标，例如**评估计数**。
7. 您可以选择按标签（例如 `final_verdict = DENY`）进行过滤、跨标签汇总以及调整时间范围。

## 通过 API 查询指标

您还可以使用 [Cloud Monitoring v3 API](https://docs.cloud.google.com/monitoring/api/v3?hl=zh-cn) 或 [Prometheus 查询语言 (PromQL)](https://docs.cloud.google.com/monitoring/promql?hl=zh-cn) 查询指标。

> **提示**： 对于 `curl` 示例，可能会用到以下 shell 别名：`alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'`。

### 列出可用的指标定义

```bash
gcurl "https://monitoring.googleapis.com/v3/projects/PROJECT_ID/metricDescriptors?filter=metric.type=starts_with(%22aiplatform.googleapis.com/semantic_governance%22)"
```

响应应包含[上表](../../index.md#built-in-metrics)中列出的五个指标的定义。

### 查询某个区域的 DENY 速率

以下 PromQL 查询会返回一个区域在 5 分钟滚动窗口内导致 `DENY` 的政策评估比例：

```promql
sum(
  rate(
    aiplatform_googleapis_com:semantic_governance_evaluation_count{
      monitored_resource='aiplatform.googleapis.com/SemanticGovernancePolicyEngine',
      location='REGION',
      final_verdict='DENY'
    }
    [5m]
  )
)
/
sum(
  rate(
    aiplatform_googleapis_com:semantic_governance_evaluation_count{
      monitored_resource='aiplatform.googleapis.com/SemanticGovernancePolicyEngine',
      location='REGION'
    }
    [5m]
  )
)
```

如需了解如何处理无流量窗口中的除数为零问题，以及其他比率指标最佳实践，请参阅[关于指标比率](https://docs.cloud.google.com/monitoring/charts/metric-ratios?hl=zh-cn)。

## 创建提醒

您可以在提醒政策中使用上述任何指标。常见示例：

- **`MODEL_ERROR` 速率升高**：当具有 `status = MODEL_ERROR` 的 `request_count` 样本比例在滚动窗口内超过阈值时发出提醒。
- **延迟时间 SLO 违规**：当 `evaluation_latencies` 的第 99 百分位在指定时长内超过目标延迟时间时发出提醒。
- **意外的 DENY 峰值**：当 DENY 速率（请参阅前面的 PromQL 示例）超过阈值时发出提醒，这表示可能存在政策配置错误或流量模式发生变化。

如需了解如何针对上述任一指标构建阈值提醒，请参阅 Gemini Enterprise Agent Platform 上的 Agent Runtime 的[设置监控](../../scale/runtime/monitoring.md#create-alerts)中的提醒示例。这些说明同样适用；只要示例使用 Gemini Enterprise Agent Platform 上的 Agent Runtime 指标，就替换为政策引擎受监控的资源和上述指标之一。

另请参阅[提醒概览](https://docs.cloud.google.com/monitoring/alerts?hl=zh-cn)，了解一般 Cloud Monitoring 提醒概念，并参阅 [JSON 格式的政策示例](https://docs.cloud.google.com/monitoring/alerts/policies-in-json?hl=zh-cn)，了解更多提醒政策示例。

## 相关文档

- [语义治理政策概览](semantic-governance-overview.md)
- [AI Platform 指标的完整列表](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b?hl=zh-cn#gcp-aiplatform)
- [指标种类和类型](https://docs.cloud.google.com/monitoring/api/v3/kinds-and-types?hl=zh-cn)
- [指标模型的组成部分](https://docs.cloud.google.com/monitoring/api/v3/metric-model?hl=zh-cn)
