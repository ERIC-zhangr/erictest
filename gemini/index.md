---
title: "借助 Gemini Enterprise Agent Platform ，构建、扩缩、治理和优化智能体"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform?hl=zh-cn
---

# 借助 Gemini Enterprise Agent Platform，构建、扩缩、治理和优化智能体

**Gemini Enterprise Agent Platform** 是我们开放而全面的平台，可帮助企业快速构建、扩缩、治理和优化依托企业自身数据的企业级智能体。该平台提供全栈技术支撑与丰富的开发者自主选择空间，助您将应用及工作流转变为功能强大、可靠稳定的智能体系统，并实现全球范围的规模化部署。

[API 快速入门](models/start.md)
[在 Agent Studio 中开始使用](https://console.cloud.google.com/agent-platform/studio?hl=zh-cn)
[获取 API 密钥](https://console.cloud.google.com/agent-platform/studio/settings/api-keys?hl=zh-cn)

![](https://www.gstatic.com/images/branding/productlogos/gemini_2025/v1/192px.svg)

## 构建 可用于生产用途的智能体所需的一切

### 构建

- 使用 Agent Platform 构建

        了解可用于通过 Agent Platform 构建智能体的各种工具和服务。

  [arrow_outward](build.md)
- 智能体开发套件

        智能体开发套件 (ADK) 是一个不限模型的模块化框架，旨在让复杂 AI 智能体的构建和部署过程更接近于标准软件开发。

  [arrow_outward](build/adk.md)
- Agent Garden

        探索 Google 的预构建代理库。

  [arrow_outward](build/agent-garden.md)
- Agent Studio

        低代码画布，用于设计复杂的多智能体推理循环。

  [arrow_outward](agent-studio.md)
- Skill Registry

        Skill Registry 是一个安全、私密且低延迟的代码库，用于管理和发现智能体技能。

  [arrow_outward](build/skill-registry.md)
- RAG 引擎

        RAG 引擎可帮助您将私有数据安全地连接到 LLM，通过为模型提供相关的、上下文丰富的信息，减少幻觉并提高回答准确性。

  [arrow_outward](build/rag-engine/rag-overview.md)
- Vector Search

        Vector Search 是一款 AI 原生搜索引擎，将存储和检索功能整合到一个可伸缩、自动调优的平台中，从而简化了 AI 应用的数据存储、搜索和管理方式。

  [arrow_outward](build/vector-search/setup.md)
- Managed Agents API

        一种配置驱动型、以 REST 为优先的 API，用于在全代管式沙盒中构建自主智能体。

  [arrow_outward](build/managed-agents.md)

### 扩缩

- 部署智能体

        使用 Python SDK、源文件或容器映像在 Agent Engine 上部署智能体。

  [arrow_outward](scale/runtime/deploy-an-agent.md)
- 管理已部署的智能体

        管理和更新已部署的智能体，包括伸缩和资源分配。

  [arrow_outward](scale/runtime/manage-deployed-agents.md)
- 使用智能体

        使用 API 或 SDK 与已部署的智能体进行交互。

  [arrow_outward](scale/runtime/use-an-agent.md)
- Agent Platform 会话

        管理多轮互动的对话会话和状态。

  [arrow_outward](scale/sessions.md)
- Agent Platform 记忆库

        存储和检索智能体的长期记忆，以维护上下文。

  [arrow_outward](scale/memory-bank.md)
- 设置记忆库

        为智能体配置和初始化记忆库。

  [arrow_outward](scale/memory-bank/setup.md)
- 生成记忆

        从智能体互动中提取并保存记忆。

  [arrow_outward](scale/memory-bank/generate-memories.md)
- 提取记忆

        检索存储的记忆，为智能体执行提供上下文。

  [arrow_outward](scale/memory-bank/fetch-memories.md)

### 治理

- Agent Gateway

        用于路由、保护和监控智能体流量的集中式网关。

  [arrow_outward](govern/gateways/agent-gateway-overview.md)
- 语义治理

        配置政策，确保代理行为安全合规。

  [arrow_outward](govern/policies/configure-semantic-governance.md)
- 内容安全

        监控和过滤智能体输入和输出，确保安全。

  [arrow_outward](govern/monitor-content-security.md)
- 身份和 IAM

        使用 Google Cloud IAM 管理智能体的访问权限控制和权限。

  [arrow_outward](govern/policies/assign-identity-iam.md)
- 共享代理

        在项目或组织之间安全地共享代理。

  [arrow_outward](govern/share-agent.md)

### 优化

- 智能体评估

        了解评估概念以及如何评估智能体性能。

  [arrow_outward](optimize/evaluation/agent-evaluation.md)
- 可观测性概览

        监控代理健康状况、延迟时间和资源用量。

  [arrow_outward](optimize/observability/overview.md)
- 跟踪记录

        通过详细的执行跟踪记录，调试复杂的推理循环和工具调用。

  [arrow_outward](optimize/observability/traces.md)
- 拓扑

        直观呈现智能体架构和依赖关系图。

  [arrow_outward](optimize/observability/topology.md)
- 离线评估

        对静态数据集运行评估，以衡量质量和延迟时间。

  [arrow_outward](optimize/evaluation/evaluate-offline.md)
- 模拟评估

        模拟用户互动，并根据自定义标准评估智能体行为。

  [arrow_outward](optimize/evaluation/evaluate-simulated.md)
- 在线监控

        在生产环境中持续监控和评估智能体性能。

  [arrow_outward](optimize/evaluation/evaluate-online.md)
- 优化提示

        自动调整和优化提示，以提高智能体回答质量和效率。

  [arrow_outward](optimize/evaluation/optimize-agent.md)

## 专为开发者打造， 专为企业设计

- Gemini

        高级推理优先模型，针对复杂的 Agentic Workflows 和编码进行了优化。采用 Gemini 3.1 Pro 和 Gemini 3 Flash。

  [arrow_outward](models/google-models.md#gemini-models)
- Veo

        高质量视频生成模型，可根据文本或图片提示生成电影级视频。采用 Veo 3.1。

  [arrow_outward](models/google-models.md#veo-models)
- Lyria

        根据简单的文本和图片提示，生成完整长度的音乐曲目和音频片段。采用 Lyria 3。

  [arrow_outward](models/google-models.md#lyria-models)
- 合作伙伴模型

        访问以托管式 API 形式提供的精选第三方模型。包括 Claude、Grok 和 Mistral。

  [arrow_outward](models/partner-models/use-partner-models.md)
- 开放模型

        从各种开放权重模型中进行选择，并选择最佳服务选项。包括 Llama、DeepSeek、Mistral 和 Qwen。

  [arrow_outward](models/open-models/choose-serving-option.md)

## 详细了解 Agent Platform

如需了解 Google Cloud 产品的高级产品概览和营销详情，请访问 Gemini Enterprise Agent Platform 产品页面。

[前往 Agent Platform 产品页面](https://cloud.google.com/products/gemini-enterprise-agent-platform?hl=zh-cn)
