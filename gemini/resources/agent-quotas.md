---
title: "Agent Platform 中代理的配额和系统限制"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas?hl=zh-cn
---

Gemini Enterprise Agent Platform 使用配额和系统限制来维持公平的资源分配、防止服务过载，并帮助您管理资源使用情况。

配额和系统限制类似，但在以下方面有所不同：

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

## 配额

以下配额适用于每个区域中给定项目的 Agent Platform 上部署的智能体：

| 说明 | Quota | 指标 |
| --- | --- | --- |
| 每分钟创建、删除或更新的 Agent Platform 资源数 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_write_requests` |
| 每分钟创建、删除或更新的 Agent Platform 非区域级（全球或多区域）资源数 | 10 | `aiplatform.googleapis.com/non_regional_reasoning_engine_service_write_requests` |
| 每分钟创建、删除或更新的 Agent Platform 会话数 | 100 | `aiplatform.googleapis.com/session_write_requests` |
| 每分钟 `Query` 或 `StreamQuery` Agent Platform 数 | 90 | `aiplatform.googleapis.com/reasoning_engine_service_query_requests` |
| 每分钟向 Agent Platform 会话附加的事件数 | 300 | `aiplatform.googleapis.com/session_event_append_requests` |
| 每分钟创建、删除或更新的 Agent Platform 非区域级（全球或多区域）会话数 | 100 | `aiplatform.googleapis.com/non_regional_session_write_requests` |
| 每分钟向 Agent Platform 非区域级（全球或多区域）会话附加的事件数 | 300 | `aiplatform.googleapis.com/non_regional_session_event_append_requests` |
| Agent Platform 资源数量上限 | 100 | `aiplatform.googleapis.com/reasoning_engine_service_entities` |
| Agent Platform 非区域级（全球或多区域）资源数上限 | 100 | `aiplatform.googleapis.com/non_regional_reasoning_engine_service_entities` |
| 每分钟创建、删除或更新的 Agent Platform 内存资源数 | 100 | `aiplatform.googleapis.com/memory_bank_write_requests` |
| 每分钟从 Agent Platform Memory Bank 中获取、列出或检索的次数 | 300 | `aiplatform.googleapis.com/memory_bank_read_requests` |
| 每分钟创建、删除或更新的 Agent Platform 非区域级（全球或多区域）记忆资源数 | 100 | `aiplatform.googleapis.com/non_regional_memory_bank_write_requests` |
| 每分钟从非区域级（全球或多区域）Agent Platform Memory Bank 中获取、列出或检索的次数 | 300 | `aiplatform.googleapis.com/non_regional_memory_bank_read_requests` |
| 每分钟的沙盒环境（代码执行）执行请求数 | 1000 | `aiplatform.googleapis.com/sandbox_environment_execute_requests` |
| 每个区域的沙盒环境（代码执行）实体数 | 1000 | `aiplatform.googleapis.com/sandbox_environment_entities` |
| 每分钟的沙盒环境（代码执行）写入请求数 | 500 | `aiplatform.googleapis.com/sandbox_environment_write_requests` |
| 每分钟的 A2A 智能体 POST 请求数（例如 `sendMessage` 和 `cancelTask`） | 60 | `aiplatform.googleapis.com/a2a_agent_post_requests` |
| 每分钟的 A2A 智能体 GET 请求数（例如 `getTask` 和 `getCard`） | 600 | `aiplatform.googleapis.com/a2a_agent_get_requests` |
| 每分钟使用 `BidiStreamQuery` API 的并发实时双向连接数 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_concurrent_query_requests` |
| 每个区域每个项目的修订版本数上限 | 6000 | `aiplatform.googleapis.com/agent_engine_revisions_per_project_per_region` |
| 每个智能体的修订版本数上限 | 950 | `aiplatform.googleapis.com/agent_engine_revisions_per_agent` |

