---
title: "Gemini Enterprise Agent Platform 合作伙伴模型（适用于 MaaS）"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models?hl=zh-cn
---

Gemini Enterprise Agent Platform 支持一组精选的由 Google 合作伙伴开发的模型。合作伙伴模型可与 [Gemini Enterprise Agent Platform](../../index.md) 搭配，作为模型即服务 (MaaS) 使用，并作为托管式 API 提供。使用合作伙伴模型时，您可以继续向 Gemini Enterprise Agent Platform 端点发送请求。合作伙伴模型是无服务器服务，因此您无需预配或管理基础设施。

您可以使用 Model Garden 发现合作伙伴模型，还可以使用 Model Garden 部署模型。如需了解详情，请参阅[在 Model Garden 中探索 AI 模型](../model-garden/explore-models.md)。您可以在 Model Garden 中的模型卡片上找到每个可用合作伙伴模型的信息，但本指南仅记录了与 Gemini Enterprise Agent Platform 搭配，作为 MaaS 执行的第三方模型。

Anthropic 的 Claude 和 Mistral 模型是可在 Gemini Enterprise Agent Platform 上使用的第三方托管式模型的示例。

> Anthropic 强制执行禁止某些转销商转销其产品的政策。如果您的 Google Cloud 结算账号由受限转销商管理，您将无法接受《服务条款》或启用 Claude 模型。如果发生这种情况，请直接与您的转销商联系。

## 合作伙伴模型

以下合作伙伴模型在 Gemini Enterprise Agent Platform Model Garden 上以托管式 API 的形式 (MaaS) 提供：

