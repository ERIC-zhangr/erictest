---
title: "扩缩智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale?hl=zh-cn
---

Gemini Enterprise Agent Platform 提供以下功能，可帮助您在生产环境中无缝扩缩智能体。

将 AI 智能体投入生产环境需要高性能运行时和系统化的持续改进方法。随着组织构建复杂、动态的应用，Agent Platform 为开发者提供了一个全代管式环境，用于在全球范围内处理测试、版本管理和可靠性。这样，团队就可以专注于应用创建，因为该平台在四个关键领域提供了基本服务：

- **无服务器效率：**利用全代管式 Agent Runtime 高效部署和扩缩智能体，无需管理底层基础设施，并通过内置的可观测性确保可靠的性能。
- **上下文管理：**利用 Agent Platform 会话和 Agent Platform 记忆库来维护连续对话的状态并检索持久的长期记忆，从而实现高度个性化且自然的用户互动。
- **持续质量改进：**利用示例存储和评估服务来测试、监控和跟踪智能体行为，创建持续反馈环和数据飞轮，以便随着时间的推移迭代优化智能体性能。
- **安全沙盒执行：**通过动态代码执行和 Agent Platform 计算机使用功能，赋能智能体安全地解决复杂计算问题并自动化工作流，使其能够运行脚本或模仿人类与图形界面的交互。

## Agent Runtime

部署、运营和扩缩智能体应用。

### 部署和管理代理

        指南

### [部署代理](scale/runtime/deploy-an-agent.md)

了解根据开发需求在 Agent Platform Runtime 上部署智能体的五种方式。

        指南

### [管理已部署的代理](scale/runtime/manage-deployed-agents.md)

了解如何管理已部署到 Agent Platform 托管式运行时的智能体。

        指南

### [管理智能体访问权限](scale/runtime/manage-agent-access.md)

了解如何管理对部署在 Agent Platform 上的智能体的访问权限，例如智能体身份、服务账号、API 密钥和 OAuth 客户端。

### 监控代理

        指南

### [设置跟踪](scale/runtime/tracing.md)

了解如何在智能体上启用 Cloud Trace，以及如何查看跟踪记录来分析查询响应时间及所执行的操作。

        指南

### [设置日志记录](scale/runtime/logging.md)

了解如何为部署在 Agent Platform 上的智能体设置 Cloud Logging。

        指南

### [设置监控](scale/runtime/monitoring.md)

了解如何使用内置指标、自定义指标和提醒在 Agent Platform 中监控智能体。

### 使用代理

        指南

### [使用智能体](scale/runtime/use-an-agent.md)

将智能体与 Agent Platform Runtime 搭配使用。

        指南

### [使用自定义代理](scale/runtime/use-a-custom-agent.md)

将自定义代理与 Agent Platform Runtime 搭配使用。

        指南

### [使用 LangChain 智能体](scale/runtime/use-a-langchain-agent.md)

将 LangChain 智能体与 Agent Platform Runtime 搭配使用。

        指南

### [使用 LangGraph 智能体](scale/runtime/use-a-langgraph-agent.md)

将 LangGraph 代理与 Agent Platform Runtime 搭配使用。

        指南

### [使用 LlamaIndex 查询流水线智能体](scale/runtime/use-a-llamaindex-agent.md)

将 LlamaIndex Query Pipeline 智能体与 Agent Platform Runtime 搭配使用。

        指南

### [使用 Agent2Agent 智能体](scale/runtime/use-an-a2a-agent.md)

将 Agent2Agent 智能体与 Agent Platform Runtime 搭配使用。

        指南

### [使用智能体开发套件智能体](scale/runtime/use-an-adk-agent.md)

将智能体开发套件 (ADK) 智能体与 Agent Platform Runtime 搭配使用。

        指南

### [使用 AG2 代理](scale/runtime/use-an-ag2-agent.md)

将 AG2 代理与 Agent Platform Runtime 搭配使用。

### 安全性和性能

        指南

### [使用 IAM 代理身份](scale/runtime/agent-identity.md)

了解如何使用 Identity Access Management (IAM) Agent Identity，通过 Agent Platform 提供安全和访问管理功能。

        指南

### [通过 Agent Gateway 路由 Agent Runtime 流量](scale/runtime/agent-gateway-runtime-deploy.md)

了解如何通过 Agent Gateway 路由 Agent Runtime 流量，以实现安全且受管控的连接。

        指南

### [使用双向流式传输](scale/runtime/bidirectional-streaming.md)

了解如何使用双向流式传输通过 Agent Platform 构建实时应用。

        指南

### [优化和扩缩 Agent Platform Runtime 性能](scale/runtime/optimize-and-scale.md)

了解如何使用部署参数优化和扩缩 Agent Platform Runtime 性能的最佳实践。

        指南

### [将 Private Service Connect 接口与 Agent Platform Runtime 搭配使用](scale/runtime/private-service-connect-interface.md)

了解如何配置 Private Service Connect (PSC) 接口，以将代理安全地连接到 VPC 并管理互联网访问。

## 会话

