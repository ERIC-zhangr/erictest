---
title: "反馈服务概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/feedback-service?hl=zh-cn
---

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

借助 Gemini Enterprise Agent Platform Feedback 服务，您可以收集和分析用户与智能体互动时的反馈。它提供必要的基础设施，让您无需维护自己的反馈数据库。该服务会存储用户回应，并将其与相应的对话事件时间轴相关联。

您可以通过直接与 Feedback Service API 集成或使用 SDK，开始收集最终用户对智能体的反馈。借助该 API 和 SDK，您可以使用标准 CRUDL（创建、检索、更新、删除和列出）操作来管理反馈条目，并通过 `FeedbackContext` 资源将其他对话详细信息附加到反馈条目。

如需了解详情，请参阅[使用 Python SDK 或 REST API 管理反馈](feedback-service/manage-with-sdk-or-api.md)或[在控制台中查看反馈](feedback-service/view-with-ui.md)。

## 核心概念

- **反馈条目：**跟踪最终用户提供的离散定性数据。每个条目都会捕获二元情感、特定反馈标签和可选的自由格式文本。
- **反馈类型：**最终用户的二元情感，由 `thumbs_up` 和 `thumbs_down` 表示。
- **会话 ID (`session_id`) 和事件 ID (`event_id`)：**必填字段，用于将反馈与特定对话轮次或事件相关联。
- **反馈上下文：**附加到反馈条目的可选资源，用于存储转录内容或对话日志，即使原始会话被删除，也能保留上下文。此资源可以存储整个对话或用户选择的消息，具体取决于您选择包含的内容。
- **反馈标签：**用于指定操作问题或成功结果性质的分类。

  - 正面反馈标签（通常与 `thumbs_up` 搭配使用）包括：

    - `accurate`
    - `complete`
    - `helpful`
    - `on_topic`
    - `fast`
    - `safe`
    - `factual`
    - `tool_success`

  - 负面反馈标签（通常与 `thumbs_down` 搭配使用）包括：

    - `inaccurate`
    - `incomplete`
    - `unhelpful`
    - `off_topic`
    - `too_slow`
    - `unsafe`
    - `hallucination`
    - `tool_error`

## 准备工作

如需使用 Feedback 服务，请确保您满足以下条件：

- 现有的 Agent Runtime 实例。如需了解详情，请参阅[开发智能体开发套件 (ADK) 智能体](../build/runtime/create-an-adk-agent.md)。
- 可选：如需在控制台中查看跟踪事件旁边的反馈条目，请确保您的 Agent Runtime 实例已启用[跟踪](runtime/tracing.md)。

### 获取所需的角色

如需获得使用反馈服务所需的权限，请让您的管理员为您授予项目的以下 IAM 角色：

- 全部：[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) (`roles/aiplatform.user`)

如需详细了解如何授予角色，请参阅[管理对项目、文件夹和组织的访问权限](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn)。

您也可以通过[自定义角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles?hl=zh-cn)或其他[预定义角色](https://docs.cloud.google.com/iam/docs/roles-overview?hl=zh-cn#predefined)来获取所需的权限。

如果您要从 Google Cloud向 Feedback 服务发出请求，请确保您的服务账号具有必要的权限。用户管理的服务账号必须具有 [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.user) 权限才能与 Feedback 服务交互。

[Reasoning Engine Service Agent](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform?hl=zh-cn#aiplatform.reasoningEngineServiceAgent) 已经拥有管理反馈所需的权限，因此来自 Agent Runtime 的出站请求应该已经拥有访问反馈服务的权限。

## 后续步骤

- [使用 Python SDK 或 REST API 管理反馈](feedback-service/manage-with-sdk-or-api.md)
- [在 Google Cloud 控制台中查看反馈](feedback-service/view-with-ui.md)
