---
title: "查看流水线作业日志"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/logging?hl=zh-cn
---

定义、构建和运行流水线后，您可以查看和查询流水线作业和流水线任务的日志条目。详细了解 [Gemini Enterprise API 的日志条目](https://docs.cloud.google.com/logging/docs/api/platform-logs?hl=zh-cn#vertex_ai_api)。

此功能涉及相关费用。[详细了解 Cloud Logging 价格](https://docs.cloud.google.com/logging?hl=zh-cn#pricing)。

## 查看流水线作业的 Gemini Enterprise 日志

请按照以下说明在 Google Cloud 控制台或 Google Cloud CLI 中查看 Agent Platform Pipelines 作业的日志。

### 控制台

1. 启用 Cloud Logging API：

   [启用该 API](https://console.cloud.google.com/apis/enableflow?apiid=logging&hl=zh-cn)
2. 在 Google Cloud 控制台中，前往 **Logs Explorer**：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query?hl=zh-cn)
3. 在页面顶部选择一个现有的 Gemini Enterprise Agent Platform 项目。
4. 在**查询构建器**中，添加以下内容：

  - **资源**：选择 **Vertex Pipelines 作业**。在对话框中，选择 Agent Platform Pipelines 作业。
  - **日志名称**：在 Gemini Enterprise Agent Platform 部分中，选择 `aiplatform.googlapis.com/pipeline_job_events`。
  - **严重程度**：选择日志级别。
  - **时间范围**：选择预设范围或创建自定义范围。

### gcloud

1. 运行以下命令以启用 Cloud Logging API：

   ```bash
   gcloud services enable logging.googleapis.com
   ```
2. 执行 [gcloud logging read](https://docs.cloud.google.com/sdk/gcloud/reference/logging/read?hl=zh-cn) 命令：

   #### Linux、macOS 或 Cloud Shell

   > **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_events" \
       --limit=LIMIT
   ```

   #### Windows (PowerShell)

   > **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_events" `
       --limit=LIMIT
   ```

   #### Windows (cmd.exe)

   > **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_events" ^
       --limit=LIMIT
   ```

## 查看流水线任务的 Gemini Enterprise API 日志

请按照以下说明在 Google Cloud 控制台或 Google Cloud CLI 中查看 Agent Platform Pipelines 任务的日志。

### 控制台

1. 启用 Cloud Logging API：

   [启用该 API](https://console.cloud.google.com/apis/enableflow?apiid=logging&hl=zh-cn)
2. 在 Google Cloud 控制台中，前往 **Logs Explorer**：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query?hl=zh-cn)
3. 在页面顶部选择一个现有的 Gemini Enterprise Agent Platform 项目。
4. 在**查询构建器**中，添加以下内容：

  - **资源**：选择 **Vertex Pipelines 作业**。在对话框中，选择 Agent Platform Pipelines 作业。
  - **日志名称**：在 Gemini Enterprise Agent Platform 部分中，选择 `aiplatform.googlapis.com/pipeline_job_task_events`。
  - **严重程度**：选择日志级别。
  - **时间范围**：选择预设范围或创建自定义范围。

### gcloud

1. 运行以下命令以启用 Cloud Logging API：

   ```bash
   gcloud services enable logging.googleapis.com
   ```
2. 执行 [gcloud logging read](https://docs.cloud.google.com/sdk/gcloud/reference/logging/read?hl=zh-cn) 命令：

   #### Linux、macOS 或 Cloud Shell

   > **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_task_events" \
       --limit=LIMIT
   ```

   #### Windows (PowerShell)

   > **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_task_events" `
       --limit=LIMIT
   ```

   #### Windows (cmd.exe)

   > **注意：**通过运行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init?hl=zh-cn) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login?hl=zh-cn) 和 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set?hl=zh-cn)，确保您已使用身份验证和项目初始化了 Google Cloud CLI。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_task_events" ^
       --limit=LIMIT
   ```

## 后续步骤

- 了解如何[查看流水线指标](metrics.md)。
- 了解如何[在 Logs Explorer 中创建自定义指标](metrics.md#build-custom-metrics)以监控流水线作业失败率。
- 了解如何[配置电子邮件通知](email-notifications.md)。
