---
title: "计算预配吞吐量要求"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput?hl=zh-cn
---

本部分介绍了生成式 AI 算力单元 (GSU) 和消耗率的概念。预配吞吐量是使用生成式 AI 算力单元 (GSU) 和消耗率进行计算和定价的。

## GSU 和消耗率

生成式 AI 算力单元 (GSU) 是衡量提示词和回答的吞吐量。此数量指定了为模型预配多少吞吐量。

消耗率是将输入和输出单位（例如 token、字符或图片）分别转换为每秒输入 token 数、每秒输入字符数或每秒输入图片数的比率。此比率表示吞吐量，用于在各个模型中生成标准单位。

不同模型使用不同的吞吐量。如需了解每种模型的最低 GSU 购买金额和增量，请参阅本文档中的[支持的模型和消耗率](supported-models.md)部分。

以下等式演示了如何计算吞吐量：

```scdoc
inputs_per_query = inputs_across_modalities_converted_using_burndown_rates
outputs_per_query = outputs_across_modalities_converted_using_burndown_rates

throughput_per_second = (inputs_per_query + outputs_per_query) * queries_per_second
```

计算出的每秒吞吐量决定了您的用例需要多少 GSU。

## 重要注意事项

为帮助您规划预配吞吐量需求，请查看以下重要注意事项：

- **请求会按优先级处理。**

  系统会优先处理和服务预配吞吐量客户的请求，然后再处理按需请求。
- **吞吐量不会累积**。

  未使用的吞吐量都不会累积或结转到下个月。
- **预配吞吐量以每秒 token 数、每秒字符数或每秒图片数为计量单位。**

  预配吞吐量并非仅根据每分钟查询次数 (QPM) 来计量。它是根据应用场景的查询大小、响应大小和 QPM 来计量的。
- **预配吞吐量特定于项目、区域、模型和版本。**

  预配吞吐量会分配给特定的“项目-区域-模型-版本”组合。从其他区域调用同一模型不会占用预配吞吐量配额，也不会优先于按需请求。

### 上下文缓存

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

预配吞吐量支持[隐式缓存](../context-cache/context-cache-overview.md#implicit-caching)和[显式缓存](../context-cache/context-cache-overview.md#explicit-caching)。如需了解支持的模型及相关限制，请参阅[上下文缓存](../context-cache/context-cache-overview.md)。

默认情况下，所有 Google Cloud 项目都会启用隐式缓存。隐式缓存可在缓存命中时减少费用和延迟时间。如果发生缓存命中，缓存的 token 相对于标准输入 token 按[折扣](../../generative-ai/pricing.md)计费。
显式缓存提供了更多的控制，并确保在显式缓存被引用时可享受一定的折扣。如需了解如何创建采用显式缓存方式的上下文缓存，请参阅[创建上下文缓存](../context-cache/context-cache-create.md)。如需查看特定于模型的折扣，请参阅[上下文缓存概览](../context-cache/context-cache-overview.md)。对于预配吞吐量，折扣通过降低消耗率来应用。

例如，Gemini 2.5 Pro 的输入文本 token 和缓存 token 的消耗率如下：

- 1 个输入文本 token = 1 个 token
- 1 个输入缓存文本 token = 0.1 个 token

向此模型发送 1,000 个输入 token 会使预配吞吐量每秒消耗 1,000 个输入 token。但是，如果您向 Gemini 2.5 Pro 发送 1,000 个缓存 token，则会使预配吞吐量每秒消耗 100 个 token。

请注意，对于未缓存 token 且未应用缓存折扣的类似查询，这可能会带来更高的吞吐量。

如需查看预配吞吐量中支持的模型的消耗率，请参阅[支持的模型和消耗率](supported-models.md)。

## 了解 Gemini Live API 的消耗

> **请求访问权限**：模型 `gemini-live-2.5-flash` 为非公开正式版。如需了解如何访问此版本，请参阅[访问权限请求页面](https://docs.google.com/forms/d/e/1FAIpQLScxBeD4UJ8GbUfX4SXjj5a1XJ1K7Urwvb0iSGdGccNcFRBrpQ/viewform?hl=zh-cn)。

预配吞吐量支持 Gemini 3.8 Live 和带有 Gemini Live API 的 Gemini 2.5 Flash。如需了解如何在使用 Gemini Live API 时计算消耗，请参阅[适用于 Gemini Live API 的预配吞吐量](live-api.md)（以及[估算 Gemini 3.8 Live 的 GSU 要求](live-api.md#estimating-gsu-requirements)）。

## 估算预配吞吐量需求的示例

如需估算预配吞吐量需求，请使用[Google Cloud 控制台中的估算工具](purchase-provisioned-throughput.md#estimate-provisioned-throughput)。以下示例说明了估算模型预配吞吐量的过程。估算计算中不考虑该区域。

下表提供了 Gemini 3.8 Flash 的消耗率，您可以使用该消耗率来跟随示例操作。

| **型号** | **每个 GSU 的吞吐量** | **单位** | **最小 GSU 购买增量** | **消耗率** |
| --- | --- | --- | --- | --- |
| Gemini 3.8 Flash | 675 | 令牌 | 1 | 1 个输入文本 token = 1 个 token 1 个输入图片 token = 1 个 token 1 个输入视频 token = 1 个 token 1 个输入音频 token = 1 个 token 1 个输入文本缓存读取 token = 0.1 个 token 1 个输入图片缓存读取 token = 0.1 个 token 1 个输入视频缓存读取 token = 0.1 个 token 1 个输入音频缓存读取 token = 0.1 个 token 1 个输出文本回答 token = 5 个 token |

1. **收集要求。**在此示例中，您的要求是验证您是否可以使用 `gemini-3.8-flash` 支持每秒 10 次查询 (QPS)，每次查询的输入为 1,000 个文本 token 和 500 个音频 token，并接收 300 个文本响应 token 的输出。

   如需计算特定应用场景的吞吐量，请使用所选模型的[消耗速率](supported-models.md#google-models)。
2. **计算吞吐量。**将输入乘以消耗率，即可得出总输入 token 数：

   $\text{1,000} \times (\text{每个输入文本 token 1 个 token}) + \text{500}
   \times (\text{每个输入音频 token 1 个 token}) = \text{1,500}$ 个按消耗调整后的输入 token。

   将输出乘以消耗率，即可得出总输出 token 数：

   $\text{300} \times (\text{每个输出文本回答 token 5 个 token}) = \text{1,500}$ 个按消耗调整后的输出 token/查询。

   将总计相加：

   $\text{1,500 个按消耗调整后的输入 token} + \text{1,500 个按消耗调整后的输出 token} = \text{3,000}$ 每次查询的总 token 数。

   将 token 总数乘以 QPS，即可得出每秒的总吞吐量：

   $\text{每次查询 3,000 个总 token} \times \text{10 QPS} = \text{30,000}$ 个总 token/秒。
3. **计算所需的 GSU。**GSU 是指每秒总 token 数除以消耗表中的每 GSU 每秒吞吐量：

   $\text{每秒 30,000 个总 token} \div \text{每 GSU 每秒 675 吞吐量} = \text{44.44}$ GSU。

   `gemini-3.8-flash` 的最小 GSU 购买增量为 **1**，因此您需要 **45 个 GSU** 来确保工作负载。

## 后续步骤

- [购买预配吞吐量](purchase-provisioned-throughput.md)。