存储用户与智能体之间的单次互动。

        概览

### [会话概览](scale/sessions.md)

了解如何使用会话来维护与智能体的对话状态。

        指南

### [使用智能体开发套件管理会话](scale/sessions/manage-with-adk.md)

了解如何使用智能体开发套件管理会话。

        指南

### [使用控制台或 API 调用管理会话](scale/sessions/manage-with-api.md)

了解如何使用控制台或 API 调用管理会话。

        指南

### [使用 IAM Conditions 控制对会话的访问权限](scale/sessions/iam-conditions.md)

了解如何使用 IAM Conditions 控制对会话的访问权限。

## 反馈服务

        概览

### [反馈服务概览](scale/feedback-service.md)

收集、管理和跟踪用户定性反馈以及系统事件和遥测数据。

        指南

### [使用 Python SDK 或 REST API 管理反馈](scale/feedback-service/manage-with-sdk-or-api.md)

了解如何使用 Python SDK 或 REST API 管理反馈条目和反馈上下文。

        指南

### [在控制台中查看反馈](scale/feedback-service/view-with-ui.md)

了解如何在 的“跟踪记录”标签页上，在跟踪记录事件旁边查看收到的最终用户反馈。

## Agent Platform 记忆库

存储和检索会话信息，打造个性化智能体互动体验

### 开始使用

        概览

### [记忆库概览](scale/memory-bank.md)

了解如何使用记忆库存储长期用户偏好和事实。

        快速入门

### [Memory Bank API 快速入门](scale/memory-bank/api-quickstart.md)

开始使用 Memory Bank API 管理长期记忆。

        快速入门

### [智能体开发套件快速入门](scale/memory-bank/adk-quickstart.md)

构建一个可回忆用户偏好设置的 ADK 智能体。

        指南

### [设置记忆库](scale/memory-bank/setup.md)

了解如何设置记忆库。

### 管理回忆

        指南

### [生成回忆](scale/memory-bank/generate-memories.md)

了解如何在记忆库中生成记忆。

        指南

### [注入事件](scale/memory-bank/ingest-events.md)

了解如何将事件注入记忆库。

        指南

### [内存分析器](scale/memory-bank/profiles.md)

了解如何在记忆库中使用记忆档案。

        指南

### [提取记忆内容](scale/memory-bank/fetch-memories.md)

了解如何提取生成和上传的记忆。

        指南

### [检查内存修订版本](scale/memory-bank/revisions.md)

了解如何检查记忆修订版本。

        指南

### [使用 IAM Conditions 控制对记忆库的访问权限](scale/memory-bank/iam-conditions.md)

了解如何使用 IAM Conditions 控制对 Memory Bank 的访问权限。

## 代码执行

在安全、隔离且受管理的沙盒环境中运行代码

        概览

### [代码执行概览](scale/sandbox/code-execution-overview.md)

简要了解代码执行。

        快速入门

### [代码执行快速入门](scale/sandbox/code-execution-quickstart.md)

开始使用代码执行功能。

## 企业级安全

下表显示了每个 Agent Platform 服务支持哪些企业安全功能：

| 安全功能 | Agent Runtime | 智能体评估 | 会话 | 记忆库 | Example Store | 代码执行 |
| --- | --- | --- | --- | --- | --- | --- |
| [VPC Service Controls](machine-learning/general/vpc-service-controls.md) | 是 | 是 | 是 | 是 | 否 | 是 |
| [客户管理的加密密钥 (CMEK)](https://docs.cloud.google.com/kms/docs/cmek?hl=zh-cn) | 是 | 是 | 是 | 是 | 否 | 是 |
| [数据驻留 (DRZ)](resources/data-residency.md)（静态） | 是 | 是 | 是 | 是 | 否 | 是 |
| [HIPAA](https://cloud.google.com/security/compliance/hipaa?hl=zh-cn) | 是 | 是 | 是 | 是 | 是 | 是 |
| [Agent Platform 中的 Access Transparency](machine-learning/general/access-transparency.md) | 是 | 否 | 是 | 是 | 否 | 否 |
| 访问权限审批 | 是 | 否 | 是 | 是 | 否 | 否 |

> **注意：**对于在 Agent Runtime 上部署的智能体，CMEK 仅在单区域端点上受支持，在多区域端点（`us` 或 `eu`）上不受支持。对于在未部署运行时的情况下创建的独立父实例，为了存储[会话](scale/sessions.md#cmek)或[记忆库](scale/memory-bank.md#cmek)数据，CMEK 在区域和多区域端点（`us` 搭配 `us` 密钥，或 `eu` 搭配 `europe` 密钥）上均受支持，但在 `global` 端点上不受支持。如需了解详情，请参阅[支持的位置](resources/agent-locations.md#multi-regional-and-global-endpoints)。

> **注意：**Agent Platform 记忆库使用生成式 AI 模型来生成记忆。[机器学习 (ML) 处理](resources/data-residency.md)会在 [Agent Platform 记忆库使用的模型端点](scale/memory-bank/setup.md#generation-config)所在的特定单区域或多区域内进行。
