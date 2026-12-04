---
title: "Agent Garden"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/agent-garden?hl=zh-cn
---

> **预览**
>
>
>
>
> 此产品或功能受[服务专用条款](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“通用服务条款”部分中的“非正式版产品条款”的约束。
>
>  正式发布前产品和功能“按原样”提供，可能只能获得有限的支持。
>
>  如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。

[Agent Garden](https://console.cloud.google.com/agent-platform/agent-garden?hl=zh-cn) 是 Google Cloud的 Gemini Enterprise Agent Platform 中的一个精选库，其中提供了预构建的代理示例。这些示例旨在通过为常见 AI 模式提供高质量、功能性的模板，帮助开发者快速开始创建 AI 智能体。

Agent Garden 通过提供以下功能，简化了构建复杂 AI 应用的过程：

- **即用型示例**：[检索增强生成 (RAG)](https://console.cloud.google.com/agent-platform/agent-garden/samples/retrieval-augmented-generation?hl=zh-cn) 等模板，这些模板带有预配置的逻辑。
- **可自定义的逻辑**：虽然这些示例开箱即用，但它们提供了[对 GitHub 源代码的访问权限](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/agents)，以便进行深度自定义。
- **集成式基础架构**：智能体旨在与其他 Agent Platform 组件（例如 **Gemini Enterprise Agent Platform 上的 RAG 引擎**、**Gemini Enterprise Agent Platform 上的 Vector Search** 和 **Gemini 模型**）无缝协作。
- **专注于应用场景**：每个智能体都针对特定任务量身定制，例如基于文档的客户服务或行业特定研究整合。

## 部署步骤

如需从 Agent Garden 部署代理示例，请按以下步骤操作：

1. 前往 [Agent Platform 控制台](https://console.cloud.google.com/agent-platform/?hl=zh-cn)，然后从左侧菜单的 **Agent Builder** 部分中选择 **Agent Garden**，以访问 Agent Garden。
2. 选择符合您需求的示例。例如，[检索增强生成 (RAG)](https://console.cloud.google.com/agent-platform/agent-garden/samples/retrieval-augmented-generation?hl=zh-cn) 示例非常适合构建基于事实的问答系统。
3. 配置以下环境设置：

  - **项目**：确保您位于正确的 Google Cloud 项目中。
  - **区域**：为您的部署选择一个受支持的区域。
  - **模型选择**：选择智能体将使用的模型（例如 Gemini 3 Flash）。

4. 点击**部署**，然后选择[下一部分](../index.md#deployment-options)中所述的部署选项之一。
5. 点击**创建**或**确认**以初始化代理。系统将预配必要的资源。您可以在通知栏或“Agent Runtime”部分跟踪进度。

### 部署方案

部署代理时，您可以从以下三个选项中选择一个：

#### 使用 Agents CLI 进行部署

此方法是使用 [Agents CLI](https://google.github.io/agents-cli/guide/getting-started/) 从 Agent Garden 部署智能体的标准且最直接的路径。它非常适合学习者、原型设计和快速测试，因为它提供了一个包含基础监控资源的部署解决方案。

- **工具和方法**：按下**部署**按钮会打开一个命令行界面 (CLI)，其中包含已填充的命令。在系统提示时输入区域。
- **目标环境**：将智能体部署到 Agent Runtime 实例中。

#### 使用 App Design Center 部署端到端实现

此选项适用于全面的企业级部署。它使用应用设计中心，提供低代码可视化“ClickOps”配置体验。您可以复制和自定义 Google 提供的模板，例如[简单 Agent Platform](https://docs.cloud.google.com/application-design-center/docs/simple-agent-platform?hl=zh-cn) 或[具有治理功能的 Agent Platform](https://docs.cloud.google.com/application-design-center/docs/agent-platform-with-governance?hl=zh-cn)。然后，使用自定义模板来标准化您部署的每个代理的架构。

- **目标环境**：在应用中部署智能体，应用是可用于生产用途的基础设施和配置的复杂分组。
- **应用场景**：此选项提供整个企业部署堆栈，与更简单的部署方法相比，具有显著优势，包括：

  - 管理第 0 天、第 1 天和第 2 天的部署后体验。
  - 运营信息中心、FinOps 费用优化和版本控制。
  - 安全、合规和 CI/CD/GitOps 集成。

#### 使用 Agents CLI 部署并注册到 Gemini Enterprise

此选项侧重于使可用于生产用途的代理在企业生态系统中可被发现和治理。

- **流程**：首先使用 [Agents CLI](https://google.github.io/agents-cli/guide/getting-started/) 等工具将智能体部署到代管式运行时（例如 Agent Runtime）。关键的第二步是向 Gemini Enterprise 注册。
- **目标环境**：Gemini Enterprise 应用，使用 Agent Platform Agent Runtime 作为运行时。
- **应用场景**：注册是连接代理后端逻辑与 Gemini Enterprise 编排层的关键桥梁。

## 部署后和测试

部署完成后，您可以通过多种方式与新智能体互动：

- **预览**：使用**打开智能体**按钮，立即在聊天界面中测试智能体的性能。
- **调试**：切换**显示调试面板**，查看智能体正在执行的底层推理、工具调用和检索步骤。
- **扩展**：使用**工具**菜单将智能体连接到外部 API 或私有数据存储区。

> **提示：**如果您想修改核心行为，请使用示例页面上的[打开 GitHub](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/agents) 链接克隆代码库，并使用 Agent Platform SDK 部署自定义版本。

## 参考代码示例和 GitHub 代码库

如需加速自定义代理开发、测试部署模式并探索生产架构，请探索以下官方 Google Cloud 代码库和参考示例：

- **[Agent Garden 生成式 AI 示例](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/agents)**：官方 Google Cloud 生成式 AI GitHub 代码库中预构建的智能体模板、RAG 工作流和多智能体交互模式。
- **[智能体开发套件 (ADK) 代码配方](https://github.com/google/adk-recipes)**：可用于生产环境用途的配方，用于通过 ADK 构建智能体，包括数据库工具箱、RAG 检索、跨会话记忆以及 Python 和 Java 中的多智能体协作。
- **[多租户智能体 AI Terraform 蓝图](https://github.com/GoogleCloudPlatform/architecture-center-samples/tree/main/terraform-google-multi-tenant-agentic-ai)**：Cloud 架构中心提供的声明式 Terraform 配置文件和部署脚本，用于预配具有集中治理、负载均衡和 Model Armor 的多租户智能体系统。
- **[应用 AI 工程示例](https://github.com/GoogleCloudPlatform/applied-ai-engineering-samples)**：使用 Google Cloud AI 和智能体技术构建的端到端企业解决方案模板和参考架构。
- **[Agent Starter Pack](https://github.com/GoogleCloudPlatform/agent-starter-pack)**：用于企业代理部署的生产环境模板和 CI/CD 部署流水线。