| 模型名称 | 模态 | 说明 | 快速入门 |
| --- | --- | --- | --- |
| GPT 6.2 Astra（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | OpenAI 推出的功能强大的合作伙伴模型，专为要求严苛的专业工作而打造，例如复杂编码和遵循模板的可交付成果。 | [模型详情](openai/gpt-6-2-astra.md) |
| GPT 6.2 Sol（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | OpenAI 推出的快速、多功能合作伙伴模型，专为日常专业工作而打造，例如功能实现、调试、代码审核和重复性工作流。 | [模型详情](openai/gpt-6-2-sol.md) |
| GPT 6.0 Astra（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | OpenAI 旗下功能最强大的合作伙伴模型，专为复杂的多步推理、困难的工程任务和长跨度智能体工作流而打造。 | [模型详情](openai/gpt-6-astra.md) |
| GPT 6.1 Sol（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | OpenAI 推出的旗舰级合作伙伴模型，专为自主编码、智能体工具编排和复杂分析工作负载而打造。 | [模型详情](openai/gpt-6-1-sol.md) |
| GPT 6.1 Terra（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | OpenAI 推出的高吞吐量、成本均衡的推理模型，专为通用企业工作负载和高容量自动化而打造。 | [模型详情](openai/gpt-6-1-terra.md) |
| GPT 6.0 Luna（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | OpenAI 推出的低延迟合作伙伴模型，专为快速交互式编码辅助和对延迟敏感的企业工作负载而优化。 | [模型详情](openai/gpt-6-luna.md) |
| Meta 的 Muse Wonder（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | Meta 的 Muse Wonder 是一款高性能推理模型，专为复杂软件工程和长跨度智能体工作而设计，包括多步骤编码、自主智能体和计算机使用。 | [模型详情](meta/muse-wonder-1-0.md) |
| Meta 的 Muse Ember（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | Meta 的 Muse Ember 是一款高效的推理模型，具有 100 万 token 的上下文窗口，适用于工具调用、编码子任务、路由、提取和长文档等高容量智能体任务。 | [模型详情](meta/muse-ember-1-0.md) |
| Meta 的 Muse Spark 1.3（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言、视觉 | Meta 的 Muse Spark 1.3 是一款推理模型，专为 Agentic Workflows 和竞技编程而训练。它支持内置工具调用，并支持 Model Context Protocol (MCP) 和 100 万 token 的上下文窗口，可用于执行多步骤任务。 | [模型详情](meta/muse-spark-1-3.md) |
| Grok 4.7 | 语言 | xAI 推出的一款高性能模型，专为编码和知识工作而打造。它会花更多时间处理困难任务，并检查自己的工作。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.7?hl=zh-cn) |
| Grok 4.6 | 语言 | xAI 推出的一款高性能模型，专为编码、智能体任务和知识工作而打造。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.6?hl=zh-cn) |
| Grok 4.3（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言 | xAI 的高性能模型。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.3?hl=zh-cn) |
| Grok 4.20（推理）（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言 | Grok 4.20（推理）是 xAI 推出的一款高性能模型，具有低幻觉率。它擅长文档理解任务和长跨度智能体工具调用。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.20-reasoning?hl=zh-cn) |
| Grok 4.20（非推理）（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言 | Grok 4.20（非推理）是 xAI 推出的一款高性能非思考模型，具有低幻觉率。它在客户支持和分类等对延迟敏感的应用场景中表现出色。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.20-non-reasoning?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Haiku 5.5 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Haiku 5.5 是一款高性能、高性价比的模型，专为大规模编码、子智能体和延迟敏感型体验而构建。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-5-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Sonnet 5.5 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Sonnet 5.5 专为大规模编码、智能体和专业工作而打造。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Sonnet 5 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Sonnet 5 专为大规模编码、智能体和专业工作而打造。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Opus 5.5 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Opus 5.5 是 Anthropic 最先进的 Opus 模型，可为长期运行的智能体提供支持，同时提升编程和专业工作表现。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Opus 5 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Opus 5 是 Anthropic 推出的一款高智能模型，专为编码、智能体和专业工作而构建。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Fable 5.2 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Fable 5.2 专为技术和科学工作而设计，包括编码和金融。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Fable 5.1 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Fable 5.1 针对自主知识工作和编码进行了优化，可处理长时间运行的复杂异步任务。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Fable 5 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Fable 5 是 Anthropic 推出的一款模型，专为自主知识工作和编码而设计，适用于复杂的多天项目。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Opus 4.8 | 语言、视觉 | Claude Opus 4.8 是一款高智能 Opus 模型，专为编程和智能体而构建，能够为企业级工作流提供更深层次的推理。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-8?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Opus 4.7 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Opus 4.7 是 Anthropic 的高智能模型，在编码、智能体、计算机使用和企业工作流方面均表现卓越。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-7?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Sonnet 4.6 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Sonnet 4.6 具备大规模前沿智能能力，专为编码、代理和企业工作流而打造。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-6?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Opus 4.6 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Opus 4.6 是 Anthropic 的高智能模型，在编码、代理、计算机使用和企业工作流方面均表现卓越。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-6?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Opus 4.5（已弃用） | 语言、视觉 | Google Cloud 上的 Anthropic Claude Opus 4.5 是 Anthropic 的一款高智能模型，在编码、代理、操作电脑和企业工作流方面均表现卓越。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Sonnet 4.5（已弃用） | 语言、视觉 | Anthropic 的中型模型，可为实际应用中的智能体提供在编码、计算机使用、网络安全和处理电子表格等办公文件方面的功能。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude Haiku 4.5 | 语言、视觉 | Google Cloud 上的 Anthropic Claude Haiku 4.5 是一款高性能模型，适用于各种应用场景和编码任务，能够以合适的速度和成本效益为免费产品和大批量用户体验提供支持。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-4-5?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude 3.5 Sonnet v2 | 语言、视觉 | Google Cloud 上的 Claude 3.5 Sonnet 是一款高性能模型，可用于处理实际的软件工程任务和智能体功能。Google Cloud 上的 Claude 3.5 Sonnet 依靠与其前代产品相同的价格和速度实现了这些进步。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-sonnet-v2?hl=zh-cn) |
| Google Cloud 上的 Anthropic Claude 3.5 Sonnet | 语言 | Google Cloud 上的 Claude 3.5 Sonnet 凭借 Google Cloud 上的 Anthropic 中端模型 Claude 3 Sonnet 的速度和成本，在 Anthropic 的多种评估中优于 Google Cloud 上的 Anthropic Claude 3 Opus。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-sonnet?hl=zh-cn) |
| Jamba 1.5 Large（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言 | AI21 Labs 的 Jamba 1.5 Large 旨在提供优质的回答、高吞吐量，并且价格与同类别的其他模型相比具有竞争力。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/ai21/model-garden/jamba-1.5-large?hl=zh-cn) |
| Jamba 1.5 Mini（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)） | 语言 | AI21 Labs 的 Jamba 1.5 Mini 在质量、吞吐量和低成本方面取得了良好的平衡。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/ai21/model-garden/jamba-1.5-mini?hl=zh-cn) |
| Mistral Medium 3 | 语言 | Mistral Medium 3 是一款多用途的模型，可以处理包括编程、数学推理、理解长文档、总结和对话在内的各种任务。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-medium-3?hl=zh-cn) |
| Mistral OCR (25.05) | 语言、视觉 | Mistral OCR (25.05) 是一款用于文档理解的光学字符识别 API。模型能够理解文档的每个元素，例如媒体、文本、表格和方程式。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-ocr-2505?hl=zh-cn) |
| Mistral Small 3.1 (25.03) | 语言 | Mistral Small 3.1 (25.03) 是 Mistral Small 模型的一个版本，具有多模态功能和更长的上下文长度。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-small-2503?hl=zh-cn) |
| Codestral 2 | 语言、代码 | Codestral 2 是 Mistral 的代码生成专用模型，专门用于高精确度的中间填充 (FIM) 补全，可通过共享指令和补全 API 端点帮助开发者编写代码并与代码交互。 | [模型卡片](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/codestral-2?hl=zh-cn) |

