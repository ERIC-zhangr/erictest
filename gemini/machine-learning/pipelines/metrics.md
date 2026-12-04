---
title: "查看流水线指标"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics?hl=zh-cn
---

定义、构建和运行流水线后，您可以在 Metrics Explorer 中查看与流水线作业或流水线任务相关的指标。此外，您还可以使用 Cloud Logging 创建基于日志的自定义指标和提醒，以监控流水线故障等事件。

本页面介绍了如何执行以下操作：

- [在 Metrics Explorer 中查看标准 Agent Platform Pipelines 指标](../../index.md#view_metrics_explorer)
- [在 Logs Explorer 中创建和查看自定义指标](../../index.md#build-custom-metrics)（预览版）

在 Cloud Logging 中创建和查看自定义指标会产生与之关联的费用。如需了解详情，请参阅 [Cloud Logging 价格](https://docs.cloud.google.com/logging?hl=zh-cn#pricing)。

## 在 Metrics Explorer 中查看标准 Agent Platform Pipelines 指标

> **预览**
>
>
>
>
> 此功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  非正式版功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

您可以在 Metrics Explorer 中查看与 Agent Platform Pipelines 相关的以下指标：

- **流水线作业级指标**：

  - 使用 `Vertex Pipelines Job - PipelineJob duration` 指标[查看流水线运行的运行时时长](../../index.md#pipelinejob_duration)。
  - 使用 `Location - Executing PipelineJobs` 指标[查看流水线运行次数](../../index.md#pipelinejob_runs)。

- **流水线任务级指标：**

  - 使用 `Vertex Pipelines Job - Completed PipelineTasks` [查看已完成的流水线任务数量](../../index.md#pipelinetask_completed)。
  - 使用 `Location - Executing PipelineTasks` [查看在流水线运行中执行的流水线任务数](../../index.md#pipelinetask_executed)。

### 查看流水线作业的运行时时长

请按照以下说明在 Google Cloud 控制台中查看 `Vertex Pipelines Job - PipelineJob duration` 指标：

1. 导航到 **Metrics Explorer**：

   [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
2. 在**指标**列表中，选择 **Vertex Pipelines 作业** > **Pipelinejob** > **PipelineJob 时长**。
3. 点击**应用**。
4. 可选：如需过滤查询，请点击**过滤条件**来指定一个或多个条件。例如：

  - 如需查看特定流水线作业的运行时时长，请使用 `pipeline_job_id` 过滤条件。
  - 如需查看特定位置的流水线作业的运行时时长，请使用 `location` 过滤条件。
  - 如需查看 `PIPELINE_STATE_CANCELLED`、`PIPELINE_STATE_CANCELLING`、`PIPELINE_STATE_FAILED`、`PIPELINE_STATE_PENDING`、`PIPELINE_STATE_RUNNING` 或 `PIPELINE_STATE_SUCCEEDED` 状态的流水线作业的运行时时长，请使用 `run_state` 过滤条件。

### 查看流水线运行数

请按照以下说明在 Google Cloud 控制台中查看 `Location - Executing PipelineJobs` 指标：

1. 导航到 **Metrics Explorer**：

   [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
2. 在**指标**列表中，选择**位置** > **Executing_vertexai_pipeline_jobs** > **执行 PipelineJobs**。
3. 点击**应用**。
4. 可选：如需过滤查询，请点击**过滤条件**来指定一个或多个条件。例如，如需查看特定位置的流水线作业数，请使用 `location` 过滤条件。

### 查看已完成的流水线任务数量

请按照以下说明在 Google Cloud 控制台中查看 `Vertex Pipelines Job - Completed PipelineTasks` 指标：

1. 导航到 **Metrics Explorer**：

   [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
2. 在**指标**列表中，选择 **Vertex Pipelines 作业** > **Pipelinejob** > **已完成的 PipelineTasks**。
3. 点击**应用**。
4. 可选：如需过滤查询，请点击**过滤条件**来指定一个或多个条件。例如：

  - 如需查看特定流水线运行中完成的任务数量，请使用 `pipeline_job_id` 过滤条件。
  - 如需查看特定位置的流水线运行中完成的任务数量，请使用 `location` 过滤条件。

### 查看已执行的流水线任务数量

请按照以下说明在 Google Cloud 控制台中查看 `Location - Executing PipelineTasks` 指标：

1. 导航到 **Metrics Explorer**：

   [转到 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
2. 在**指标**列表中，选择**位置** > **Executing_vertexai_pipeline_tasks** > **执行 PipelineTasks**。
3. 点击**应用**。
4. 可选：如需过滤查询，请点击**过滤条件**来指定一个或多个条件。例如，如需查看为特定位置执行的流水线任务数，请使用 `location` 过滤条件。

## 在 Logs Explorer 中创建和查看自定义指标

您可以在 Google Cloud 控制台中[使用 Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface?hl=zh-cn) 来创建[基于日志的自定义指标](https://docs.cloud.google.com/logging/docs/logs-based-metrics?hl=zh-cn)，用于跟踪和分析流水线日志中的模式。

### 自定义指标示例

本部分介绍了您可以创建的自定义指标示例。其中包括：

- [为失败的流水线作业创建自定义指标](../../index.md#custom-metric-failed-jobs)
- [为最终的流水线状态创建自定义指标](../../index.md#custom-metric-final-state)
- [查看流水线作业失败率](../../index.md#pipeline-job-failure-rate)

#### 为失败的流水线作业创建自定义指标

要创建用于监控失败的流水线作业的基于日志的自定义[计数器指标](https://docs.cloud.google.com/logging/docs/logs-based-metrics/counter-metrics?hl=zh-cn#create_a_counter_metric)，请执行以下操作：

1. 前往 **Logs Explorer**：

   [转到日志浏览器](https://console.cloud.google.com/logs/query?hl=zh-cn)
2. 选择相应的 Google Cloud 项目。
3. 在**资源**下拉菜单中，选择 **Vertex Pipelines 作业**。
4. 在**位置**下拉菜单中，选择流水线的位置。
5. 在**所有 pipeline_job_id** 下拉菜单中，选择您的流水线作业的 ID。
6. 点击**应用**。
7. 点击**创建指标**。
8. 在**创建日志指标**屏幕中，执行以下操作：

  1. 设置**指标类型**：选择**计数器**。
  2. 在**详细信息**部分中设置以下字段：

    - **日志指标名称**：输入日志指标的名称，例如 `pipelinejob_failed`。选择对于 Google Cloud 项目中基于日志的指标而言唯一的名称。您需遵循一些命名限制。如需了解详情，请参阅[问题排查](https://docs.cloud.google.com/logging/docs/logs-based-metrics/troubleshooting?hl=zh-cn#metric-name-restrictions)。
    - **说明**：输入此指标的说明。
    - **单位**：将此字段留空或输入数字 **1**。

  3. 在**过滤器选择**部分中，定义指标过滤器。 使用[日志记录查询语言](https://docs.cloud.google.com/logging/docs/view/logging-query-language?hl=zh-cn)创建一个过滤器，用于仅收集要在指标中计数的日志条目，例如：

     ```
     resource.type="aiplatform.googleapis.com/PipelineJob"
     jsonPayload.state="PIPELINE_STATE_FAILED"
     ```

     您还可以使用正则表达式来创建指标的过滤器。

     点击**预览日志**可打开一个面板，其中会显示与您的过滤条件匹配的日志条目。
  4. 可选：在**标签**部分中添加标签。如需了解如何创建标签，请参阅[创建标签](https://docs.cloud.google.com/logging/docs/logs-based-metrics/labels?hl=zh-cn#create-label)。
  5. 要创建指标，请点击**创建指标**。

#### 为最终的流水线状态创建自定义指标

要创建用于监控流水线作业最终状态的基于日志的自定义[计数器指标](https://docs.cloud.google.com/logging/docs/logs-based-metrics/counter-metrics?hl=zh-cn#create_a_counter_metric)，请执行以下操作：

1. 前往 Logs Explorer：

   [转到日志浏览器](https://console.cloud.google.com/logs/query?hl=zh-cn)
2. 选择相应的 Google Cloud 项目。
3. 在**资源**下拉菜单中，选择 **Vertex Pipelines 作业**。
4. 在**位置**下拉菜单中，选择流水线的位置。
5. 在**所有 pipeline_job_id** 下拉菜单中，选择您的流水线作业的 ID。
6. 点击**应用**。
7. 点击**创建指标**。
8. 在**创建日志指标**屏幕中，执行以下操作：

  1. 设置**指标类型**：选择**计数器**。
  2. 在**详细信息**部分中设置以下字段：

    - **日志指标名称**：输入日志指标的名称，例如 `Pipeline_state_final`。选择对于 Google Cloud 项目中基于日志的指标而言唯一的名称。您需遵循一些命名限制。如需了解详情，请参阅[问题排查](https://docs.cloud.google.com/logging/docs/logs-based-metrics/troubleshooting?hl=zh-cn#metric-name-restrictions)。
    - **说明**：输入此指标的说明。
    - **单位**：将此字段留空或输入数字 **1**。

  3. 在**过滤器选择**部分中，定义指标过滤器。 使用[日志记录查询语言](https://docs.cloud.google.com/logging/docs/view/logging-query-language?hl=zh-cn)创建一个过滤器，用于仅收集要在指标中计数的日志条目，例如：

     ```
     resource.type="aiplatform.googleapis.com/PipelineJob"
     jsonPayload.state="PIPELINE_STATE_SUCCEEDED" OR
     "PIPELINE_STATE_FAILED" OR "PIPELINE_STATE_CANCELLED"
     ```

     您还可以使用正则表达式来创建指标的过滤器。

     点击**预览日志**可打开一个面板，其中会显示与您的过滤条件匹配的日志条目。
  4. 可选：在**标签**部分中添加标签。如需了解如何创建标签，请参阅[创建标签](https://docs.cloud.google.com/logging/docs/logs-based-metrics/labels?hl=zh-cn#create-label)。
  5. 要创建指标，请点击**创建指标**。

#### 查看流水线作业失败率

流水线作业失败率的计算方式为：最终状态的流水线作业数与失败的流水线作业数的比率。如需创建信息中心以监控流水线作业失败率，请执行以下操作：

1. 创建一个指标以监控最终状态的流水线作业。如需了解详情，请参阅[为最终的流水线状态创建自定义指标](../../index.md#custom-metric-final-state)。
2. 创建一个指标以监控失败状态的流水线作业。如需了解详情，请参阅[为失败的流水线作业创建自定义指标](../../index.md#custom-metric-failed-jobs)。
3. 在 Google Cloud 控制台的**监控**部分中，前往 Metrics Explorer 页面。

   [转到 Metrics Explorer 页面](https://console.cloud.google.com/monitoring/metrics-explorer?hl=zh-cn)
4. 在**配置**标签页中，执行以下操作：

   选择分子和分母后，流水线作业失败率将显示在图表中。

  1. 点击**添加其他指标**。
  2. 选择**以比率的形式显示指标**选项。选择此选项后：

    - **时间序列 A** 窗格会重命名为**分子**。
    - **时间序列 B** 窗格会重命名为**分母**。

  3. 在**分子**窗格中，点击**选择指标**以选择为失败的流水线作业创建的指标。
  4. 在**分母**窗格中，点击**选择指标**以选择为最终状态流水线作业创建的指标。
  5. （可选）通过添加过滤条件或更新分组字段和校准参数来配置分子和分母。

     如需详细了解如何添加过滤条件或更新分组字段和校准参数，请参阅[绘制指标比率图表](https://docs.cloud.google.com/monitoring/charts/metrics-explorer?hl=zh-cn#chart-ratio)。

     > **注意**：用作分子和分母的两个指标必须具有相同的资源类型。如果您为分子和分母选择相同的指标，请使用不同的过滤条件或分组方式，使分子与分母不同。

  - 生成流水线作业失败率图表后，您可以将其添加到自定义信息中心。如需了解详情，请参阅[保存图表以供日后参考](https://docs.cloud.google.com/monitoring/charts/metrics-explorer?hl=zh-cn#save)。
  - 如需复制包含图表配置的网址，请点击图表右上角的省略号图标，然后点击**通过网址共享**。
