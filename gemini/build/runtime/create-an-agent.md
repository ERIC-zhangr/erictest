---
title: "创建代理"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent?hl=zh-cn
---

## 概览

Agent Platform 支持部署使用各种框架构建的智能体。
首先，您必须开发一个可以部署在平台上的智能体。

您还可以使用 Google 构建的预构建智能体，例如用于自主代码安全的 [CodeMender](../../agents/codemender.md) 和用于多步骤研究综合的 [Gemini Deep Research 智能体](../../agents/use-deep-research.md)，或从 [Agent Garden](../agent-garden.md) 中的预构建示例开始。

借助 Agents API，开发者可以根据配置构建和部署智能体。
这些智能体在基于 Linux 的安全沙盒中运行，利用 Antigravity 框架，并提供对工具和技能的访问权限。如需详细了解托管式智能体，请参阅 [Agent Platform 上的 Managed Agents API](../managed-agents.md)。

开发智能体最简单的方法是使用我们提供的框架专用模板。这些模板可处理智能体开发的常见方面，例如序列化对象以及将初始化代码与执行代码分开。我们为以下框架提供模板：

| 框架 | 说明 |
| --- | --- |
| [智能体开发套件 (ADK)](create-an-adk-agent.md) | 根据 Google 内部最佳实践设计，适用于构建 AI 应用的开发者或需要快速开发原型并部署基于代理的强大解决方案的团队。 |
| [Agent2Agent](create-an-a2a-agent.md)（预览版） | [Agent2Agent (A2A) protocol](https://a2a-protocol.org/) 是一种开放标准，旨在让 AI 代理之间实现无缝通信和协作。 |
| [LangChain](create-a-langchain-agent.md) | 由于具有预定义配置和抽象，因此更易于在基本应用场景中实现。 |
| [LangGraph](create-a-langgraph-agent.md) | 用于定义工作流的基于图表的方法，具有高级人机协同 (human-in-the-loop) 和快退/重放功能。 |
| [AG2（以前称为 AutoGen）](create-an-ag2-agent.md) | AG2 提供多代理对话框架，作为构建 LLM 工作流的高级抽象。 |
| [LlamaIndex](create-a-llamaindex-agent.md)（预览版） | LlamaIndex 的查询流水线提供了一个高级接口，用于创建检索增强生成 (RAG) 工作流。 |

如果您的用例与任何框架特定模板都不符，您可以[开发自己的自定义智能体](create-a-custom-agent.md)。

## Agent2Agent (A2A) protocol

如果您要构建多智能体系统，我们强烈建议您查看 [A2A Protocol](https://a2a-protocol.org/)。A2A Protocol 是一种开放标准，可让 AI 智能体之间实现无缝通信和协作，而无需考虑其底层框架。该项目已于 [2025 年 6 月由 Google Cloud 捐赠给了 Linux 基金会](https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/)。
如需使用 A2A SDK 或试用相关示例，请查看相应的 [GitHub 代码库](https://github.com/a2aproject/A2A)。

## 为平台构建

创建要在 Agent Platform 上运行的代理时，请注意，您的代理是在托管环境中执行的。为确保兼容性，请遵循以下模式：

- **对象序列化**：平台会序列化您的智能体对象以进行部署。确保智能体状态和工具可序列化（例如，避免在智能体状态中保留打开的文件句柄或网络套接字）。
- **生命周期分离**：将智能体的初始化逻辑（加载模型、设置工具）与其执行逻辑（处理查询）分开。提供的模板会自动处理此问题。

## 后续步骤

        指南

### [创建自定义智能体](create-a-custom-agent.md)

使用 Agent Platform Runtime 创建自定义智能体。

        概览

### [Agent Platform 上的 Managed Agents API 概览](../managed-agents.md)

了解 Agent Platform 上的 Managed Agents API，这是一个配置驱动型、以 REST 为优先的环境，用于构建自主智能体。

        指南

### [部署代理](../../scale/runtime/deploy-an-agent.md)

了解根据开发需求在 Agent Platform Runtime 上部署智能体的五种方式。

        指南

### [评估智能体](../../optimize/evaluation/evaluate-agents.md)

创建和部署基本智能体，并使用 Gen AI Evaluation Service 评估该智能体

        资源

### [获取支持](../../resources/agent-support.md)

查找 Google Agent Platform 的相关资源和支持。
