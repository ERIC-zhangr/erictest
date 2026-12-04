---
title: "上下文缓存概览"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview?hl=zh-cn
---

> 如需查看上下文缓存示例，请在以下某个环境中运行“上下文缓存简介”笔记本：
>
>
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png?hl=zh-cn) 在 Colab 中打开](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/context-caching/intro_context_caching.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png?hl=zh-cn) 在 Colab Enterprise 中打开](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fcontext-caching%2Fintro_context_caching.ipynb?hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png?hl=zh-cn) 在 Agent Platform Workbench 中打开](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fcontext-caching%2Fintro_context_caching.ipynb&hl=zh-cn)
>
>  |
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png?hl=zh-cn) 在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/context-caching/intro_context_caching.ipynb)

上下文缓存有助于降低包含重复内容的 Gemini 请求的费用并缩短延迟时间。Gemini Enterprise Agent Platform 提供两种类型的缓存：

- **隐式缓存**：默认启用的自动缓存，在发生缓存命中时可节省费用。隐式缓存包括内存中缓存和持久缓存。
- **显式缓存**：使用 Agent Platform API 手动启用的缓存，您需要在其中明确声明要缓存的内容，以及提示是否应引用缓存的内容。

无论是隐式缓存还是显式缓存，回答的元数据中的 [`cachedContentTokenCount`](../../reference/rest/v1/GenerateContentResponse.md) 字段均表示输入中已缓存部分的 token 数。

## 缓存存储费用

