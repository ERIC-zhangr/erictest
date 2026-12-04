---
title: "Agent Studio 概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio?hl=zh-cn
---

Agent Studio 提供了一个集中式协作工作区，用于探索模型、优化系统指令和优化提示。通过将内置体验与更广泛的 Google Cloud 生态系统集成，Agent Studio 可帮助您将创新想法转化为可用于生产用途的生成式 AI 解决方案。

[前往 Studio](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)

## 主要功能

- **[交互式画布视图](https://console.cloud.google.com/agent-platform/studio/agent-designer/edit/new?hl=zh-cn)：**一个双窗格工作区，可让您预览和编辑正在开发的工件的代码，确保从视觉设计到实现无缝过渡。
- **[提示优化和比较](https://console.cloud.google.com/agent-platform/studio/multimodal?hl=zh-cn)：**使用内置的自然语言工具自动生成系统指令，并进行对照比较，以测试不同的指令和模型对代理行为的影响。
- **[高效的开发者工作流](agent-studio/agent-studio-capabilities.md#studio_discovery_and_development)：**通过摘要历史记录**迷你地图**浏览大型提示。使用**斜杠命令**或通过 Google Cloud 寻求帮助，以管理工具、处理对话上下文并快速生成示例代码。
- **接地和 RAG：**通过将智能体与 **[Google 搜索](models/grounding/grounding-with-google-search.md)**和 **[Google 地图](models/grounding/grounding-with-google-maps.md)**中的实时数据接地，提高回答准确率；或者使用 **[Gemini Enterprise Agent Platform 上的 RAG 引擎](build/rag-engine/rag-overview.md)**、**[Gemini Enterprise Agent Platform 上的 Agent Search](models/grounding/grounding-with-vertex-ai-search.md)** 或 **[Elasticsearch](models/grounding/grounding-with-elasticsearch.md)** 集成您自己的企业数据。
- **精细控制和设置：**通过可调节的**[思考级别](models/thinking.md)**、**[结构化输出](models/capabilities/control-generated-output.md)**要求和可自定义的**[安全过滤器](models/capabilities/configure-safety-filters.md)**，微调模型性能。

Agent Studio 提供[高级模型访问权限](models/google-models.md)。使用 Google 最强大的模型进行构建，包括用于推理的 **Gemini 3.7 Flash**、用于低延迟图片生成的 **Nano Banana 2**，以及用于高质量视频生成的 **Veo 3.1**。

体验与更广泛的 Google Cloud 生态系统的无缝云原生集成，让您能够访问 API 和部署。

## 后续步骤

        指南

### [Agent Studio 功能](agent-studio/agent-studio-capabilities.md)

了解 Agent Studio 的功能。

        快速入门

### [Agent Studio 快速入门：向 Gemini 发送文本提示词](agent-studio/quickstart.md)

了解如何使用 Agent Studio 向 Gemini 发送文本提示词。

        指南

### [将提示部署为 Web 应用](agent-studio/deploy-vais-prompt.md)

按照指南，在 Agent Studio 中将提示部署为 Web 应用。
