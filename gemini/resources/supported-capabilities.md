---
title: "支持的功能"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities?hl=zh-cn
---

Gemini Enterprise Agent Platform 为 Gemini 模型系列提供了一套高级功能。为了帮助您满足特定的监管和架构需求，我们区分了标准区域端点支持的功能和管辖区多区域端点支持的功能。

## 支持哪些模型？

模型和功能可用性支持取决于您使用的端点：

- **标准区域级端点**：如需查看标准区域级端点上可用的模型的完整列表，请参阅[部署和端点](locations.md)。
- **管辖区多区域端点**：这些端点专为 Gemini 3 系列及未来版本设计。这些端点不支持旧版模型（例如 Gemini 2.5 及更早版本）。
- **全球端点**：大多数模型都支持全球端点。如需查看全球端点上可用模型的完整列表，请参阅[部署和端点](locations.md)。

如需详细了解可用的不同类型的端点，请参阅[部署和端点](locations.md)。

## 机器学习处理承诺

Gemini 模型的机器学习处理具有以下各项功能承诺：

- **保证支持**：下文列出的功能保证在指定的区域或管辖区边界内支持机器学习处理。
- **未列出的功能**：如果某项功能未明确列出，则无法保证机器学习处理会在特定位置进行。

如需详细了解 Agent Platform 中的机器学习处理，请参阅[数据驻留](data-residency.md)。

## 端点支持

以下部分介绍了端点对以下模型方面的支持：

- [模型可用性](../index.md#model-availability)
- [功能、使用选项和特性](../index.md#capabilities-and-features)
- [已知限制条件](../index.md#known-constraints)

### 模型可用性

模型可用性涵盖特定模型是否可用于特定类型的端点。下表介绍了每种类型的端点支持哪些模型系列。如需了解每个模型的信息，请参阅[位置](locations.md)。

对于多区域端点，如果工作负载需要严格遵守管辖区的机器学习处理，则必须使用 Gemini 3 或更新系列。Gemini 3 之前的模型不支持管辖区多区域端点，并将继续使用标准区域端点提供服务。

| 模型系列 | 标准区域端点（美国和欧盟） | 管辖区多区域端点 |
| --- | --- | --- |
| Gemini 3.x（Pro 和 Flash） |  |  |
| Gemini 2（所有版本） |  |  |

### 功能、使用选项和特性

下表介绍了不同模型功能在位置端点和管辖区多区域端点中的可用性。如果某项功能未明确列为受支持的功能，则无法保证会进行本地化机器学习处理。

| 功能、特性或使用选项 | 标准区域端点（美国和欧盟以外） | 标准区域端点（美国和欧盟） | 管辖区多区域端点 |
| --- | --- | --- | --- |
| 功能、工具和特性 |  |  |  |
| [聊天补全](../models/migrate/openai/overview.md) |  |  |  |
| [代码执行](../models/tools/code-execution.md) |  |  |  |
| [可控参数](../models/prompts/adjust-parameter-values.md) |  |  |  |
| [上下文缓存](../models/context-cache/context-cache-overview.md) |  |  |  |
| [统计 token 数量](../models/capabilities/list-token.md) |  |  |  |
| [函数调用](../models/tools/function-calling.md) |  |  |  |
| [Gemini Live API](../models/live-api.md) |  |  |  |
| [依托 Agent Platform Search 进行接地](../models/grounding/grounding-with-vertex-ai-search.md) |  |  |  |
| [使用 Google 搜索建立依据](../models/grounding/grounding-with-google-search.md) |  |  |  |
| [长上下文](../models/long-context.md) |  |  |  |
| [模型调优](../models/tuning.md) |  |  |  |
| [Gemini Enterprise Agent Platform 上的 RAG 引擎](../build/rag-engine/rag-overview.md) |  |  |  |
| [结构化输出](../models/capabilities/control-generated-output.md) |  |  |  |
| [系统指令](../models/prompts/system-instructions.md) |  |  |  |
| [思考预算](../models/thinking.md) |  |  |  |
| [思考总结](../models/thinking.md) |  |  |  |
| 使用选项 |  |  |  |
| [批量推理](../reference/models/batch-prediction-api.md) |  |  |  |
| [标准随用随付（无用量层级）](../models/standard-paygo.md) |  |  |  |
| [标准随用随付（按用量分层）](../models/standard-paygo.md) |  |  |  |
| [优先级随用随付](../models/priority-paygo.md) |  |  |  |
| [Flex PayGo](../models/standard-paygo.md) |  |  |  |
| [延迟层级](../models/deferred-tier.md) |  |  |  |
| [预配吞吐量](../models/provisioned-throughput.md) |  |  |  |
| [单可用区 PT (SZPT)](../models/provisioned-throughput/szpt.md) |  | 不适用 | 不适用 |
| 平台功能 |  |  |  |
| [专用 Google 访问通道](https://docs.cloud.google.com/vpc/docs/configure-private-google-access?hl=zh-cn) |  |  |  |
| [安全控制](../models/security-controls.md) |  |  |  |
| [计算机使用](../models/computer-use.md) |  |  |  |

如需了解如何在 Gemini Enterprise Agent Platform 中停用不受支持的功能，请参阅[组织政策限制条件](https://docs.cloud.google.com/resource-manager/docs/organization-policy/overview?hl=zh-cn)。

### 已知限制条件

以下功能不在范围内，或涉及无法本地化到管辖边界的全球基础架构：

- **界面控制台 (Agent Studio)**：不支持
- **评估服务 (SxS)**：无方案

## 后续步骤

- 如需通过自定义模型来提高模型性能，请参阅[模型调优](../models/tuning.md)。
- 如需了解区域数据处理，请参阅[数据驻留](data-residency.md)。
- 如需了解如何保护生成式 AI 应用，请参阅[安全控制措施](../models/security-controls.md)。
- 如需发现和探索各种模型，请参阅[在 Gemini Enterprise Agent Platform Model Garden 中探索模型](../models/model-garden/explore-models.md)。