除非适用缓存写入价格（请参阅以下备注），否则您需要按标准输入 token 价格支付用于创建隐式或显式缓存的输入 token 费用。对于显式缓存，还会根据缓存的存储时长收取存储费用。隐式缓存不收取单独的存储费用。如需了解详情，请参阅 [Agent Platform 价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn#context-caching)。

> **注意：**自 2027 年 1 月 12 日起，[Gemini 4 Hydrogen](../gemini/4-hydrogen.md) 及更高版本的模型支持具有 TTL 配置的缓存控制功能。您可以通过 TTL 配置选择要缓存的内容以及缓存内容的有效时长。对于这些模型，默认情况下，缓存写入费用为标准输入 token 价格的 1.25 倍，保留时间越长，费用越高。如需了解详情，请参阅[价格](https://cloud.google.com/model-garden/pricing?hl=zh-cn#gemini-4)。

## 隐式缓存

所有 Google Cloud 项目默认都启用了隐式缓存。与标准输入 token 相比，隐式缓存可为缓存的 token 提供折扣。折扣金额取决于所使用的模型：

- **Gemini 4 及更高版本的模型**：95% 折扣
- **Gemini 3 和 Gemini 2.5 模型**：90% 折扣
- **Gemini 2 及更早版本的模型**：75% 折扣

启用后，系统会自动将隐式缓存命中节省的费用返还给您。

隐式缓存将前缀存储在两个存储层级中：

- **内存缓存**：缓存的前缀会保留在内存中。内存容量有限，因此系统会在回收容量时逐出前缀。
- **持久性缓存**：当某个前缀从内存中存储空间中逐出时，它会移至持久性存储空间，而不是被舍弃。重复使用该前缀的后续请求仍可命中缓存，这会提高在较长间隔内重复使用相同上下文的工作负载的缓存命中率。

这两个层级默认处于启用状态。缓存的前缀会在创建后 24 小时内过期，并且大多数条目会提前逐出。您可以停用持久缓存并保留内存缓存，也可以完全停用隐式缓存。如果您对数据保留有疑虑，请参阅[零数据保留](../../resources/zero-data-retention.md#controlling-data-caching)，其中介绍了如何处理缓存数据以及如何停用每个层级。

如要提高隐式缓存命中的几率，请执行以下操作：

- 将较大且常见的内容放置在提示的开头。
- 在短时间内发送具有相似前缀的请求。

### 支持的模型

受支持的 Gemini 模型支持隐式缓存，其中部分模型还支持持久缓存。

#### 内存缓存

使用以下模型时，支持内存中缓存：

#### 点击即可展开支持的模型

- [Gemini Robotics ER 2](../gemini/robotics-er-2.md)
  预览版
- [Gemini Nano Banana 2.1](../gemini/nano-banana-2-1.md)
- [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber)
- [Gemini 4 Neon](../gemini/4-neon.md)
- [Gemini 4 Hydrogen](../gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](../gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber)
- [Gemini 4 Argon](../gemini/4-argon.md)
- [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md)
- [Gemini 3.8 Flash](../gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../gemini/3-5-flash.md)
- [Gemini 3.1 Pro](../gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](../gemini/3-1-flash-lite-image.md)
- [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md)
- [Gemini 3.1 Flash Image](../gemini/3-1-flash-image.md)
- [Gemini 3 Pro Image](../gemini/3-pro-image.md)
- [Gemini 3 Flash](../gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash](../gemini/2-5-flash.md)

#### 持久缓存

使用以下模型时，支持持久缓存：

#### 点击即可展开支持的模型

- [Gemini 4 Neon for cyber](../gemini/4-neon.md#cyber)
- [Gemini 4 Neon](../gemini/4-neon.md)
- [Gemini 4 Hydrogen](../gemini/4-hydrogen.md)
- [Gemini 4 Carbon for cyber](../gemini/4-carbon.md#cyber)
- [Gemini 4 Carbon](../gemini/4-carbon.md)
- [Gemini 4 Argon Cyber Permissive](../gemini/4-argon.md#cyber)
- [Gemini 4 Argon](../gemini/4-argon.md)
- [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md)
- [Gemini 3.8 Flash](../gemini/3-8-flash.md)

隐式缓存还支持开放模型。如需了解详情，请参阅[以 MaaS 形式提供的 Agent Platform 开放模型](../maas/use-open-models.md#context-caching)。

## 显式缓存

显式缓存提供了更多的控制，并确保引用现有上下文缓存的输入 token 可享受折扣。折扣金额取决于所使用的模型：

- **Gemini 3 和 Gemini 2.5 模型**：90% 折扣
- **Gemini 2 及更早版本的模型**：75% 折扣

使用 Agent Platform API，您可以执行以下任务：

- [创建上下文缓存](context-cache-create.md)并更有效地控制它们。
- 通过使用资源名称在提示请求中引用其内容来[使用上下文缓存](context-cache-use.md)。
- [将上下文缓存的到期时间（存留时间，即 TTL）更新](context-cache-update.md)为超过默认的 60 分钟。
- 在不再需要时[删除上下文缓存](context-cache-delete.md)。

您还可以使用 Agent Platform API 来[检索有关上下文缓存的信息](context-cache-getinfo.md)。

显式缓存会与隐式缓存相互影响，可能会在[创建缓存](context-cache-create.md)时导致超出指定内容的额外缓存。如要防止缓存数据保留，可停用隐式缓存并避免创建显式缓存。如需了解详情，请参阅[启用和停用缓存](../../resources/zero-data-retention.md#enabling-disabling-caching)。

### 支持的模型

使用以下模型时，支持显式缓存：

#### 点击即可展开支持的模型

- [Gemini 3.8 Flash Cyber](../gemini/3-8-flash-cyber.md)
- [Gemini 3.8 Flash](../gemini/3-8-flash.md)
- [Gemini 3.7 Flash](../gemini/3-7-flash.md)
- [Gemini 3.6 Flash](../gemini/3-6-flash.md)
- [Gemini 3.5 Flash-Lite](../gemini/3-5-flash-lite.md)
- [Gemini 3.5 Flash](../gemini/3-5-flash.md)
- [Gemini 3.1 Pro](../gemini/3-1-pro.md)
  预览版
- [Gemini 3.1 Flash-Lite](../gemini/3-1-flash-lite.md)
- [Gemini 3 Flash](../gemini/3-flash.md)
  预览版
- [Gemini 2.5 Pro](../gemini/2-5-pro.md)
- [Gemini 2.5 Flash-Lite](../gemini/2-5-flash-lite.md)
- [Gemini 2.5 Flash](../gemini/2-5-flash.md)

## 应在何时使用上下文缓存

上下文缓存特别适合后续请求重复引用大量初始上下文的场景。

可以在对 Gemini API 发起的提示请求中使用缓存的上下文项（例如大量的文本，或者一个音频文件或视频文件）来生成输出。虽然请求可以在提示中使用同样的缓存内容，但也会包含每个提示独有的文本。例如，构成某个聊天对话的每个提示请求都可以包含引用一个视频的相同上下文缓存以及构成每轮聊天内容的独有文本。

对于以下应用场景，请考虑使用上下文缓存：

- 有大量系统指令的聊天机器人
- 对较长的视频文件进行的重复分析
- 针对大型文档集的定期查询
- 频繁的代码库分析或 bug 修复

预配吞吐量支持隐式和显式缓存（[预览版](https://cloud.google.com/products?hl=zh-cn#product-launch-stages)）。如需了解详情，请参阅[预配吞吐量指南](../provisioned-throughput/measure-provisioned-throughput.md#context_caching)。缓存适用于各种流量类型。例如，在使用预配吞吐量时创建的缓存也适用于随用随付 (PayGo)。

## 可用性

可在提供 Agent Platform 上的生成式 AI 的区域使用上下文缓存。如需了解详情，请参阅 [Agent Platform 上的生成式 AI 位置](../../resources/locations.md)。

## 限制

上下文缓存遵循下表中的限制：

| 上下文缓存限制 |  |
| --- | --- |
| 隐式和显式缓存的缓存 token 数下限 | - **Gemini 3（有例外情况）和 Gemini 4 模型（仅限隐式缓存）：**4,096 个词元 - **Gemini 3.0 Flash 预览版、3.1 Pro 预览版、3.7 Flash 和 3.8 Flash（仅限隐式缓存）：**6,144 个 token - **Gemini 2 系列模型：**2,048 个 token |
| 您可以使用 blob 或文本缓存的内容的大小上限 | 10 MB |
| 缓存创建后的最短到期时间 | 1 分钟 |
| 缓存创建后的最长到期时间 | 没有最长缓存时长限制 |
| 隐式缓存前缀的最长生命周期 | 最长需 24 小时 |

> **重要提示**：在缓存存储于 Cloud Storage 存储桶中的对象时，请勿更改这些对象，直到缓存的内容过期或被删除。对 Cloud Storage 对象进行更新可能会导致关联的缓存内容无法使用。

## 为智能体工作负载提供缓存数据隔离和安全保障

Google Cloud 使用您的项目编号来隔离缓存的数据，并且缓存的内容绝不会在项目之间共享。

为防止智能体工作负载中发生跨用户数据泄露，请将缓存的提示数据和输出限定在每个用户会话范围内。运行后台代理或多租户代理时，请使缓存边界与最终用户权限保持一致，以便代理无法跨用户重复使用缓存的凭据或数据。

## VPC Service Controls 支持

上下文缓存支持 VPC Service Controls，这意味着您的缓存无法渗漏到服务边界之外。如果您使用 Cloud Storage 构建缓存，请将您的存储桶添加到服务边界中，以保护您的缓存内容。

如需了解详情，请参阅 Agent Platform 文档中的[将 VPC Service Controls 与 Agent Platform 搭配使用](../../machine-learning/general/vpc-service-controls.md)。

## 后续步骤

- 了解 [Gemini API](../../models.md)。
- 了解如何[使用多模态提示](../capabilities/design-multimodal-prompts.md)。
