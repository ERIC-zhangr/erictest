---
title: "Agent Platform 上的生成式 AI 的配额和系统限制"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models//quotas?hl=zh-cn
---

本文档列出了适用于 Agent Platform 上的生成式 AI 模型的配额和系统限制。

- 配额具有默认值，但您通常可以申请调整。
- 系统限制是无法更改的固定值。

Google Cloud 使用配额来帮助确保公平性、缓解资源用量激增，并避免可用性问题。配额用于限制您的 Google Cloud 项目可使用多少Google Cloud 资源。配额适用于一系列资源类型，包括硬件、软件和网络组件。例如，配额可以限制对某项服务的 API 调用次数、您的项目并发使用的负载均衡器数量或者您可以创建的项目数量。配额可以防止服务过载，从而保护Google Cloud 用户社区。配额还可以帮助您管理自己的 Google Cloud 资源。

Cloud 配额系统执行以下操作：

- 监控 Google Cloud 产品和服务的消耗情况
- 限制这些资源的消耗量
- 提供了[请求更改配额值](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)和[自动调整配额](https://docs.cloud.google.com/docs/quotas/quota-adjuster?hl=zh-cn)的途径

在大多数情况下，当您尝试消耗的资源超出其配额允许的范围时，系统会阻止对资源的访问，并且您尝试执行的任务会失败。

配额通常在 Google Cloud 项目级别应用。您在一个项目中使用资源不会影响您在另一个项目中的可用配额。在 Google Cloud 项目中，配额在所有应用和 IP 地址间共享。

如需了解详情，请参阅 [Cloud 配额概览](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)。

Agent Platform 资源也有系统限制。系统限制不能更改。

Gemini Enterprise Agent Platform 资源也存在限制。系统限制不能更改。

## 已调优的模型配额

已调优的模型推理与基本模型共享同一配额。
 已调优的模型推理没有单独的配额。

## 嵌入限制

`gemini-embedding-001` 和 `gemini-embedding-2` 的请求受全球配额限制。

| 基本模型 | 配额 | 指标 |
| --- | --- | --- |
| base_model: gemini-embedding | 1 亿次 | `aiplatform.googleapis.com/global_embed_content_input_tokens_per_minute_per_base_model` |
| base_model: gemini-embedding | 10 万 | `aiplatform.googleapis.com/global_embed_content_requests_per_minute_per_base_model` |
| base_model: gemini-embedding-2 | 200,000,000 | `aiplatform.googleapis.com/global_embed_content_input_tokens_per_minute_per_base_model` |
| base_model: gemini-embedding-2 | 60000 | `aiplatform.googleapis.com/global_embed_content_requests_per_minute_per_base_model` |

使用 `predict` API 发出的 `gemini-embedding-001` 请求也受以下配额限制：

| 基本模型 | 配额 | 指标 |
| --- | --- | --- |
| base_model：不适用 | 30000 | `aiplatform.googleapis.com/online_prediction_requests` |

## Agent Runtime 配额

以下配额适用于每个区域中给定项目的 [Agent Runtime](../build/runtime.md)：

| 说明 | Quota | 指标 |
| --- | --- | --- |
| 每分钟创建、删除或更新的 Agent Runtime 资源数 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_write_requests` |
| 每分钟创建、删除或更新的 Agent Runtime 会话数 | 500 | `aiplatform.googleapis.com/session_write_requests` |
| 每分钟获取、列出或检索的 Agent Runtime 会话数 | 10000 | `aiplatform.googleapis.com/session_read_requests` |
| 每分钟 `Query` 或 `StreamQuery` Agent Runtime 数 | 90 | `aiplatform.googleapis.com/reasoning_engine_service_query_requests` |
| 每分钟向 Agent Runtime 会话附加的事件数 | 1000 | `aiplatform.googleapis.com/session_event_append_requests` |
| Agent Runtime 资源数上限 | 100 | `aiplatform.googleapis.com/reasoning_engine_service_entities` |
| 每分钟创建、删除或更新的 Agent Runtime 内存资源数 | 100 | `aiplatform.googleapis.com/memory_bank_write_requests` |
| 每分钟从 Agent Runtime 记忆库中获取、列出或检索的次数 | 300 | `aiplatform.googleapis.com/memory_bank_read_requests` |
| 每分钟的沙盒环境（代码执行）执行请求数 | 1000 | `aiplatform.googleapis.com/sandbox_environment_execute_requests` |
| 每个区域的沙盒环境（代码执行）实体数 | 1000 | `aiplatform.googleapis.com/sandbox_environment_entities` |
| 每分钟的沙盒环境（代码执行）写入请求数 | 500 | `aiplatform.googleapis.com/sandbox_environment_write_requests` |
| 每分钟的 A2A 智能体 POST 请求数（例如 `sendMessage` 和 `cancelTask`） | 60 | `aiplatform.googleapis.com/a2a_agent_post_requests` |
| 每分钟的 A2A 智能体 GET 请求数（例如 `getTask` 和 `getCard`） | 600 | `aiplatform.googleapis.com/a2a_agent_get_requests` |
| 每分钟使用 `BidiStreamQuery` API 的并发实时双向连接数 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_concurrent_query_requests` |

## 多模态输入配额

以下配额适用于每个区域中给定项目的 `generateContent` 和 `streamGenerateContent` 请求的多模态输入。每项配额均按基础模型和分辨率强制执行。相同的限制适用于由全球端点处理的请求，使用相应的 `..._global` 指标。

| 说明 | Quota | 指标 |
| --- | --- | --- |
| 每个基本模型和分辨率每分钟使用图片输入的内容生成请求数 | 34,000,000 | `aiplatform.googleapis.com/generate_content_image_input_per_base_model_id_and_resolution` |
| 每个基本模型和分辨率每分钟使用视频输入的内容生成请求数 | 192,000,000 | `aiplatform.googleapis.com/generate_content_video_input_per_base_model_id_and_resolution` |
| 每个基本模型和分辨率每分钟使用音频输入的内容生成请求数 | 11,000,000 | `aiplatform.googleapis.com/generate_content_audio_input_per_base_model_id_and_resolution` |
| 每个基本模型和分辨率每分钟使用文档输入的内容生成请求数 | 1,200,000 | `aiplatform.googleapis.com/generate_content_document_input_per_base_model_id_and_resolution` |

如需申请提高这些配额的上限，请与您的 Google Cloud 客户支持团队联系；这些配额无法通过 Google Cloud 控制台提高。

## 生成式媒体配额

如需在 Google Cloud 控制台中查看和修改生成式媒体配额，请执行以下操作：

1. 确保您已为项目[启用 Agent Platform API](../machine-learning/start/cloud-environment.md)。如果该 API 未启用，则不会显示 Agent Platform 配额。
2. 前往**配额和系统限制**页面。

   [前往“配额和系统限制”](https://console.cloud.google.com/iam-admin/quotas/list?hl=zh-cn)
3. 在**过滤条件**文本框中，输入以下查询：

   `Metric: METRIC_NAME        Dimensions (e.g. location): MODEL_NAME`

   请替换以下内容：

  - `METRIC_NAME`：要搜索的指标名称，为以下其中一项：

    - **Gemini Omni**：
                  `global_generate_content_requests_per_minute_per_project_per_base_model`
    - **Veo**：
                  `long_running_online_prediction_requests_per_base_model`
    - **Lyria**：
                  `global_generate_content_requests_per_minute_per_project_per_base_model`

  - `MODEL_NAME`：您使用的模型的名称。

4. 如需调整配额，请点击 more_vert **更多**，然后选择**修改配额**。
5. 在窗格中输入新的配额值，然后点击**提交请求**。

## 批量推理

批量推理作业的配额和限制在所有区域中都是相同的。

### Gemini 模型的并发批量推理作业限制

Gemini 模型的批量推理没有预定义的配额限制。相反，批量服务提供对大型共享资源池的访问权限，并根据模型在所有客户中的实时可用性和需求动态分配资源。
当更多客户处于活跃状态并使模型容量达到饱和时，您的批量请求可能会因容量不足而排队。

### 非 Gemini 模型的并发批量推理作业配额

下表列出了并发批量推理作业数的配额，这些配额不适用于 Gemini 模型：

| **配额** | **值** |
| --- | --- |
| `aiplatform.googleapis.com/textembedding_gecko_concurrent_batch_prediction_jobs` | 4 |

如果提交的任务数量超过分配的配额，则会将任务放入队列中，并在配额容量可用时进行处理。

### 在 Google Cloud 控制台中查看和修改配额

> **注意：**在开始之前，请确保您已为项目[启用 Agent Platform API](../machine-learning/start/cloud-environment.md)。如果该 API 未启用，则不会显示 Agent Platform 配额。

如需在 Google Cloud 控制台中查看和修改配额，请执行以下操作：

1. 前往**配额和系统限制**页面。
2. 如需调整配额，请在**过滤条件**中复制和粘贴属性 `aiplatform.googleapis.com/textembedding_gecko_concurrent_batch_prediction_jobs`。按 **Enter** 键。
3. 点击行末的三个点，然后选择**修改配额**。
4. 在窗格中输入新的配额值，然后点击**提交请求**。

## 延迟层级配额和限制

[延迟层级](deferred-tier.md)没有自己的模型调用配额。延迟模型调用会共享 Flex 随用随付的每个基础模型请求配额。下表列出了适用于延迟互动的配额、载荷限制和保留限制：

| 配额或限制 | 默认值 | 范围和强制执行 |
| --- | --- | --- |
| 互动创建率 (`stateful_genai_interaction_creations`) | 100 RPM 或无限制，具体取决于项目的配额层级 | 每个项目。在您调用 `interactions.create` 时进行检查。 |
| 模型请求速率 (`flex_requests_per_minute_per_project_per_base_model`) | 3,000 RPM | 每个项目和基础模型，与 Flex PayGo 共享。在对话轮次排队后，每次模型调用时都会进行检查。 |
| 并发交互生成 (`concurrent_interaction_generations`) | 最多 500 个，具体取决于项目的配额层级 | 在项目中同时生成输出的互动。 |
| 有状态创建吞吐量 | 每天 240 GiB | 每个项目每天写入的互动数据。此限制是固定的，无法提高。 |
| 有状态检索吞吐量 | 每天 480 GiB | 每个项目每天通过 `interactions.get` 或 `previous_interaction_id` 读取的存储互动数据。此限制是固定的，无法提高。 |
| 未压缩的 HTTP 请求正文 | 9.75 MiB | 每次 `interactions.create` 调用。较大的请求会返回 HTTP `400` (`"code": "invalid_request"`)。 |
| Cloud Storage (`gs://`) URI 引用 | 100 个 URI，每个 URI 的大小上限为 2 GiB 减去 500 KiB | 在当前对话轮次及其关联的 `previous_interaction_id` 历史记录中统计。 |
| 服务器端状态保留 | 7 天 | `store=true` 互动的存留时间 (TTL)，从创建时开始计算。 |

由于系统会在 `interactions.create` 返回 `queued` 后检查模型请求速率，因此 `interactions.create` 不会为此配额返回 `429`。此配额的错误包括 `Flex API request quota exceeded`。

在 Google Cloud 控制台中，前往**配额和系统限制**页面，查看配额值、按配额名称过滤，或请求调整可调整的配额。

[进入“配额和系统限制”](https://console.cloud.google.com/iam-admin/quotas?hl=zh-cn)

## 语义治理政策配额

以下配额适用于每个区域中给定项目的[语义治理政策](../govern/policies/semantic-governance-overview.md)：

| 说明 | Quota | 指标 |
| --- | --- | --- |
| 每分钟获取或列出语义治理政策资源数 | 600 | `aiplatform.googleapis.com/semantic_governance/policy_read_requests` |
| 每分钟创建、更新或删除的语义治理政策资源数 | 60 | `aiplatform.googleapis.com/semantic_governance/policy_write_requests` |
| 每分钟获取的 Semantic governance policy 政策引擎资源数 | 600 | `aiplatform.googleapis.com/semantic_governance/engine_read_requests` |
| 每分钟更新或取消预配的 Semantic governance policy 政策引擎资源数 | 60 | `aiplatform.googleapis.com/semantic_governance/engine_write_requests` |
| 每个项目每个位置的语义治理政策资源数量。 | 1000 | `aiplatform.googleapis.com/semantic_governance/policy_count` |

### 在 Google Cloud 控制台中查看和修改配额

> **注意：**在开始之前，请确保您已为项目[启用 Agent Platform API](../machine-learning/start/cloud-environment.md)。如果该 API 未启用，则不会显示 Agent Platform 配额。

如需在 Google Cloud 控制台中查看和修改配额，请执行以下操作：

1. 前往**配额和系统限制**页面。
2. 如需调整配额，请在**过滤条件**中复制和粘贴属性 `aiplatform.googleapis.com/semantic_governance/policy_write_requests`。按 **Enter** 键。
3. 点击行末的三个点，然后选择**修改配额**。
4. 在窗格中输入新的配额值，然后点击**提交请求**。

## Gemini Enterprise Agent Platform 上的 RAG 引擎

> Gemini Enterprise Agent Platform 上的 RAG 引擎支持 [VPC-SC 安全控制](security-controls.md)和 CMEK。不支持数据驻留和 AXT 安全控制。

对于使用 RAG 引擎执行检索增强生成 (RAG) 的每项服务，以下配额适用，配额以每分钟请求数 (RPM) 为单位进行计量。

| 服务 | 配额 | 指标 |
| --- | --- | --- |
| RAG 引擎数据管理 API | 60 RPM | `VertexRagDataService requests per minute per region` |
| `RetrievalContexts` API | 600 RPM | `VertexRagService retrieve requests per minute per region` |
| `base_model: textembedding-gecko` | 1,500 RPM | `Online prediction requests per base model per minute per region per base_model` 您可以指定其他过滤条件，即 `base_model: textembedding-gecko` |

适用的限制如下：

| 服务 | 限制 | 指标 |
| --- | --- | --- |
| 并发 `ImportRagFiles` 请求数 | 3 RPM | `VertexRagService concurrent import requests per region` |
| 每个 `ImportRagFiles` 请求的文件数上限 | 10,000 | `VertexRagService import rag files requests per region` |

## Gen AI Evaluation Service

Gen AI Evaluation Service 使用 Gemini 2.5 Flash 作为基于模型的指标的默认评判模型。

对基于模型的指标的单个评估请求可能会导致对 Gen AI Evaluation Service 发出多个底层请求。每个模型的用量在组织级层计算，这意味着定向到评判模型进行模型推理和基于模型的评估的任何请求都会计入模型的用量。下表显示了 Gen AI Evaluation Service 和底层评判模型的配额：

| **请求配额** | **默认配额** |
| --- | --- |
| 每分钟的 Gen AI Evaluation Service 请求数 | 每个区域中每个项目 1,000 个请求 |
| Gemini 吞吐量 | 取决于模型和[使用选项](standard-paygo.md) |
| 并发评估运行作业 | 每个项目在每个区域中可以有 20 个并发评估运行作业 |

如果您在使用 Gen AI Evaluation Service 时收到与配额相关的错误，则可能需要提交配额增加请求。如需了解详情，请参阅[查看和管理配额](https://docs.cloud.google.com/docs/quotas/view-manage?hl=zh-cn)。

| **限制** | **值** |
| --- | --- |
| Gen AI Evaluation Service 请求超时 | 60 秒 |

在新项目中首次使用 Gen AI Evaluation Service 时，您可能会遇到初始设置延迟，最长可达两分钟。如果第一个请求失败，请等待几分钟，然后重试。后续评估请求通常会在 60 秒内完成。

基于模型的指标的输入和输出词元数上限取决于用作评判模型的模型。如需查看模型列表，请参阅 [Google 模型](../models.md)。

### Gemini Enterprise Agent Platform Pipelines 配额

每个调优作业都使用 Gemini Enterprise Agent Platform Pipelines。如需了解详情，请参阅 [Agent Platform Pipelines 配额和限制](../machine-learning/quotas.md#vertex-ai-pipelines)。

## 后续步骤

        概览

### [标准 PayGo](standard-paygo.md)

了解标准随用随付 (Standard PayGo)，这是一种 Agent Platform 使用方案，让您只需为消耗的资源付费，而无需预先做出财务承诺。

        资源

### [Agent Platform 配额和系统限制](../machine-learning/quotas.md)

与 Agent Platform 相关的配额和系统限制，不包括特定于产品的配额和系统限制。

        概览

### [Google Cloud 配额](https://docs.cloud.google.com/docs/quotas/overview?hl=zh-cn)

了解 Google Cloud 如何限制 Google Cloud 项目可使用的资源数量，以及配额如何应用于一系列资源类型，包括硬件、软件和网络组件。