> **注意**：每个智能体的修订版本数量上限 (`aiplatform.googleapis.com/agent_engine_revisions_per_agent`) 作为内部系统限制强制执行，不会显示在 Google Cloud 控制台的“配额”页面上。修订版本配额不可调整。不过，Agent Platform 默认会自动清理旧修订版本，以帮助您保持在这些限制范围内。如需了解详情，请参阅[自动垃圾回收](../scale/runtime/manage-revisions-and-traffic.md#garbage-collection)。

### 生产负载的配额管理

随着流量的增加，您可能需要申请提高特定 Agent Platform API 配额，以避免出现 `429 Resource Exhausted` 错误。您可以主动[配置运行时](../scale/runtime/deploy-an-agent.md#customized-resource-controls)并[增加配额](../index.md#request-quota-adjustment)，以确保 Agent Runtime 实例在生产负载下保持响应能力、可伸缩性和可靠性。

如需了解如何优化和扩缩 Agent Runtime 性能，请参阅[优化和扩缩 Agent Runtime 性能](../scale/runtime/optimize-and-scale.md)。

请按照以下步骤估算您的峰值配额要求：

1. 定义变量：

  - **`U`**：同时观看人数峰值（例如 250）。
  - **`X`**：每个用户每分钟的平均请求数（例如 2）。
  - **`Y`**：每个请求生成的平均会话事件数（例如，对于涉及多个工具调用的复杂链，此值为 12）。

2. 计算峰值负载：

  - 计算每分钟查询次数 (QPM) 峰值：U * X
  - 计算每分钟峰值会话事件数：峰值 QPM * Y

3. 申请配额时预留缓冲空间：申请增加配额时，请在计算出的峰值基础上增加缓冲空间（例如 50%），以应对意外的流量高峰。

下表显示了 Agent Platform 的关键性能相关配额的计算，其中使用了示例变量 `peak concurrent users=250`、`average requests per user per minute=2` 和 `average session events generated per request=12`：

| 配额名称 | 配额说明 | 基本计算（峰值） | 建议值（含 50% 缓冲） |
| --- | --- | --- | --- |
| 每分钟查询 Agent Engine 的次数 (`aiplatform.googleapis.com/reasoning_engine_service_query_requests`) | 您的代理每分钟可以接收的 `query` 或 `stream_query` 调用总数。 | `250 users * 2 req/min = 500 QPM` | `500 * 1.5 =` **`750`** |
| 每分钟附加会话事件数 (`aiplatform.googleapis.com/session_event_append_requests`) | 所有正在进行的会话中的轮次或事件数量。 单个查询可以在链中生成多个会话事件，例如： 1. 调用 LLM。 2. LLM 回答：使用工具。 3. 执行工具。 4. 使用工具回答调用 LLM。 5. LLM 给出最终回答。 | `500 QPM * 12 events/req = 6,000` | `6,000 * 1.5 =` **`9,000`** |
| 每分钟会话写入次数 (`aiplatform.googleapis.com/session_write_requests`) | 创建或更新会话资源的速率。此值通常小于或等于查询速率。 | 通常 <= 峰值 QPM (`500`) | 通常 <= 查询配额 (`750`) |

## 申请配额调整

如需调整大多数配额，请使用 Google Cloud 控制台。如需了解详情，请参阅[申请配额调整](https://docs.cloud.google.com/docs/quotas/help/request_increase?hl=zh-cn)。

## Agent Platform 快速模式配额

Agent Platform 免费层级快速模式用户可以免费使用 Agent Platform 服务，但有以下配额限制。如需详细了解免费层级和快速模式，请参阅[快速模式下的 Agent Platform 概览](../models/start/express-mode/overview.md)。

> **注意：**Agent Platform 免费层级快速模式的模型调用配额也有限。如需了解详情，请参阅[快速模式下可用的模型和速率限制](https://cloud.google.com/vertex-ai/generative-ai/docs/start/express-mode/overview?hl=zh-cn#models)。

以下配额适用于每个区域中给定快速模式项目在 Agent Platform 上部署的代理：

| 说明 | Quota | 指标 |
| --- | --- | --- |
| Agent Platform 资源数量上限 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_entities` |
| 每分钟创建、删除或更新的 Agent Platform 资源数 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_write_requests` |
| 每分钟 `Query` 或 `StreamQuery` Agent Platform 数 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_query_requests` |
| 每分钟使用 `BidiStreamQuery` API 的并发实时双向连接数 | 1 | `aiplatform.googleapis.com/reasoning_engine_service_concurrent_query_requests` |
| 每分钟创建、删除或更新的 Agent Platform 会话数 | 10 | `aiplatform.googleapis.com/session_write_requests` |
| 每分钟向 Agent Platform 会话附加的事件数 | 30 | `aiplatform.googleapis.com/session_event_append_requests` |
| 每分钟创建、删除或更新的 Agent Platform 内存资源数 | 10 | `aiplatform.googleapis.com/memory_bank_write_requests` |
| 每分钟从记忆库中获取、列出或检索的次数 | 10 | `aiplatform.googleapis.com/memory_bank_read_requests` |
