---
title: "Agent Platform 上的模型概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models?hl=zh-cn
---

Gemini Enterprise Agent Platform 提供对各种大语言模型 (LLM) 和生成式 AI 模型的访问权限，包括 Google 第一方模型、合作伙伴模型和开放权重模型。本页面提供了这些模型的文档索引，按模型类型、访问选项、功能、自定义、评估和安全性进行整理。

## 开始使用

开始在 Agent Platform 上使用模型。

### [快速入门](models/start.md)

快速开始在平台上调用 API。

### [获取 API 密钥](models/start/api-keys.md)

了解如何创建和管理 API 密钥。

### [设置身份验证](models/start/gcp-auth.md)

配置应用默认凭证。

### [Google GenAI 库](models/start/libraries.md)

下载并安装适用于主要编程语言的库。

## Model Garden

Model Garden 提供了一个集中的位置，可供您探索、测试和部署各种第一方模型、合作伙伴模型和开源模型。

### [Model Garden 概览](models/model-garden/explore-models.md)

探索目录中提供的模型。

### [使用 Model Garden 中的模型](models/model-garden/use-models.md)

了解如何与模型互动和使用模型。

### [快速入门](models/model-garden/quickstart.md)

快速测试模型功能。

### [部署开放模型](models/open-models/deploy-model-garden.md)

有关如何将开放模型从 Model Garden 部署到端点的说明。

## 模型类型

Agent Platform 支持访问多种模型，包括：

### [Google 模型](models/google-models.md)

Google 开发的旗舰模型，包括 Gemini、Gemma、Veo 和 Lyria。

### [合作伙伴模型](models/partner-models/use-partner-models.md)

集成至该平台的领先 AI 提供商的模型，例如 Anthropic Claude、Grok 和 Mistral AI。

### [开放模型](models/open-models/choose-serving-option.md)

支持各种开放权重模型，例如 DeepSeek、Llama 和 Qwen。

## 模型访问和部署

根据模型和您的要求，您可以通过两种方式访问模型：

### [模型即服务 (MaaS)](models/maas/use-open-models.md)

使用托管式 API 访问合作伙伴模型和开放模型，无需管理基础设施。

### [Model Garden](models/model-garden/explore-models.md)

探索、测试和自定义各种第一方、合作伙伴和开源模型。

## 模型功能

探索模型支持的高级功能：

### [长上下文](models/long-context.md)

了解如何使用支持大上下文窗口的模型。

### [思考模型](models/thinking.md)

了解具有推理和思考功能的模型。

### [Computer Use](models/computer-use.md)

关于能够与计算机界面交互的模型的相关文档。

### [边界框检测](models/bounding-box-detection.md)

检测对象并返回坐标。

## 模型自定义（调优）

根据您的具体需求定制模型：

### [模型调优概览](models/tuning.md)

Agent Platform 上的模型调优简介。

### [Gemini 监督式调优](models/tuning.md)

使用监督式训练对 Gemini 模型进行微调。

### [Gemini 偏好调优](models/tuning.md)

使用人类反馈或偏好数据调整模型行为。

### [Gemini 强化学习微调](models/tuning.md)

使用奖励函数优化多步推理和领域性能。

### [调优嵌入](models/tuning.md)

自定义文本或多模态嵌入。

## 模型评估

客观评估模型性能：

### [评估概览](models/evaluation-overview.md)

了解 Gen AI Evaluation Service，包括自适应评分准则。

### [运行评估](models/run-evaluation.md)

如何执行评估作业。

### [使用控制台进行评估](models/evaluation-genai-console.md)

通过 Web 界面引导的工作流。

### [使用 SDK 进行评估](models/evaluation-genai-sdk.md)

使用 Python 进行程序化评估。

## 安全与安保

构建 Responsible AI 应用：

### [安全概览](models/safety-overview.md)

安全功能和内容过滤功能概览。

### [Responsible AI](models/responsible-ai.md)

负责任地使用 AI 的指南和工具。

### [监控滥用行为](models/abuse-monitoring.md)

如何处理滥用行为监控。

## 使用选项

了解可用的使用选项：

### [Flex 随用随付](models/flex-paygo.md)

了解 Flex 价格模式。

### [优先随用随付](models/priority-paygo.md)

了解 Priority 价格模式。

### [标准随用随付](models/standard-paygo.md)

了解标准价格模式。
