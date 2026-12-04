---
title: "Gemini Robotics ER 2"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2?hl=zh-cn
---

> **预览**
>
>
>
>
> 此功能为生成式 AI 预览版产品，受[《服务专用条款》](https://docs.cloud.google.com/terms/service-terms?hl=zh-cn#1)的“非正式版产品条款”以及[《适用于生成式 AI 预览版产品的附加条款》](https://cloud.google.com/terms/genai-preview-products?hl=zh-cn)的约束。正式发布前功能“按原样”提供，可能只能获得有限的支持。如需了解详情，请参阅[发布阶段说明](https://cloud.google.com/products/?hl=zh-cn#product-launch-stages)。
>
>
>
>
> 对于此生成式 AI 预览版产品，客户可以选择将其用于生产或商业目的，或向第三方披露生成的输出，并可以按照[《云端数据处理附录》](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)中的说明处理个人数据，但需遵守您访问 Google Cloud 时所依据的协议中的相关义务和限制。

Gemini Robotics ER 2 (`gemini-robotics-er-2-preview`) 是 Gemini Enterprise Agent Platform 上提供的一款*视觉语言模型* (VLM)，可对机器人的物理环境进行精确推理。它基于 Gemini 3.5 Flash 构建，专注于具身推理能力，例如空间推理、指向、仪器读取、机器人视频理解（包括时刻查找和进度分类）以及多步骤机器人和工具编排。

如需查看设置说明、代码示例和功能指南，请参阅 [Gemini Robotics ER 2 概览](gemini-robotics-er.md)。

[在 Agent Studio 中试用](https://console.cloud.google.com/agent-platform/studio/multimodal?mode=prompt&model=gemini-robotics-er-2-preview&hl=zh-cn)
[在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-robotics-er-2-preview-info?hl=zh-cn)
[部署示例应用](https://console.cloud.google.com/agent-platform/studio/multimodal?mode=prompt&model=gemini-robotics-er-2-preview&deploy=true&hl=zh-cn)
[开发者指南](gemini-robotics-er.md)
[价格](../../generative-ai/pricing.md#gemini-robotics)

注意：“部署示例应用”需要一个启用了结算功能和 Agent Platform API 的 Google Cloud 项目。

| 模型 ID | `gemini-robotics-er-2-preview` |  |
| --- | --- | --- |
| 模态 | description 文本 输入和输出 photo 图片 仅输入 mic 音频 仅输入 videocam 视频 仅输入 |  |
| token 数量上限 | 输入 token 限制 | 131,072 |
| 输出 token 限制 | 65536 |  |
| 功能 | - [思考型](../thinking.md) 支持 - [系统指令](../prompts/system-instruction-introduction.md) 支持 - [结构化输出](../capabilities/control-generated-output.md) 支持 - [上下文缓存](../context-cache/context-cache-overview.md) 隐式上下文缓存（内存中） 支持 - [RAG 引擎](../../build/rag-engine/rag-overview.md) 不支持 - [调优](../tuning.md) 不支持 - [智能体视频理解](../capabilities/video-understanding.md#agentic-video-processing) 不支持 |  |
| 工具 | - [接地](../grounding/overview.md) Google 搜索、Google 地图 支持 - [代码执行](../tools/code-execution.md) 支持 - [函数调用](../tools/function-calling.md) 支持 - [网址上下文](../url-context.md) 支持 - [计算机使用](../computer-use.md) 不支持 |  |
| API | - [GenerateContent API](../../reference/models/inference.md) 支持 - [Interactions API](../capabilities/interactions.md) 不支持 - [Gemini Live API](../live-api.md) 不支持 - [Count Tokens API](../capabilities/get-token-count.md) 支持 - [Chat Completions API](../migrate/openai/overview.md) 不支持 |  |
| 使用选项 | - [预配吞吐量](../provisioned-throughput.md) 不支持 - [批量推理](../capabilities/batch-inference.md) 不支持 - [Pay-as-you-go](../deploy/consumption-options.md) 标准随用随付 支持 - [延迟层级](../deferred-tier.md) 不支持 - [固定配额](../quotas.md) 不支持 |  |
| 支持的区域 | **[模型可用性](../../resources/locations.md)** | - 全球：`global` |
| **[标准 PayGo](../standard-paygo.md)** | - 全球：`global` |  |
| 配额限制 | 每个项目默认每分钟 250 个请求 (RPM)（200 到 300 RPM，具体取决于项目配额层级） |  |
| 版本 | - `gemini-robotics-er-2-preview` |  |