## 使用 Gen AI Evaluation Service 评估合作伙伴模型

Gen AI Evaluation Service 支持评估合作伙伴模型，例如 Anthropic 和 Llama 模型。Model Garden 支持合作伙伴模型评估，因此您必须先启用[模型](https://console.cloud.google.com/agent-platform/model-garden?hl=zh-cn)，然后才能对合作伙伴模型运行评估。

如需了解详情，请参阅[使用控制台执行评估](../evaluation-genai-console.md)。

## 具有容量保证的 Gemini Enterprise Agent Platform 合作伙伴模型价格

Google 为部分合作伙伴模型提供预配吞吐量，以固定费用为您的模型预留吞吐量。您可以决定吞吐量容量以及在哪些区域预留该容量。由于预配吞吐量请求的优先级高于标准随用随付请求，因此预配吞吐量可提高可用性。当系统过载时，只要吞吐量不超过预留吞吐量容量，您的请求仍可完成。如需详细了解或订阅此服务，请[与销售人员联系](https://cloud.google.com/contact/?hl=zh-cn)。

## 区域、全球和多区域端点

对于区域端点，请求会从您指定的区域进行处理。如果您有数据驻留要求，或者模型不支持全球端点，请使用区域端点。

当您使用全球端点时，Google 可以使用您所用模型支持的任何区域来处理和提供请求，这在某些情况下可能会导致延迟时间增加。全球端点有助于提高整体可用性并减少错误。

多区域端点可实现对合作伙伴模型的高可用性访问，同时将数据驻留在更广泛的地理区域（例如美国）内。

价格因您选择的端点类型而异。如需详细了解配额和功能，请查看相关的第三方模型页面。

### 全球端点

如需使用全球端点，请将区域设置为 `global`。

例如，curl 命令的请求网址采用以下格式：
`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/PUBLISHER_NAME/models/MODEL_NAME`

对于 Agent Platform SDK，默认使用区域端点。将区域设置为 `GLOBAL` 以使用全球端点。

**全球端点支持的模型**

以下模型支持使用全球端点：

- [Google Cloud 上的 Anthropic Claude Sonnet 5.5](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Fable 5.2](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Fable 5.1](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Sonnet 5](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Opus 5.5](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Opus 5](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Fable 5](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Opus 4.8](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Opus 4.7](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Opus 4.6](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Sonnet 4.6](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Opus 4.5](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Sonnet 4.5](claude/use-claude.md#regions)
- [Google Cloud 上的 Claude 3.7 Sonnet](claude/use-claude.md#regions)
- [Google Cloud 上的 Claude 3.5 Sonnet v2](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Haiku 5.5](claude/use-claude.md#regions)
- [Google Cloud 上的 Anthropic Claude Haiku 4.5](claude/use-claude.md#regions)
- [Grok 4.20](grok/grok-4-20.md)
- [Grok 4.3](grok/grok-4-3.md)
- [Grok 4.6](grok/grok-4-6.md)
- [Grok 4.7](grok/grok-4-7.md)
- [Meta 的 Muse Spark 1.3](meta/muse-spark-1-3.md)
- [Meta 的 Muse Wonder](meta/muse-wonder-1-0.md)
- [Meta 的 Muse Ember](meta/muse-ember-1-0.md)

Meta 的 Muse 模型使用与 OpenAI 兼容的 [Responses API](../../reference/rest/v1/projects.locations.publishers.v1.responses.md)（位于 `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/meta/v1/responses`），而不是 `publishers/PUBLISHER_NAME/models/MODEL_NAME`。在 `model` 字段中传递裸模型 ID `muse-wonder-1.0`、`muse-ember-1.0` 或 `muse-spark-1.3`。如需了解详情，请参阅[使用 Meta 模型](meta.md#use-meta-models)。

> **注意：**使用全球端点时，支持提示缓存。使用全球端点时，不支持预配吞吐量。

**限制全球 API 端点用量**

为了帮助强制使用区域端点，请使用 `constraints/gcp.restrictEndpointUsage` 组织政策限制条件来阻止对全球 API 端点的请求。如需了解详情，请参阅[限制端点用量](https://docs.cloud.google.com/docs/security/compliance/restrict-endpoint-usage?hl=zh-cn)。

### 多区域端点

多区域端点允许对合作伙伴模型进行高可用性访问，同时将数据驻留在更广泛的地理区域（例如美国或欧盟）内。

选择与您要使用的多区域对应的标签页：

### 美国

如需使用美国多区域端点，请将端点网址设置为 `aiplatform.us.rep.googleapis.com`。

curl 命令的请求网址采用以下格式：
`https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/anthropic/models/MODEL_NAME`

### 欧盟

如需使用欧盟多区域端点，请将端点网址设置为 `aiplatform.eu.rep.googleapis.com`。

curl 命令的请求网址采用以下格式：
`https://aiplatform.eu.rep.googleapis.com/v1/projects/PROJECT_ID/locations/eu/publishers/anthropic/models/MODEL_NAME`

如需详细了解 `MODEL_NAME` 格式，请参阅 [Anthropic 文档](https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai#accessing-vertex-ai)。

**多区域端点支持的模型：**

多区域端点支持 4.7 及更高版本的所有 Claude 模型（例如 `claude-opus-4-7`、`claude-opus-4-8` 和 `claude-fable-5`）。请使用完整的模型 ID，包括版本日期（如适用）。

Grok 4.6 (`grok-4.6`) 和 Grok 4.7 (`grok-4.7`) 现已在美国多区域端点上推出。Grok 模型使用与 OpenAI 兼容的对话补全和[响应](grok/responses.md) API，因此请求路径使用 `endpoints/openapi`。例如：`https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/endpoints/openapi/responses`。

**示例请求：**

您可以使用 `curl` 调用多区域端点，方法如下：

```bash
export PROJECT_ID="YOUR_PROJECT_ID"
# Example using claude-opus-4-7

# Option 1: US Region
export LOCATION="us"
export ENDPOINT="aiplatform.us.rep.googleapis.com"

# Option 2: EU Region
# export LOCATION="eu"
# export ENDPOINT="aiplatform.eu.rep.googleapis.com"

export MODEL_ID="claude-opus-4-7"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/anthropic/models/${MODEL_ID}:rawPredict" \
  -d '{
    "max_tokens": 300,
    "messages": [
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "Why is the sky blue?"
          }
        ]
      }
    ],
    "anthropic_version": "vertex-2023-10-16"
  }'
```

**多区域配额：**

强制执行专用多区域配额。您可以在 Google Cloud 控制台中查看这些默认配额值并申请提高配额。

- **美国配额示例：**

  - `UsOnlinePredictionInputTokensPerMinutePerBaseModel`
  - `UsOnlinePredictionOutputTokensPerMinutePerBaseModel`
  - `UsOnlinePredictionRequestsPerMinPerProjectPerBaseModel`
  - `UsOnlinePredictionWebSearchRequestsPerProjectPerPublisher`

- **欧盟配额示例：**

  - `EuOnlinePredictionInputTokensPerMinutePerBaseModel`
  - `EuOnlinePredictionOutputTokensPerMinutePerBaseModel`
  - `EuOnlinePredictionRequestsPerMinPerProjectPerBaseModel`
  - `EuOnlinePredictionWebSearchRequestsPerProjectPerPublisher`

> **注意：**使用多区域端点时，支持提示缓存。
> 使用多区域端点时，不支持预配吞吐量。

## 向用户授予对合作伙伴模型的访问权限

为了让您能够启用合作伙伴模型并发出提示请求， Google Cloud管理员必需[设置所需的权限](../../index.md#set-permissions)并[验证组织政策是否允许使用所需的 API](../../index.md#set-organization-policy)。

### 设置使用合作伙伴模型所需的权限

使用合作伙伴模型需要具有以下角色和权限：

- 您必须具有 Consumer Procurement Entitlement Manager Identity and Access Management (IAM) 角色。任何被授予此角色的用户都可以在 Model Garden 中启用合作伙伴模型。
- 您必须拥有 `aiplatform.endpoints.predict` 权限。此权限包含在 Agent Platform User IAM 角色中。如需了解详情，请参阅 [Agent Platform User](../../machine-learning/general/access-control.md#aiplatform.user) 和[访问权限控制](../access-control.md#permissions)。

### 控制台

1. 如需向用户授予 Consumer Procurement Entitlement Manager IAM 角色，请转到 **IAM** 页面。

   [进入 IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?hl=zh-cn)
2. 在**主账号**列中，找到要为其启用合作伙伴模型访问权限的用户[主账号](https://docs.cloud.google.com/iam/docs/overview?hl=zh-cn#concepts_related_identity)，然后在对应的行中点击 edit　**修改主账号**。
3. 在**修改权限**窗格中，点击　add　**添加其他角色**。
4. 在**选择角色**中，选择 **Consumer Procurement Entitlement Manager**。
5. 在**修改权限**窗格中，点击　add　**添加其他角色**。
6. 在**选择角色**中，选择 **Agent Platform User**。
7. 点击**保存**。

### gcloud

1. 在 Google Cloud 控制台中，激活 Cloud Shell。

   [激活 Cloud Shell](https://console.cloud.google.com/?cloudshell=true&hl=zh-cn)
2. 授予在 Model Garden 中启用合作伙伴模型所需的 Consumer Procurement Entitlement Manager 角色

   ```bash
   gcloud projects add-iam-policy-binding  PROJECT_ID \
   --member=PRINCIPAL --role=roles/consumerprocurement.entitlementManager
   ```
3. 授予包含发出提示请求所需的 `aiplatform.endpoints.predict` 权限的 Agent Platform User 角色：

   ```bash
   gcloud projects add-iam-policy-binding  PROJECT_ID \
   --member=PRINCIPAL --role=roles/aiplatform.user
   ```

   将 `PRINCIPAL` 替换为主账号的标识符。标识符的格式为 `user|group|serviceAccount:email` 或 `domain:domain`，例如 `user:cloudysanfrancisco@gmail.com`、`group:admins@example.com`、`serviceAccount:test123@example.domain.com` 或 `domain:example.domain.com`。

   输出是一个政策绑定列表，其中包含以下内容：

   ```
   -   members:
     -   user:PRINCIPAL
     role: roles/roles/consumerprocurement.entitlementManager
   ```

   如需了解详情，请参阅[授予单个角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access?hl=zh-cn#grant-single-role)和　[`gcloud projects add-iam-policy-binding`](https://docs.cloud.google.com/sdk/gcloud/reference/projects/add-iam-policy-binding?hl=zh-cn)。

### 设置组织政策以访问合作伙伴模型

如需启用合作伙伴模型，您的组织政策必须允许以下 API：Cloud Commerce Consumer Procurement API - `cloudcommerceconsumerprocurement.googleapis.com`

如果您的组织将组织政策设置为[限制服务的使用](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-resources?hl=zh-cn)，则组织管理员必须通过[设置组织政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-resources?hl=zh-cn#setting_the_organization_policy)来验证是否允许 `cloudcommerceconsumerprocurement.googleapis.com`。

此外，如果您的组织政策对 Model Garden 中模型的使用进行了限制，则该政策必须允许访问合作伙伴模型。如需了解详情，请参阅[控制模型访问权限](../control-model-access.md)。

### 合作伙伴模型监管合规性

当合作伙伴模型通过 Gemini Enterprise Agent Platform 作为代管式 API 使用时，[Agent Platform 上的生成式 AI](../../models.md) 的[认证](https://cloud.google.com/security/compliance/services-in-scope/?hl=zh-cn)仍然适用。如果您需要了解模型本身的详细信息，可以在相应的模型卡片中找到更多信息，也可以联系相应的模型发布方。

对于 Gemini Enterprise Agent Platform 上的合作伙伴模型，您的静态数据会存储在所选的区域或多区域内，但数据处理的区域化可能会有所不同。如需查看合作伙伴模型的数据处理承诺的详细列表，请参阅[合作伙伴模型的数据驻留](../../resources/locations.md#genai-partner-models)。

使用 Gemini Enterprise API（包括合作伙伴模型）时，客户提示和模型回答不会与第三方共享。Google 仅会按照客户的指示处理客户数据，详见我们的[《云端数据处理附录》](https://cloud.google.com/terms/data-processing-addendum?hl=zh-cn)。
